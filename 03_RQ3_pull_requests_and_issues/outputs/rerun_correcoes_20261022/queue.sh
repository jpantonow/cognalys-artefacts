#!/bin/bash
# Espera a run do EinkBro (que segura .repository_usage.lock) terminar e dispara esta rodada.
while pgrep -f "cognalys run outputs/rvsec_einkbro_20261022" >/dev/null; do sleep 30; done
echo "== $(date -Iseconds) trava liberada"
tr -d '\r' < /mnt/c/Users/Antonow/Documents/tcc_v3/outputs/rerun_correcoes_20261022/run.sh > /tmp/rerun_corr.sh
bash /tmp/rerun_corr.sh
