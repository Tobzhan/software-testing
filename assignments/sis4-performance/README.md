# SIS 4 performance test

This assignment measures how the Week 12 server behaves as the number of concurrent users rises. The server has three request slots instead of the handout's five. Both routes use the same 50 ms service delay. Each returns a small synthetic JSON response. The target has two fixed request paths and no stored data.

## Reproduce the run

Use Python 3.11 or newer. From the repository root, run these commands in Bash.

```bash
cd assignments/sis4-performance
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
bash run.sh
```

The script starts the supplied server on `127.0.0.1:8000`, runs the profiles below and stops the server. The port must be free. The default output directory is `results-replay/`. Pass a new directory name or path to repeat the run without overwriting existing output, for example `bash run.sh my-results`.

| Setting | Value |
| --- | --- |
| Concurrent users | 20, 50, 65, 90 and 120, in separate runs |
| Ramp-up | 30 users per second |
| Duration | 77 seconds per run, including ramp-up and a 12-second warm-up after all users have spawned |
| Request mix | 70% `GET /items`, 30% `GET /items/42` |
| Pacing | Uniform random wait of 0.5 to 1.5 seconds after each response |
| Request timeout | 5 seconds |
| Source of mix | Assumed browsing pattern from the handout |

Locust resets statistics at the end of warm-up and exports endpoint and aggregate statistics for the measurement window. History CSVs also show samples from ramp-up and warm-up. The count drops when the measurement begins. The [recorded CSVs](results/) use the prefix `users-N` for each load level. Read the `Aggregated` row in each `_stats.csv` for the overall results. See the [forecast](PREDICTION.md) and [report](REPORT.md).
