#!/bin/bash
# Grocy rerun with joint findings, replanning after regressions and the no-impact outcome.
while pgrep -f '/tmp/rvsec_queue_grocy4' >/dev/null; do sleep 60; done
while [ -d /mnt/c/Users/Antonow/Documents/tcc_v3/outputs/.repository_usage.lock ]; do sleep 30; done
cd /mnt/c/Users/Antonow/Documents/tcc_v3
source ~/venv/bin/activate
set -a; source .env.openai >/dev/null; source .env.github >/dev/null; set +a
echo "== $(date -Iseconds) grocy v5"
cognalys run outputs/rvsec_grocy_20261022/run_v5.toml > outputs/rvsec_grocy_20261022/run_v5.log 2>&1
echo "== $(date -Iseconds) grocy v5 exit $?"
