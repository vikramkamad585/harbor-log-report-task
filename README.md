# dynamo/log-report — Terminal-Bench 2 (Harbor) task

Parse an Apache-style access log into a small JSON summary report.

The agent is given `/app/access.log` and must write a JSON summary to
`/app/report.json` with the keys `total_requests`, `unique_ips`, and `top_path`.

## Layout

```
task.toml                 # Harbor manifest (artifacts, metadata, environment, timeouts)
instruction.md            # Task given to the agent (path, format, numbered success criteria)
environment/
  Dockerfile              # Base image pinned by @sha256; installs pytest + pytest-json-ctrf
  access.log              # Task input (the only file copied into the agent image)
solution/
  solve.py                # Reference solution
  solve.sh               # Oracle entrypoint -> python3 /solution/solve.py
tests/
  test_outputs.py         # 4 value-checking tests, one per success criterion
  test.sh                 # Verifier: plain pytest -> /logs/verifier/{reward.txt,ctrf.json}
```

## Expected output (from the fixed fixture)

```json
{"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}
```

## Reproduce locally

```bash
# Build the environment image
docker build -t log-report-env ./environment

# Oracle -> reward 1
docker run --rm -v "$PWD/solution:/solution:ro" -v "$PWD/tests:/tests:ro" log-report-env \
  bash -c 'bash /solution/solve.sh && bash /tests/test.sh && cat /logs/verifier/reward.txt'

# Nop agent (no solution) -> reward 0
docker run --rm -v "$PWD/tests:/tests:ro" log-report-env \
  bash -c 'bash /tests/test.sh; cat /logs/verifier/reward.txt'
```

Verified: oracle -> `reward=1` (4/4 tests pass), nop -> `reward=0` (4/4 fail),
and a bugged solution (wrong count) -> `reward=0` (only the affected test fails).
