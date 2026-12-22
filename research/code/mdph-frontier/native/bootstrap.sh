#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
export DEPS=${DEPS:-$PWD/.deps}
mkdir -p "$DEPS"
cd "$DEPS"
python -m pip install --target runtime numpy==2.5.5 scipy==1.18.1 gtsam==4.3.0 mujoco==4.2.0 pin==4.1.0
python -m pip install --target mathlib --no-deps cmeel-eigen==3.4.1
python -m pip install --target extras --no-deps gymnasium-robotics==1.4.3
python -m pip download --no-deps -d mkllib mkl==2025.3.0 mkl-include==2025.3.0
python - <<'EOF'
from pathlib import Path
import zipfile
for p in Path('mkllib').glob('*.whl'):
    with zipfile.ZipFile(p) as f:f.extractall('mkllib')
EOF
fetch_data(){
    local dest="ext/$1" remote=$2 sha=$3
    shift 3
    if [ ! -d "$dest/.git" ]; then
        git init -q "$dest"
        git -C "$dest" remote add origin "https://github.com/$remote.git"
    fi
    git -C "$dest" -c remote.origin.promisor=true fetch --depth=1 --filter=blob:none origin "$sha"
    git -C "$dest" -c remote.origin.promisor=true checkout "$sha" -- "$@"
}
fetch_data pg DhyeyR-007/Pose-Graph-SLAM d4488383a904cf7a53e44d5c3908bb8e4304d6c2 data/input_{INTEL,MITb}_g2o.g2o
fetch_data mola MOLAorg/mola_test_datasets 514c3cc59944225b24ebf883e29851a7a752eb58 datasets/g2o/parking-garage.g2o
fetch_data bench Simple-Robotics/ContactBench 76fd04b8149fbc9360ff3a4fd2454c0fc7011c02 tests/python/data/{2cubes_t0,sliding_cube}.npz
fetch_data maks gabmoreira/maks bb4b9f345d87695e0821d6b6df80fb325eeb6395 src include LICENSE data/{cubicle,grid3D,rim,smallGrid3D,torus3D}_SO3.g2o data/{drone,burghers,car,lounge,stonewall}.g2o
sha256sum -c "$root/native/data.sha256"
cd "$root"
bash native/build_maks.sh
g++ -std=c++17 -O3 -march=native -DNDEBUG -fPIC -shared -I"$DEPS/mathlib/cmeel.prefix/include/eigen3" native/polish.cpp -o native/libpolish.so
g++ -std=c++17 -O3 -march=native -fopenmp contact/contact.cpp -o contact/contact
g++ -std=c++17 -O3 -march=native sync/sync.cpp -o sync/sync
