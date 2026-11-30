#!/bin/bash
cd /mnt/c/Users/Antonow/Documents/tcc_v3
source ~/venv/bin/activate
set -a; source .env.anthropic; source .env.github; set +a
cognalys run outputs/rvsec_whobird_20261018/run10.toml > outputs/rvsec_whobird_20261018/run10.log 2>&1
echo "PIPELINE_EXIT=$?"
