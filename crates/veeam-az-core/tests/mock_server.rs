//! Integration tests for `veeam_az_core` against a mocked VBAZ REST API.

use serde_json::{Map, Value, json};
use veeam_az_core::{Client, Config, Error};
use wiremock::matchers::{body_string_contains, header, method, path, query_param};
use wiremock::{Mock, MockServer, ResponseTemplate};

const TOKEN: &str = "/api/oauth2/token";
const POLICY: &str = "/api/v9/policies/virtualMachines/p1";
const POLICIES: &str = "/api/v9/policies/virtualMachines";

fn cfg(uri: &str, version: Option<&str>) -> Config {
    Config {
        base_url: uri.to_string(),
        username: "svc_account".to_string(),
        password: "s3cret".to_string(),
        token: None,
        api_version: version.map(str::to_string),
        verify_tls: false,
        ca_pem: None,
        timeout_secs: 30.0,
        follow_redirects: false,
        max_response_bytes: veeam_az_core::DEFAULT_MAX_RESPONSE_BYTES,
    }
}

fn params(pairs: &[(&str, Value)]) -> Map<String, Value> {
    pairs
        .iter()
        .map(|(name, value)| ((*name).to_string(), value.clone()))
        .collect()
}

fn policy(id: &str) -> Map<String, Value> {
    params(&[("policyId", json!(id))])
}

fn token_body(access: &str, refresh: &str) -> Value {
    json!({
        "access_token": access,
        "refresh_token": refresh,
        "token_type": "bearer",
        "expires_in": 3600
    })
}

fn problem(status: u16, title: &str, detail: &str, code: &str) -> Value {
    json!({
        "type": "https://tools.ietf.org/html/rfc7231",
        "title": title,
        "status": status,
        "detail": detail,
        "extensions": { "errorCode": code }
    })
}

/// Every client starts with a token grant at the unversioned `/api/oauth2/token`.
async fn mount_token(server: &MockServer, token: &str) {
    Mock::given(method("POST"))
        .and(path(TOKEN))
        .respond_with(ResponseTemplate::new(200).set_body_json(token_body(token, "r1")))
        .expect(1..)
        .mount(server)
        .await;
}

async fn client(server: &MockServer) -> Client {
    Client::connect(cfg(&server.uri(), Some("v9")))
        .await
        .unwrap()
}

#[tokio::test]
async fn connect_detects_newest_version() {
    let server = MockServer::start().await;

    // v8 answers (401 without a token); v9 does not exist on this appliance.
    for (probe, status) in [
        ("/api/v8/system/about", 401u16),
        ("/api/v9/system/about", 404),
    ] {
        Mock::given(method("GET"))
            .and(path(probe))
            .respond_with(ResponseTemplate::new(status))
            .expect(..=1)
            .mount(&server)
            .await;
    }
    mount_token(&server, "t1").await;

    let client = Client::connect(cfg(&server.uri(), None)).await.unwrap();
    assert_eq!(client.api_version().to_string(), "v8");
}

#[tokio::test]
async fn base_url_with_api_suffix_still_works() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;
    Mock::given(method("GET"))
        .and(path(POLICY))
        .respond_with(ResponseTemplate::new(200).set_body_json(json!({ "id": "p1" })))
        .expect(1)
        .mount(&server)
        .await;

    let client = Client::connect(cfg(&format!("{}/api", server.uri()), Some("v9")))
        .await
        .unwrap();
    let got = client
        .call("Policy_GetPolicy", &policy("p1"), None)
        .await
        .unwrap();
    assert_eq!(got["id"], json!("p1"));
}

#[tokio::test]
async fn login_posts_the_password_form() {
    let server = MockServer::start().await;
    Mock::given(method("POST"))
        .and(path(TOKEN))
        .and(header("content-type", "application/x-www-form-urlencoded"))
        .and(body_string_contains("grant_type=password"))
        .and(body_string_contains("username=svc_account"))
        .respond_with(ResponseTemplate::new(200).set_body_json(token_body("t1", "r1")))
        .expect(1)
        .mount(&server)
        .await;

    client(&server).await;
    let requests = server.received_requests().await.unwrap();
    let body = String::from_utf8_lossy(&requests[0].body);
    assert!(!body.contains("antiforgery"), "{body}");
}

