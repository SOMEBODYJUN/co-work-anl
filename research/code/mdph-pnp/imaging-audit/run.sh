#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [ -d ../mdph_pnp ]; then
  pnp_root="$(cd .. && pwd)"
elif [ -d pnp-source/mdph_pnp ]; then
  pnp_root="$PWD/pnp-source"
else
  pnp_root=${MDPH_PNP_ROOT:?Set MDPH_PNP_ROOT to the mdph-pnp repository directory}
fi
export PYTHONPATH="$PWD:$pnp_root${PYTHONPATH:+:$PYTHONPATH}"
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=2
export SAR_WEIGHTS="$PWD/weights"
python shared/verify_geometry.py
python motion.py pilot --size 96 --steps 8 --threads 2 --kernels 4 8
python motion.py heldout --size 96 --steps 12 --threads 2 --images 2 3 4 --kernels 4 8 --out holdout --restormer
python motion.py heldout --size 0 --steps 10 --threads 3 --images 4 --kernels 8 --arms adaptive,cap2,drs1.6,drs2.2,drs2.5,aa5-1.6,hqs --out full --restormer
python motion.py heldout --size 96 --steps 8 --threads 2 --images 2 3 4 --kernels 8 --arms adaptive,cap2,drs1.6,drs2.2,aa5-1.6,hqs --degree 0 --out matched
python low_grid.py
if [ "${SKIP_DIFFUSION:-0}" != 1 ]; then
  python motion.py heldout --size 128 --steps 8 --threads 2 --images 4 --kernels 8 --prior diffusion256 --arms adaptive,cap2,drs1.6,drs2.2,aa5-1.6,hqs --out diffusion
  python diffpir_ddpm.py
fi
(cd nonlinear && bash run.sh)
(cd ct && python run_ct.py && python run_ct.py --out supplement --methods hqs drs1.0 noguard && python run_ct.py --out extension16 --objects 01c --steps 16 --methods adaptive cap2 drs1.8 drs2.0 aa5-1.6 guard2.2)
python summarize.py
python report/build.py
