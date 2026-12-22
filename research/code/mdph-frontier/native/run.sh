#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
source native/env.sh
(cd "$DEPS" && sha256sum -c "$OLDPWD/native/data.sha256")
python native/test_backend.py
cd native
python contact_host.py 7 > contacts.csv
python polish.py 5 > polish.csv
python cascade.py 7 > cascade.csv
python planar.py > planar.csv
python rotation.py 3 stereo sphere2500 smallnoise sphere2500_outlier > rotations.csv
python rotation.py 5 garage garage_outlier > garage.csv
python orbit_check.py > orbit.csv
python panel.py 3 > panel.csv
python fast.py 3 > fast.csv
python duel.py 3 > duel.csv
MAKS_LOOSE=1 python duel.py 3 > relaxed.csv
python anchors.py > anchors.csv
python race.py > race.csv
BACKEND_TRIAL=1 python race.py > backend.csv
python stress.py > stress.csv
python filtering.py > filtering.csv
python recover.py > recover.csv
cd ../gpu
python test.py > test.txt
python caps.py > caps.txt
cd ..
python native/summary.py
