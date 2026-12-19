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

> **1.1.** This repository replaces [veeam-az-python](https://github.com/Cenvora/veeam-az-python) and the separate Go SDK. The PyPI package keeps the name `veeam-az`, and 1.1 keeps the 0.x models and imports. [DESIGN.md](DESIGN.md) explains the design and lists what changed from 0.x.

## Why one core

The HTTP client, login, token refresh, version negotiation and pagination are written once, in Rust. Each language wrapper is a thin layer over that core, so a new Veeam release means one change in one repository instead of one per language.

| | veeam-az 0.4.2 (Python) | veeam-az 1.1 |
| --- | --- | --- |
| Installed, with dependencies | 16.1 MB, 3,484 files | 11.9 MB, 187 files |
| API versions | one generated package per version | one operation table for all versions |
| Languages | Python | Python, Go, Rust |

| Language | Package | How it reaches the core |
| --- | --- | --- |
| Python ≥3.10 | `veeam-az` on PyPI (abi3 wheel) | PyO3 extension module |
| Go ≥1.25 | `github.com/Cenvora/veeam-az/go/vaz` | C ABI library loaded with purego (no cgo) |
| Rust | `veeam-az-core` crate | native |

[benchmarks/](benchmarks/README.md) compares 0.4.2 and 1.1 on startup, memory, latency and CPU.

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
The client keeps the 0.x API: build it, then `connect()` (or let the first call connect).

```python
import asyncio
from veeam_az import VeeamClient


async def main():
    vaz = VeeamClient(
        "https://vaz.example.com",
        verify_ssl=False,  # VBAZ ships a self-signed certificate
        username="administrator",
        password="SuperSecretPassword",
    )
    await vaz.connect()
    print(vaz.api_version)  # negotiated, e.g. "9"

    # use the client...

    await vaz.close()


asyncio.run(main())
```

`VeeamClient` is also an async context manager that logs out on exit:

```python
async with VeeamClient(base_url, username=username, password=password) as vaz:
    ...
```

If you leave `api_version` unset, the client picks the newest version that both the server and this library speak. Pass `api_version="8"` to pin one (`"v8"`, `"8.0"` and `"8.1"` work too, as in 0.x). `verify_ssl` takes `True`, `False`, a CA bundle path or an `ssl.SSLContext`, as in 0.x; `ca_pem="-----BEGIN CERTIFICATE-----..."` trusts a certificate given as text. Redirects are refused by default (`follow_redirects=True` allows them for a server you trust), and each response body is capped at 16 MiB (`max_response_bytes=0` lifts the cap). The Go client has the same two settings, `FollowRedirects` and `MaxResponseBytes`. Instead of a username and password you can pass an existing access token with `token=`; the client uses it as is and never refreshes it.

#### Timeouts
Every request times out after 30 seconds by default. Pass `timeout=` in seconds to change it.

#### Detect the API version and port

The REST API has no endpoint that reports its supported versions. `detect_api_version` probes `GET /api/vN/system/about` for each version it knows: a server that serves a version answers with data or asks for a login (401 or 403); any other answer means the version isn't served. It needs no credentials. It returns the newest version both sides speak, or `None` if none answered:

```python
from veeam_az import detect_api_version, detect_rest_api

api_version = await detect_api_version("https://vaz.example.com", verify_ssl=False)
```

If you don't know the port either, `detect_rest_api` finds both at once. VBAZ serves the REST API on 443 by default; pass `ports=` if yours was changed:

```python
endpoint = await detect_rest_api("vaz.example.com", verify_ssl=False)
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
Every operation is a method named after its operation ID in snake_case. Path parameters can be positional, and everything else is a keyword argument. Results are Pydantic models from `veeam_az.models`, with the same class, field and enum names as 0.x:

```python
from veeam_az import models

policy = await vaz.policy_get_policy("6f2c7b1e-...")  # models.Policy
policies = await vaz.policy_get_policies_all()  # list[models.Policy]
for policy in policies:
    if policy.snapshot_status == models.JobStatus.ERROR:
        print(policy.name, policy.next_execution_time)  # snake_case fields; datetimes and enums are parsed
```

Request bodies can be models or plain dicts. A field named after a Python builtin gets a trailing underscore (`list_`).

Models accept and keep fields the spec doesn't list (`policy.additional_properties`, `policy["newField"]`), and enums accept values the spec doesn't list yet, so a newer server doesn't break parsing. If the server sends a value that contradicts the spec (a string where the spec says a number, say), that value is dropped to `None` with a warning instead of failing the whole call. `to_dict()` and `from_dict()` convert to and from the server's camelCase JSON. To skip the models, `call_raw("policy_get_policy", {"policyId": id})` and `call_all_raw(...)` return plain JSON.

Code written for 0.x keeps working: `from veeam_az.v9.models import Policy`, `from veeam_az.v9.api.policy import policy_get_policies` with `await vaz.call(policy_get_policies.asyncio, ...)`, `vaz.api("policy")`, and `VeeamAuthenticationError` all resolve to the new classes. The one difference: a failed call raises (see Errors below) instead of returning an error model.

#### Pagination
List operations take `offset` and `limit` (sent as `Offset` and `Limit`) and return one page (`models.PageOfPolicy` and the like, with `results` and `total_count`). Every paginated operation has an `_all` twin that follows the pages for you and returns the combined `results`:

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

// One typed method per operation, named after its operationId, returning structs from vaz/models.
policy, err := c.Policy_GetPolicy(ctx, id) // *models.Policy
fmt.Println(*policy.Name)

// Optional query parameters go in a <Name>Params struct.
page, err := c.Policy_GetPolicies(ctx, &vaz.Policy_GetPoliciesParams{Limit: vaz.Ptr(int64(50))}) // *models.PageOfPolicy

// <Name>All follows the pagination for you and returns every item.
policies, err := c.Policy_GetPoliciesAll(ctx, nil) // []models.Policy

// Find the port and API version without credentials (nil ports means 443).
endpoint, err := vaz.DetectRESTAPI(ctx, "vaz.example.com", nil, vaz.ProbeOptions{InsecureSkipVerify: true})
```

Each method's doc comment names the HTTP route and the first API version that has it; calling it against an older server returns a `not_in_version` error.

Fields are pointers, so a field the server left out is `nil`. Date-time fields are `models.Time`, which embeds `time.Time`, reads timestamps with or without a zone, and keeps text it can't parse in `Raw`. When a server sends a value of the wrong type for a field, the call still succeeds: that field is left zero and `Config.OnSpecMismatch` is called, or a warning is logged with `log/slog` if it's nil. The untyped `Call`, `CallInto` and `CallAll` (`json.RawMessage`) take the same operations.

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
