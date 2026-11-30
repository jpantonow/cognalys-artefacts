#!/bin/bash
cd /mnt/c/Users/Antonow/Documents/tcc_v3
source ~/venv/bin/activate
set -a; source .env.openai; source .env.github; set +a
cognalys run outputs/rerun_correcoes_20261022/run.toml > outputs/rerun_correcoes_20261022/run.log 2>&1
echo "PIPELINE_EXIT=$?"
