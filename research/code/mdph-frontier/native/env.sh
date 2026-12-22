# Source from the package root, with Python 3.12 on Linux x86-64.
export DEPS=${DEPS:-"$PWD/.deps"}
export GRAPH_DATA="$DEPS/ext"
export HAND_ASSETS="$DEPS/extras/gymnasium_robotics/envs/assets/hand"
export PYTHONPATH="$DEPS/runtime:$DEPS/runtime/cmeel.prefix/lib/python3.12/site-packages${PYTHONPATH:+:$PYTHONPATH}"
export LD_LIBRARY_PATH="$DEPS/runtime/cmeel.prefix/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