#[tokio::test]
async fn call_prefixes_version_and_sends_bearer() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;

    // Path params are percent-encoded, slashes included.
    Mock::given(method("GET"))
        .and(path("/api/v9/policies/virtualMachines/a%20b%2Fc"))
        .and(header("authorization", "Bearer t1"))
        .respond_with(ResponseTemplate::new(200).set_body_json(json!({ "id": "a b/c" })))
        .expect(1)
        .mount(&server)
        .await;

    let client = client(&server).await;
    let got = client
        .call("Policy_GetPolicy", &policy("a b/c"), None)
        .await
        .unwrap();
    assert_eq!(got["id"], json!("a b/c"));
}

#[tokio::test]
async fn snake_case_names_work() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;
    Mock::given(method("GET"))
        .and(path(POLICIES))
        .and(query_param("PolicyName", "daily"))
        .respond_with(ResponseTemplate::new(200).set_body_json(json!({ "results": [] })))
        .expect(1)
        .mount(&server)
        .await;

    let client = client(&server).await;
    let got = client
        .call(
            "policy_get_policies",
            &params(&[("policy_name", json!("daily"))]),
            None,
        )
        .await
        .unwrap();
    assert_eq!(got["results"], json!([]));
}

#[tokio::test]
async fn unknown_op_and_param() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;
    let client = client(&server).await;

    let err = client.call("Nope", &Map::new(), None).await.unwrap_err();
    assert!(matches!(err, Error::UnknownOperation(_)), "got {err:?}");

    let err = client
        .call("Policy_GetPolicies", &params(&[("bogus", json!(1))]), None)
        .await
        .unwrap_err();
    assert!(matches!(err, Error::UnknownParam { .. }), "got {err:?}");
}

#[tokio::test]
async fn missing_path_and_body() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;
    let client = client(&server).await;

    let err = client
        .call("Policy_GetPolicy", &Map::new(), None)
        .await
        .unwrap_err();
    assert!(matches!(err, Error::MissingArgument { .. }), "got {err:?}");

    let err = client
        .call("Policy_CreatePolicy", &Map::new(), None)
        .await
        .unwrap_err();
    assert!(matches!(err, Error::MissingArgument { .. }), "got {err:?}");
}

#[tokio::test]
async fn body_is_sent_as_json() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;
    Mock::given(method("POST"))
        .and(path(POLICIES))
        .and(body_string_contains("\"name\":\"daily\""))
        .respond_with(ResponseTemplate::new(201).set_body_json(json!({ "id": "p9" })))
        .expect(1)
        .mount(&server)
        .await;

    let client = client(&server).await;
    let got = client
        .call(
            "Policy_CreatePolicy",
            &Map::new(),
            Some(&json!({ "name": "daily" })),
        )
        .await
        .unwrap();
    assert_eq!(got["id"], json!("p9"));
}

/// VBAZ errors are RFC 7807 problem details with the code under `extensions`.
#[tokio::test]
async fn api_error_parsed() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;

    Mock::given(method("GET"))
        .and(path("/api/v9/policies/virtualMachines/missing"))
        .respond_with(ResponseTemplate::new(404).set_body_json(problem(
            404,
            "Not Found",
            "Policy was not found.",
            "NotFound",
        )))
        .expect(1)
        .mount(&server)
        .await;

    let client = client(&server).await;
    let err = client
        .call("Policy_GetPolicy", &policy("missing"), None)
        .await
        .unwrap_err();
    match err {
        Error::Api {
            status,
            code,
            message,
            ..
        } => {
            assert_eq!(status, 404);
            assert_eq!(code, "NotFound");
            assert_eq!(message, "Policy was not found.");
        }
        other => panic!("expected Error::Api, got {other:?}"),
    }
}

#[tokio::test]
async fn api_error_falls_back_to_the_title() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;
    Mock::given(method("GET"))
        .and(path(POLICY))
        .respond_with(ResponseTemplate::new(409).set_body_json(json!({
            "title": "Conflict", "status": 409, "detail": ""
        })))
        .mount(&server)
        .await;

    let client = client(&server).await;
    let err = client
        .call("Policy_GetPolicy", &policy("p1"), None)
        .await
        .unwrap_err();
    assert!(
        matches!(&err, Error::Api { status: 409, message, .. } if message == "Conflict"),
        "got {err:?}"
    );
}

fn page(offset: u64, limit: u64, total: u64, ids: &[&str]) -> Value {
    json!({
        "offset": offset,
        "limit": limit,
        "totalCount": total,
        "results": ids.iter().map(|id| json!({ "id": id })).collect::<Vec<_>>()
    })
}

