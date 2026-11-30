#!/bin/bash
# Lote de interoperabilidade RVSec -> Cognalys com apps escolhidos por misuse provável de JCA/JSSE.
set -u
cd /mnt/c/Users/Antonow/Documents/tcc_v3
source ~/venv/bin/activate
set -a; source .env.openai; source .env.github; set +a
O=outputs/rvsec_whobird_20261018
A=$(realpath $O)
PKGS="org.woheller69.whobird"
echo "== $(date -Iseconds) fdroid-build"
cognalys fdroid-build $PKGS -o $O --work-dir ~/rvsec_builds/whobird_20261018 > $O/build.log 2>&1
echo "== fdroid-build exit $?"; tail -15 $O/build.log
ls $O/apks/*.apk >/dev/null 2>&1 || { echo "no APK built"; exit 2; }
echo "== $(date -Iseconds) rvsec-run"
cognalys rvsec-run $O/apks --sources $O/sources.csv --tools monkey:fast,ape:sata --timeout 600 --rvsec-home ~/external/rvsec -o $O/findings.jsonl > $O/rvsec_run.out 2>&1
echo "== rvsec-run exit $?"; cat $O/rvsec_run.out | tail -20
[ -s $O/findings.jsonl ] || { echo "no findings"; exit 3; }
cognalys check $O/findings.jsonl
cat > $O/run.toml <<TOML
findings = ["$A/findings.jsonl"]
run-dir = "$A/run"
llm-provider = "openai"
llm-model = "gpt-5.6-terra"
llm-endpoint = "https://api.openai.com/v1"
llm-reasoning-effort = "high"
validate-build = true
approve-review-only-for-validation = true
generate-previews = true
online-dependency-resolution = true
cloned-projects-dir = "$A/clones"
llm-max-output-tokens = 32768
llm-timeout = 600
spec-model = "gpt-5.6-terra"
TOML
echo "== $(date -Iseconds) cognalys run"
cognalys run $O/run.toml > $O/pipeline.log 2>&1
echo "PIPELINE_EXIT=$?"
tail -30 $O/pipeline.log
