#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python -c 'import torch, numpy, scipy, PIL, torchvision, einops, diffusers' || {
  python -m pip install torch==2.9.1 torchvision==0.24.1 --index-url https://download.pytorch.org/whl/cpu
  python -m pip install numpy==2.5.5 scipy==1.18.1 pillow==13.0.0 einops==0.8.1 diffusers==0.36.0
}
mkdir -p weights upstream
fetch_repo() {
  local path=$1 url=$2 rev=$3
  shift 3
  if [ ! -d "$path/.git" ]; then
    git init -q "$path"
    git -C "$path" remote add origin "$url"
  fi
  git -C "$path" -c remote.origin.promisor=true fetch --depth=1 --filter=blob:none origin "$rev"
  git -C "$path" -c remote.origin.promisor=true checkout "$rev" -- "$@"
}
fetch_repo levin https://github.com/FWen/deblur-pmp.git 6f379dff68fbfebffba83d633f3391409ee016ba Levin_data
sha256sum -c levin.sha256
fetch_repo upstream/restormer https://github.com/swz30/Restormer.git 68dc6ac472db26f16361150cb7a96a1bc87da93f basicsr/models/archs/restormer_arch.py LICENSE.md
get() {
  local url=$1 dest=$2
  mkdir -p "$(dirname "$dest")"
  if [ ! -s "$dest" ]; then
    curl -fLsS --retry 2 --max-time 220 "$url" -o "$dest.part"
    mv "$dest.part" "$dest"
  fi
}
get https://huggingface.co/deepinv/drunet/resolve/1a39f2fefdc7d10e5d1dce6d75b01af640149471/drunet_gray.pth weights/drunet_gray.pth
get https://github.com/swz30/Restormer/releases/download/v1.0/motion_deblurring.pth weights/restormer_motion.pth
if [ "${SKIP_DIFFUSION:-0}" != 1 ]; then
  tag=ddpm-ema-celebahq-256
  for f in config.json scheduler_config.json diffusion_pytorch_model.bin; do
    get "https://huggingface.co/google/$tag/resolve/4cb6117472e6e4f45c5afe606b101858c27c3802/$f" "weights/$tag/$f"
  done
  sha256sum -c checkpoints.sha256
else
  sed '/ddpm-ema-celebahq/d' checkpoints.sha256 | sha256sum -c -
fi
