# Benchmarks: veeam-az 0.4.2 (pure Python) vs 1.0 (Rust core)

Both SDKs run against the same local mock VBAZ server (`mock_vbaz.py`) with the API version pinned to v9, so the numbers measure what the SDK itself costs: startup, memory, CPU and per-call overhead. A real VBAZ server adds network and server time on top of both.

Each run is a fresh Python process. The workload logs in, then fetches one page of 200 virtual machine policies (`GET /api/v9/policies/virtualMachines?Limit=200`, the call a monitoring integration polls through `policy_get_policies`) 200 times in sequence and 200 more times across 20 concurrent tasks.

Results (2026-12-17; Windows 11 with the benchmark in WSL Ubuntu, AMD Ryzen 7 7800X3D, `_core` release build):

Median of 7 fresh-process runs each; old dependency closure = 11 distributions.

| Metric | veeam-az 0.4.2 | veeam-az 1.0 (Rust core) | Change |
|---|---:|---:|---:|
| Install size, package + deps (MB) | 16.1 | 3.7 | 4.3x smaller |
| Installed files | 3,484 | 16 | 218x fewer |
| Import time (ms) | 3 | 5 | 1.7x slower |
| Process start to first result (ms) | 815 | 194 | 4.2x faster |
| RSS after import (MB) | 19.8 | 22.8 | 1.2x larger |
| RSS after first call (MB) | 64.2 | 27.0 | 2.4x smaller |
| RSS after 400 calls / peak (MB) | 66.8 | 54.5 | 1.2x smaller |
| Latency p50, 200 policies (ms) | 5.32 | 2.45 | 2.2x faster |
| Latency p95 (ms) | 5.91 | 2.94 | 2.0x faster |
| Sequential calls/s | 178 | 401 | 2.3x faster |
| Concurrent calls/s (20 tasks) | 208 | 922 | 4.4x faster |
| CPU per call (ms) | 4.78 | 2.08 | 2.3x faster |

- *Install size* counts the old SDK's whole dependency closure (httpx, attrs, dateutil and others) against the new package's single native module.
- *Import time* is a few milliseconds for both: most of 0.4.2's startup cost (and memory) lands on the first call, which is why its *start to first result* is so much longer.
- The new SDK returns plain `dict`/`list` values; 0.4.2 builds attrs model objects, which accounts for much of its CPU per call.

## Re-running

```sh
uv venv old && uv pip install -p old veeam-az==0.4.2 psutil
uv venv new && uv pip install -p new veeam-az psutil   # or a locally built wheel
python benchmarks/run.py old/bin/python new/bin/python "" \
    old/lib/python3.*/site-packages/veeam_az new/lib/python3.*/site-packages/veeam_az 7
```
