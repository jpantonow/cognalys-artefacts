#!/bin/bash
cd /mnt/c/Users/Antonow/Documents/tcc_v3
source ~/venv/bin/activate
set -a; source .env.openai; source .env.github; set +a
cognalys run outputs/rvsec_sslctx_20261017/run7.toml > outputs/rvsec_sslctx_20261017/run7.log 2>&1
echo "PIPELINE_EXIT=$?"
