<h1 align="center">
<br>
<img src="https://raw.githubusercontent.com/Cenvora/veeam-az/main/media/Veeam_logo_2024_RGB_main_20.png"
     alt="Veeam Logo"
     height="100">
<br>
<br>
Veeam Backup for Microsoft Azure API Client
</h1>

<h4 align="center">
One Rust core with Python and Go wrappers for the Veeam Backup for Microsoft Azure REST API
</h4>

<!-- Summary -->
This project is an independent, open source client for the Veeam Backup for Microsoft Azure <a href="https://helpcenter.veeam.com/references/vbazure/9/rest/">REST API</a>. It is not affiliated with, endorsed by, or sponsored by Veeam Software.
<!-- Summary -->

> **1.0.** This repository replaces [veeam-az-python](https://github.com/Cenvora/veeam-az-python) and the separate Go SDK. The PyPI package keeps the name `veeam-az`; pin `veeam-az<1` to stay on the 0.x code. [DESIGN.md](DESIGN.md) explains why, and what changes in 1.0.

## Why one core

The HTTP client, login, token refresh, version negotiation and pagination are written once, in Rust. Each language wrapper is a thin layer over that core, so a new Veeam release means one change in one repository instead of one per language.

| | veeam-az 0.4.2 (Python) | veeam-az 1.0 |
| --- | --- | --- |
| Installed, with dependencies | 16.1 MB, 3,484 files | 3.7 MB, 16 files |
| API versions | one generated package per version | one operation table for all versions |
| Languages | Python | Python, Go, Rust |

| Language | Package | How it reaches the core |
| --- | --- | --- |
| Python ≥3.10 | `veeam-az` on PyPI (abi3 wheel) | PyO3 extension module |
| Go ≥1.25 | `github.com/Cenvora/veeam-az/go/vaz` | C ABI library loaded with purego (no cgo) |
| Rust | `veeam-az-core` crate | native |

[benchmarks/](benchmarks/README.md) compares 0.4.2 and 1.0 on startup, memory, latency and CPU.

## Supported Versions

<table>
  <tr><th>VBAZ Version</th><th>API Version</th><th>Supported</th></tr>
  <tr><td>9.x</td><td>v9</td><td>&#9989;</td></tr>
  <tr><td>8.x</td><td>v8</td><td>&#9989;</td></tr>
  <tr><td>&lt; 8.0</td><td>&lt; v8</td><td>&#10060;</td></tr>
</table>

All 387 operations are available in every language, on both API versions. Each operation and query parameter records which API versions have it. If the connected server's version can't serve a call, the client refuses it with a clear error instead of sending it and getting an error back. If a future version moves an operation to a new path, the client sends each call to the path the connected version uses.

## How to support new API versions

No local tooling is needed:

1. Download the new version's OpenAPI JSON from the VBAZ server's Swagger UI (see [Evaluation with Swagger UI](https://helpcenter.veeam.com/references/vbazure/9/rest/) in the REST reference).
2. On GitHub, open the `specs/` folder and choose **Add file → Upload files**. Upload the spec as `vbaz_rest_vN.json`, then pick **Create a new branch and start a pull request**.
3. The *Regenerate* workflow runs the code generator and commits the regenerated Rust, Python and Go files to your pull request. CI then builds and tests all three languages.
4. Add the release to the table above, merge, and publish a GitHub release. The release workflow builds the wheels and native libraries and publishes them to PyPI.

To do it locally instead, put the spec in `specs/`, run `python codegen/gen.py` (standard library only), and commit the result.

## Install

### From PyPI
```sh
pip install veeam-az
```

### Go
```sh
go get github.com/Cenvora/veeam-az/go@latest
```
Download the native library for your platform from the [releases page](https://github.com/Cenvora/veeam-az/releases). The Go package looks for it in `$VEEAM_AZ_LIB`, then next to the executable, then on the system library path. The file is `veeam_az.dll`, `libveeam_az.so` or `libveeam_az.dylib`, depending on the platform.

### From Source
```sh
git clone https://github.com/Cenvora/veeam-az.git
cd veeam-az
pip install maturin
maturin develop            # builds the Rust core and installs the Python package
```

## Usage

### Python

#### Create a client and connect
```python
import asyncio
from veeam_az import VeeamClient


async def main():
    vaz = await VeeamClient.connect(
        "https://vaz.example.com",
        "administrator",
        "SuperSecretPassword",
        verify_tls=False,  # VBAZ ships a self-signed certificate
    )
    print(vaz.api_version)  # negotiated, e.g. "v9"

    # use the client...

    await vaz.logout()


asyncio.run(main())
```

`VeeamClient` is also an async context manager that logs out on exit:

```python
async with await VeeamClient.connect(base_url, username, password) as vaz:
    ...
```

If you leave `api_version` unset, the client picks the newest version that both the server and this library speak. Pass `api_version="v8"` to pin one. Instead of `verify_tls=False`, you can trust the server's own certificate with `ca_pem="-----BEGIN CERTIFICATE-----..."`.

#### Timeouts
Every request times out after 30 seconds by default. Pass `timeout=` in seconds to change it.

#### Detect the API version and port

The REST API has no endpoint that reports its supported versions. `detect_api_version` probes `GET /api/vN/system/about` for each version it knows: a server that serves a version answers with data or asks for a login (401 or 403); any other answer means the version isn't served. It needs no credentials. It returns the newest version both sides speak, or `None` if none answered:

```python
from veeam_az import detect_api_version, detect_rest_api

api_version = await detect_api_version("https://vaz.example.com", verify_tls=False)
```

If you don't know the port either, `detect_rest_api` finds both at once. VBAZ serves the REST API on 443 by default; pass `ports=` if yours was changed:

```python
endpoint = await detect_rest_api("vaz.example.com", verify_tls=False)
if endpoint:
    print(endpoint.port, endpoint.api_version)  # e.g. 443 v9
    base_url = f"https://vaz.example.com{endpoint.base_url_suffix}"
```

Detect once and store the result rather than detecting on every start. Otherwise a server upgrade would move you onto a newer API version without warning.

To check before calling whether a version has an operation, or one of its parameters, use `supports`. It reads the specs compiled into the SDK and makes no request:

```python
from veeam_az import supports

supports("v7", "policy_get_policies")  # False: v7 isn't a VBAZ API version
supports("v9", "policy_get_policies", "policy_name")  # True
supports("v9", "policy_create_policy", "body")  # True: it takes a request body
```

#### Call an API endpoint
Every operation is a method named after its operation ID in snake_case. Path parameters can be positional, and everything else is a keyword argument. Results are plain JSON (`dict` or `list`), exactly as the server sends them.

```python
about = await vaz.system_get_about()
policy = await vaz.policy_get_policy("6f2c7b1e-...")
sessions = await vaz.policy_start_policy("6f2c7b1e-...")
```

Generated stubs type every method, argument and result. Responses and request bodies are `TypedDict`s from `veeam_az.models`, and enums are string `Literal`s. A type checker such as [ty](https://github.com/astral-sh/ty) or pyright then catches a misspelt key, a wrong enum value or a bad body before the call is made. At runtime they are still plain dicts, so the typing costs nothing:

```python
from veeam_az import models

policies: list[models.Policy] = await vaz.policy_get_policies_all()
new = models.NewPolicyFromClient(tenantId=..., serviceAccountId=..., regions=[...])  # a plain dict at runtime
```

Keys keep the server's camelCase (`policy["nextExecutionTime"]`), and dates, UUIDs and enums stay strings, exactly as they arrive. You can also call any operation by name: `await vaz.call("Policy_GetPolicies", {"Limit": 50})`.

#### Pagination
List operations take `limit` and `offset` (sent as `Limit` and `Offset`) and return one page (`{"offset", "limit", "totalCount", "results"}`). Every paginated operation has an `_all` twin that follows the pages for you and returns the combined `results`:

```python
page = await vaz.policy_get_policies(limit=50, offset=0)
policies = await vaz.policy_get_policies_all()
```

#### Errors
The client handles authentication for you:

- An expired token is refreshed once, even when several calls need it at the same time.
- If the server refuses the refresh, the client falls back to the password login.
- A call that hits a revoked session is retried once after a fresh login.

| Exception | Meaning | What to do |
| --- | --- | --- |
| `veeam_az.AuthError` | The server refused the username or password. | Ask for new credentials. |
| `veeam_az.SessionError` | The server rejected the session even after a fresh login. | Retry later; it isn't a credentials problem. |
| `veeam_az.ApiError` | The server returned an error. `.status` holds the HTTP status, `.code` Veeam's `errorCode`, `.message` the problem's `detail` (or `title`), and `.body` the parsed RFC 7807 problem body, if any. | Depends on the call. |
| `veeam_az.NotInVersionError` | The operation or parameter needs a different API version than the server has. | Upgrade VBAZ or skip the feature. |
| `veeam_az.TransportError` | The server couldn't be reached, or the request timed out. | Treat as transient. |

All of them subclass `veeam_az.VeeamError`. `AuthError` and `SessionError` also subclass `PermissionError`, so code that catches `PermissionError` keeps working.

### Go

```go
c, err := vaz.Connect(ctx, vaz.Config{
    BaseURL:            "https://vaz.example.com",
    Username:           "administrator",
    Password:           "SuperSecretPassword",
    InsecureSkipVerify: true, // VBAZ ships a self-signed certificate
})
if err != nil {
    return err
}
defer c.Logout(ctx)

var policy struct{ ID, Name string }
err = c.CallInto(ctx, vaz.OpPolicy_GetPolicy, vaz.Params{"policyId": id}, nil, &policy)

policies, err := c.CallAll(ctx, vaz.OpPolicy_GetPolicies, nil)

// Find the port and API version without credentials (nil ports means 443).
endpoint, err := vaz.DetectRESTAPI(ctx, "vaz.example.com", nil, vaz.ProbeOptions{InsecureSkipVerify: true})
```

Errors are `*vaz.Error` values. Each has a `Kind`: `api`, `auth`, `session`, `not_in_version`, `unsupported`, `transport` or `argument`. API errors also carry `Status` and `Code`.

## Development

```sh
cargo test --workspace                       # Rust core, with a mock VBAZ server
cargo build --release -p veeam-az-ffi
maturin develop && pytest python/tests       # Python
ruff format --check . && ruff check . && ty check   # Python lint and types
cd go && VEEAM_AZ_LIB=../target/release/libveeam_az.so go test ./...   # Go
```

## Contributing
1. Fork the repository
2. Create a feature branch
3. Make your changes, with tests
4. Submit a pull request

## 🤝 Core Contributors
This project is made possible thanks to the efforts of:

- [Jonah May](https://github.com/JonahMMay)
- [Maurice Kevenaar](https://github.com/mkevenaar)

We’re grateful for their continued support and contributions.

## License

Apache-2.0
