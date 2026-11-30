#!/bin/bash
# rssreader: waits for the main lot's RVSec to free the emulator, then RVSec + Cognalys.
set -u
cd /mnt/c/Users/Antonow/Documents/tcc_v3
source ~/venv/bin/activate
M=outputs/rvsec_misuse_20261016
O=$M/rssreader
A=$(realpath $O)
until grep -q "rvsec-run exit" $M/driver.nohup; do sleep 60; done
echo "== $(date -Iseconds) rvsec-run"
cognalys rvsec-run $O/apks --sources $O/sources.csv --tools monkey:fast,ape:sata --timeout 600 -o $O/findings.jsonl > $O/rvsec_run.out 2>&1
echo "== rvsec-run exit $?"; tail -6 $O/rvsec_run.out
[ -s $O/findings.jsonl ] || { echo "no findings"; exit 3; }
cognalys check $O/findings.jsonl
sed -e "s|$(realpath $M)/findings.jsonl|$A/findings.jsonl|" -e "s|$(realpath $M)/run\"|$A/run\"|" -e "s|$(realpath $M)/clones|$A/clones|" $M/run.toml > $O/run.toml
echo "== $(date -Iseconds) cognalys run"
cognalys run $O/run.toml > $O/pipeline.log 2>&1
echo "PIPELINE_EXIT=$?"
tail -12 $O/pipeline.log
