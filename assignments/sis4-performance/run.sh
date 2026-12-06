#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "$0")"
output_dir=${1:-results-replay}
mkdir -- "$output_dir"

python -u target.py > "$output_dir/target.log" 2>&1 &
target_pid=$!
trap 'kill "$target_pid" 2>/dev/null || true; wait "$target_pid" 2>/dev/null || true' EXIT

for attempt in {1..50}; do
    if grep -q '^listening on http://127.0.0.1:8000$' "$output_dir/target.log"; then
        break
    fi
    sleep 0.1
done

if ! kill -0 "$target_pid" 2>/dev/null || ! grep -q '^listening on http://127.0.0.1:8000$' "$output_dir/target.log"; then
    cat "$output_dir/target.log" >&2
    exit 1
fi

for users in 20 50 65 90 120; do
    python -m locust -f locustfile.py --host http://127.0.0.1:8000 \
        --headless --users "$users" --spawn-rate 30 --run-time 66s \
        --reset-stats --only-summary --exit-code-on-error 0 \
        --csv "$output_dir/users-${users}" > "$output_dir/users-${users}.log" 2>&1 || {
        cat "$output_dir/users-${users}.log" >&2
        exit 1
    }
done
