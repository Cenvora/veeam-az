# Benchmarks: veeam-az 0.4.2 (pure Python) vs 1.1 (Rust core)

Both SDKs run against the same local mock VBAZ server (`mock_vbaz.py`) with the API version pinned to v9, so the numbers measure what the SDK itself costs: startup, memory, CPU and per-call overhead. A real VBAZ server adds network and server time on top of both.

Each run is a fresh Python process. The workload logs in, then fetches one page of 200 virtual machine policies (`GET /api/v9/policies/virtualMachines?Limit=200`, the call a monitoring integration polls through `policy_get_policies`) 200 times in sequence and 200 more times across 20 concurrent tasks.

Results (pending: rerun on the 1.1 release wheel; WSL2 Ubuntu on Windows 11, AMD Ryzen 7 7800X3D, Python 3.13):

Median of 7 fresh-process runs each.

| Metric | veeam-az 0.4.2 | veeam-az 1.1 (Rust core) | Change |
|---|---:|---:|---:|
| (rerun `run.py` with 7 runs and paste its table here) | | | |

- *Install size* counts each SDK's whole dependency closure: httpx, attrs, dateutil and others for 0.4.2; Pydantic (most of it `pydantic-core`) and its dependencies for 1.1.
- *Process start to first result* includes import and first-call costs and is the fairer startup figure.
- *RSS after 400 calls* is the better guide to what a long-running integration holds.
- Both SDKs return model objects: attrs classes in 0.4.2, Pydantic models (same names) built from the JSON the Rust core fetched in 1.1.

## Re-running

```sh
uv venv -p 3.13 old && uv pip install -p old veeam-az==0.4.2 psutil
uv venv -p 3.13 new && uv pip install -p new veeam-az psutil   # or a locally built wheel
python benchmarks/run.py old/bin/python new/bin/python "" \
    old/lib/python3.13/site-packages/veeam_az new/lib/python3.13/site-packages/veeam_az 7
```
