# Design

## Why one Rust core

The old SDKs were generated separately for each language and API version.

- `veeam-az` 0.4.2 installed with its dependencies is 16.1 MB and 3,484 files. `veeam-spc` 0.5.0 is 77.9 MB.
- Every Veeam release meant regenerating, fixing and releasing each repo.

Here, auth, version negotiation, pagination, error mapping and the operation table live once in Rust. The wrappers only translate types.

| | Old Python wheel | This prototype |
|---|---|---|
| Native code | none (all generated Python) | one native extension module |
| Installed | 16.1 MB, 3,484 files | 3.7 MB, 16 files |
| Go side | separate SDK | 3.2 MB library and about 330 lines of Go |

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
- **Generic JSON calls instead of generated models.** A call is `call(operation, params, body)` and returns the server's JSON. This is what keeps the package small and a new VBAZ release to one spec file. Types come from generated stubs (Python: `_api.pyi` plus `models.pyi`, a `TypedDict` for every schema, merged across all spec versions) and constants (Go). The TypedDicts exist only for type checkers; `models.py` maps each name to `dict` or `str` at runtime, so importing them costs nothing.
- **Version negotiation.** If `api_version` isn't set, the client probes `GET /api/vN/system/about` for each known version (2xx, 401 or 403 means the version is served) and picks the newest version that both sides know.
- **Paths that move.** v8 and v9 share every path apart from the `/api/vN` prefix. If a later version moves an operation, the table keeps the older paths per version and the core sends each call to the path the connected version uses. Parameters that a later version drops stay optional in the stubs.
- **Auth.** `POST /api/oauth2/token` with a form body (refresh grant first, then the password grant); logout is `DELETE /api/oauth2/token`.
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

## Migration (breaking: 1.0)

- Responses are dicts and lists, not attrs model objects. Code like `policy.name` becomes `policy["name"]`. The stubs type them as `TypedDict`s (`veeam_az.models`), so a type checker still knows every key; dates, UUIDs and enums stay strings.
- Errors are raised (`ApiError`, `AuthError`, ...) instead of being returned as an error model, and there is no `UNSET`: a missing optional key is simply absent.
- Method names follow the spec's operationId in snake_case. The old `vc.call(vc.api("policy").policy_get_policies, limit=50)` call becomes `await vaz.policy_get_policies(limit=50)`.
- The Home Assistant integrations must pin `veeam-az>=1.0,<2` and update their coordinator code in the same release.

## Repositories

The plan is to reuse the original names for the unified SDKs (`Cenvora/veeam-br`, `veeam-365`, `veeam-one`, `veeam-spc` and `veeam-az`, all built the same way). The existing language-specific repos keep their `-python` and `-go` names and are archived once 1.0 ships. The PyPI package keeps the name `veeam-az`.
