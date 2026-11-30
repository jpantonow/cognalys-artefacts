#!/bin/bash
# Grocy rerun with the behaviour review, after the research-effort experiment.

while [ -d /mnt/c/Users/Antonow/Documents/tcc_v3/outputs/.repository_usage.lock ]; do sleep 30; done
cd /mnt/c/Users/Antonow/Documents/tcc_v3
source ~/venv/bin/activate
set -a; source .env.openai >/dev/null; source .env.github >/dev/null; set +a
echo "== $(date -Iseconds) grocy v4"
cognalys run outputs/rvsec_grocy_20261022/run_v4.toml > outputs/rvsec_grocy_20261022/run_v4.log 2>&1
echo "== $(date -Iseconds) grocy v4 exit $?"