async fn mount_pages(server: &MockServer, limit: u64, total: u64, pages: &[(u64, &[&str])]) {
    for (offset, ids) in pages {
        Mock::given(method("GET"))
            .and(path(POLICIES))
            .and(query_param("Offset", offset.to_string()))
            .and(query_param("Limit", limit.to_string()))
            .respond_with(
                ResponseTemplate::new(200).set_body_json(page(*offset, limit, total, ids)),
            )
            .expect(1)
            .mount(server)
            .await;
    }
}

/// The caller may spell the page size `limit` or `Limit`; either way it goes out as `Limit`.
#[tokio::test]
async fn call_all_paginates_by_offset() {
    for key in ["limit", "Limit"] {
        let server = MockServer::start().await;
        mount_token(&server, "t1").await;
        mount_pages(&server, 2, 3, &[(0, &["a", "b"]), (2, &["c"])]).await;

        let client = client(&server).await;
        let items = client
            .call_all("Policy_GetPolicies", &params(&[(key, json!(2))]))
            .await
            .unwrap();
        let ids: Vec<_> = items.iter().map(|item| item["id"].clone()).collect();
        assert_eq!(ids, vec![json!("a"), json!("b"), json!("c")], "{key}");
    }
}

/// A full last page ends the walk when `totalCount` says so, with no empty extra request.
#[tokio::test]
async fn call_all_stops_at_total_count() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;
    mount_pages(&server, 2, 4, &[(0, &["a", "b"]), (2, &["c", "d"])]).await;

    let client = client(&server).await;
    let items = client
        .call_all("Policy_GetPolicies", &params(&[("limit", json!(2))]))
        .await
        .unwrap();
    assert_eq!(items.len(), 4);
    // Two pages and the login; an unmatched third page would have 404'd the call.
    assert_eq!(server.received_requests().await.unwrap().len(), 3);
}

#[tokio::test]
async fn call_all_starts_at_the_callers_offset() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;
    mount_pages(&server, 1000, 6, &[(5, &["f"])]).await;

    let client = client(&server).await;
    let items = client
        .call_all("Policy_GetPolicies", &params(&[("Offset", json!(5))]))
        .await
        .unwrap();
    assert_eq!(items, vec![json!({ "id": "f" })]);
}

#[tokio::test]
async fn retry_on_401_refreshes() {
    let server = MockServer::start().await;

    Mock::given(method("POST"))
        .and(path(TOKEN))
        .and(body_string_contains("grant_type=password"))
        .respond_with(ResponseTemplate::new(200).set_body_json(token_body("t1", "r1")))
        .expect(1)
        .mount(&server)
        .await;
    Mock::given(method("POST"))
        .and(path(TOKEN))
        .and(body_string_contains("grant_type=refresh_token"))
        .and(body_string_contains("refresh_token=r1"))
        .respond_with(ResponseTemplate::new(200).set_body_json(token_body("t2", "r2")))
        .expect(1)
        .mount(&server)
        .await;
    Mock::given(method("GET"))
        .and(path(POLICY))
        .and(header("authorization", "Bearer t1"))
        .respond_with(ResponseTemplate::new(401).set_body_json(problem(
            401,
            "Unauthorized",
            "token expired",
            "Unauthorized",
        )))
        .up_to_n_times(1)
        .mount(&server)
        .await;
    Mock::given(method("GET"))
        .and(path(POLICY))
        .and(header("authorization", "Bearer t2"))
        .respond_with(ResponseTemplate::new(200).set_body_json(json!({ "id": "p1" })))
        .expect(1)
        .mount(&server)
        .await;

    let client = client(&server).await;
    let got = client
        .call("Policy_GetPolicy", &policy("p1"), None)
        .await
        .unwrap();
    assert_eq!(got["id"], json!("p1"));
}

#[tokio::test]
async fn second_401_is_session_error() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;
    Mock::given(method("GET"))
        .and(path(POLICY))
        .respond_with(ResponseTemplate::new(401).set_body_json(problem(
            401,
            "Unauthorized",
            "session revoked",
            "Unauthorized",
        )))
        .expect(2)
        .mount(&server)
        .await;

    let client = client(&server).await;
    let err = client
        .call("Policy_GetPolicy", &policy("p1"), None)
        .await
        .unwrap_err();
    assert!(
        matches!(&err, Error::Session { message } if message == "session revoked"),
        "got {err:?}"
    );
    assert_eq!(err.status(), Some(401));
}

