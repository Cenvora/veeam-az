use std::fmt;
use std::str::FromStr;

use crate::Error;

/// A VBAZ REST API version, the `vN` in every request path (`/api/v9/...`). VBAZ 8.x
/// serves `/api/v8` and 9.x serves `/api/v9`.
#[derive(Clone, Copy, Debug, PartialEq, Eq, PartialOrd, Ord, Hash)]
pub struct ApiVersion {
    pub major: u16,
}

impl ApiVersion {
    pub const fn new(major: u16) -> Self {
        Self { major }
    }

    /// The newest version this build knows.
    pub fn latest() -> Self {
        *crate::generated::KNOWN_VERSIONS
            .last()
            .expect("at least one spec")
    }

    /// The path prefix requests carry, e.g. `/api/v9`.
    pub fn prefix(self) -> String {
        format!("/api/{self}")
    }
}

impl fmt::Display for ApiVersion {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "v{}", self.major)
    }
}

impl FromStr for ApiVersion {
    type Err = Error;

    /// Accepts `v9`, `V9` or `9`, and a product version such as `8.1` or `9.0`, whose
    /// major number is the API version it serves.
    fn from_str(s: &str) -> Result<Self, Error> {
        let t = s.trim();
        let t = t.strip_prefix(['v', 'V']).unwrap_or(t);
        let (major, minor) = t.split_once('.').unwrap_or((t, "0"));
        match (major.parse(), minor.parse::<u16>()) {
            (Ok(major), Ok(_)) => Ok(Self::new(major)),
            _ => Err(Error::Config(format!(
                "not an API version: {s:?} (expected e.g. v9)"
            ))),
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn parses_and_displays() {
        assert_eq!("v8".parse::<ApiVersion>().unwrap(), ApiVersion::new(8));
        assert_eq!(" 9 ".parse::<ApiVersion>().unwrap(), ApiVersion::new(9));
        assert_eq!("8.1".parse::<ApiVersion>().unwrap(), ApiVersion::new(8));
        assert_eq!("v9.0".parse::<ApiVersion>().unwrap(), ApiVersion::new(9));
        assert_eq!(ApiVersion::new(8).to_string(), "v8");
        assert_eq!(ApiVersion::new(9).prefix(), "/api/v9");
        for bad in ["1.3-rev1", "", "v", "8.x", "8.1.2"] {
            assert!(bad.parse::<ApiVersion>().is_err(), "{bad} accepted");
        }
        assert!(ApiVersion::new(8) < ApiVersion::new(9));
    }
}
