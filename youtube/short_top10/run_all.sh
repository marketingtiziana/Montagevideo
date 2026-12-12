#!/bin/sh
# Rend tous les shorts (sauf ceux passés en argument à sauter) ; journal dans build/run_all.log
cd "$(dirname "$0")"
for id in sh02_montenegro sh03_panama sh04_maurice sh05_georgie sh06_bulgarie sh07_andorre sh08_thailande sh09_dubai sh10_chypre sh11_boite_aux_lettres; do
  echo "=== $id $(date +%H:%M)"
  python3 short.py $id || echo "ECHEC $id"
done
echo FIN