#[tokio::test]
async fn bad_password_is_auth_error() {
    let server = MockServer::start().await;
    Mock::given(method("POST"))
        .and(path(TOKEN))
        .respond_with(ResponseTemplate::new(400).set_body_json(problem(
            400,
            "Bad Request",
            "Invalid user name or password.",
            "InvalidCredentials",
        )))
        .expect(1)
        .mount(&server)
        .await;

    let err = Client::connect(cfg(&server.uri(), Some("v9")))
        .await
        .unwrap_err();
    assert!(
        matches!(&err, Error::Auth { status: 400, message } if message == "Invalid user name or password."),
        "got {err:?}"
    );
}

#[tokio::test]
async fn server_error_at_login_is_not_auth_error() {
    let server = MockServer::start().await;
    Mock::given(method("POST"))
        .and(path(TOKEN))
        .respond_with(ResponseTemplate::new(503).set_body_json(problem(
            503,
            "Service Unavailable",
            "Service is starting",
            "ServiceUnavailable",
        )))
        .expect(1)
        .mount(&server)
        .await;

    let err = Client::connect(cfg(&server.uri(), Some("v9")))
        .await
        .unwrap_err();
    assert!(matches!(err, Error::Api { status: 503, .. }), "got {err:?}");
}

#[tokio::test]
async fn logout_deletes_the_token() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;
    Mock::given(method("DELETE"))
        .and(path(TOKEN))
        .and(header("authorization", "Bearer t1"))
        .respond_with(ResponseTemplate::new(204))
        .expect(1)
        .mount(&server)
        .await;

    client(&server).await.logout().await.unwrap();
}

#[tokio::test]
async fn logout_twice_sends_one_request() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;
    Mock::given(method("DELETE"))
        .and(path(TOKEN))
        .respond_with(ResponseTemplate::new(204))
        .expect(1)
        .mount(&server)
        .await;

    let client = client(&server).await;
    client.logout().await.unwrap();
    client.logout().await.unwrap();
}

/// A refresh token the appliance no longer knows falls back to the password.
#[tokio::test]
async fn refused_refresh_falls_back_to_the_password() {
    let server = MockServer::start().await;
    Mock::given(method("POST"))
        .and(path(TOKEN))
        .and(body_string_contains("grant_type=password"))
        .respond_with(ResponseTemplate::new(200).set_body_json(token_body("t1", "r1")))
        .up_to_n_times(1)
        .mount(&server)
        .await;
    Mock::given(method("POST"))
        .and(path(TOKEN))
        .and(body_string_contains("grant_type=refresh_token"))
        .respond_with(ResponseTemplate::new(400).set_body_json(problem(
            400,
            "Bad Request",
            "Refresh token is not valid",
            "InvalidToken",
        )))
        .expect(1)
        .mount(&server)
        .await;
    Mock::given(method("POST"))
        .and(path(TOKEN))
        .and(body_string_contains("grant_type=password"))
        .respond_with(ResponseTemplate::new(200).set_body_json(token_body("t2", "r2")))
        .expect(1)
        .mount(&server)
        .await;
    Mock::given(method("GET"))
        .and(path(POLICY))
        .and(header("authorization", "Bearer t1"))
        .respond_with(ResponseTemplate::new(401))
        .mount(&server)
        .await;
    Mock::given(method("GET"))
        .and(path(POLICY))
        .and(header("authorization", "Bearer t2"))
        .respond_with(ResponseTemplate::new(200).set_body_json(json!({ "id": "p1" })))
        .expect(2)
        .mount(&server)
        .await;

    let client = client(&server).await;
    for _ in 0..2 {
        let got = client
            .call("Policy_GetPolicy", &policy("p1"), None)
            .await
            .unwrap();
        assert_eq!(got["id"], json!("p1"));
    }
}

/// A failed login must not be retried by every queued call.
#[tokio::test]
async fn failed_login_pauses_further_token_posts() {
    let server = MockServer::start().await;
    Mock::given(method("POST"))
        .and(path(TOKEN))
        .respond_with(ResponseTemplate::new(200).set_body_json(token_body("t1", "r1")))
        .up_to_n_times(1)
        .mount(&server)
        .await;
    Mock::given(method("POST"))
        .and(path(TOKEN))
        .respond_with(ResponseTemplate::new(503))
        .expect(2)
        .mount(&server)
        .await;
    Mock::given(method("GET"))
        .and(path(POLICY))
        .respond_with(ResponseTemplate::new(401))
        .mount(&server)
        .await;

    let client = client(&server).await;
    for _ in 0..5 {
        let err = client
            .call("Policy_GetPolicy", &policy("p1"), None)
            .await
            .unwrap_err();
        assert!(!matches!(err, Error::Auth { .. }), "{err}");
    }
}
