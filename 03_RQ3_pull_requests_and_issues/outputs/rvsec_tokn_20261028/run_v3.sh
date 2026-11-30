#!/bin/bash
cd /mnt/c/Users/Antonow/Documents/tcc_v3
source ~/venv/bin/activate
set -a; source .env.openai; source .env.github; set +a
cognalys run outputs/rvsec_tokn_20261028/run_v3.toml > outputs/rvsec_tokn_20261028/run_v3.log 2>&1
echo "PIPELINE_EXIT=$?"
cognalys results outputs/rvsec_tokn_20261028/run_v3
