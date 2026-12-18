# Design

## Why one Rust core

The old SDKs were generated separately for each language and API version.

- `veeam-az` 0.4.2 installed with its dependencies is 16.1 MB and 3,484 files. `veeam-spc` 0.5.0 is 77.9 MB.
- Every Veeam release meant regenerating, fixing and releasing each repo.

Here, auth, version negotiation, pagination, error mapping and the operation table live once in Rust. The wrappers only translate types.

| | Old Python package | 1.1 |
|---|---|---|
| Native code | none (all generated Python) | one extension module |
| Installed files, with dependencies | 3,484 | 187 (Pydantic included) |
| Go side | separate SDK | one shared library and a thin purego wrapper |

## Layout

```
specs/                      vbaz_rest_<version>.json, one per API version (v8, v9)
codegen/gen.py              merges the specs and writes the three generated files (stdlib only)
crates/veeam-az-core        Rust client: Config, Client::{connect, call, call_all, logout}
  src/generated.rs          operation table (method, path, params, first/last API version, older paths)
crates/veeam-az-py          PyO3 module veeam_az._core (abi3-py310, async through pyo3-async-runtimes)
crates/veeam-az-ffi         cdylib "veeam_az": a C ABI that passes JSON envelopes, used by Go
python/veeam_az             VeeamClient (dynamic snake_case methods), _api.pyi and models.pyi (generated types)
go/vaz                      Client over purego; operations.go (generated Op* constants)
```

## Key decisions

- **One merged operation table, not one client per version.** Each operation records the API versions that have it, and each query parameter records the version that added it. When a call names an operation or parameter the connected server doesn't support, it fails with `NotInVersion` before any request is sent.
- **Generic calls, generated models.** The core makes every call as `call(operation, params, body)` and returns the server's JSON, so a new VBAZ release is still one spec file. The wrappers parse that JSON into generated types: Pydantic v2 models in Python (`veeam_az.models`, with the 0.x class, field and enum names, merged across all spec versions) and structs in Go (`go/vaz/models`). Both are lenient: unknown fields are kept, unknown enum values are accepted, and a value that contradicts the spec is dropped with a warning instead of failing the call. `call_raw` and `call_all_raw` return the JSON unparsed.
- **Version negotiation.** If `api_version` isn't set, the client probes `GET /api/vN/system/about` for each known version (2xx, 401 or 403 means the version is served) and picks the newest version that both sides know. Python spells versions as 0.x did (`"8"`, `"9"`); the Rust core and Go use `"v8"`, `"v9"`, and both accept either spelling.
- **Paths that move.** v8 and v9 share every path apart from the `/api/vN` prefix. If a later version moves an operation, the table keeps the older paths per version and the core sends each call to the path the connected version uses. Parameters that a later version drops stay optional in the stubs.
- **Pagination.** Pages carry `results`, `totalCount` and the `limit` the server applied; the `_all` variants stop on a short page or once `totalCount` is reached.
- **Auth.** `POST /api/oauth2/token` with a form body (refresh grant first, then the password grant); logout is `DELETE /api/oauth2/token`. A caller can also pass an existing access token, which is used as is and never refreshed.
- **Errors.** Five categories, identical in all three languages:
  - `Api` (with status and Veeam `errorCode`)
  - `Auth`
  - `NotInVersion`
  - `Unsupported`
  - `Transport`

  Argument errors come from the wrappers.
- **TLS.** rustls on the ring backend; a custom CA can be passed as PEM. `verify_tls=false` exists for lab servers.
- **Go without cgo.** purego loads the library at runtime, so `go build` needs no C toolchain and cross-compiles normally.

## Limits of the prototype

- Binary and multipart operations (file downloads and uploads) return `Unsupported`.
- A Go `context` is checked before a call but does not cancel a request already in flight.
- Go users need the native library, which each GitHub release attaches per platform. A `go:embed` of every platform's library (zero setup, a bigger module) is still an option for later.
- Token refresh is implemented but only exercised by the mock tests, not by a real VBAZ server yet.

## Migration from 0.x (1.1)

1.1 keeps the 0.x API wherever it can, so most 0.x code runs unchanged:

- Results are models again: `policy.snapshot_status`, `models.Policy`, `JobStatus.SUCCESS`. Fields are snake_case, and dates and enums are parsed as in 0.x.
- The 0.x import paths still work: `veeam_az.v9.models`, `veeam_az.v9.api.policy` (call `policy_get_policies.asyncio` through `vaz.call(...)`), `veeam_az.v9.errors.UnexpectedStatus` (now `ApiError`), and `veeam_az.v9.types.UNSET`, which is now `None`.
- `VeeamClient(host, api_version, verify_ssl, username=..., password=..., token=..., timeout=...)` and `await client.connect()` work as before; `api_version` accepts the 0.x spellings (`"8"`, `"v8.1"`, `"9.0"`) and `host` may be a bare name or IPv6 address. Leaving `api_version` unset now negotiates the newest version both sides speak.
- Errors are raised (`ApiError`, `AuthError`, ...) instead of being returned as an error model. `VeeamAuthenticationError` is an alias for `AuthError`.
- Every operation is also a method in snake_case (`await vaz.policy_get_policies(limit=50)`), which is the recommended style for new code.

The language-specific repos keep their `-python` and `-go` names and are archived. The PyPI package keeps the name `veeam-az`.
