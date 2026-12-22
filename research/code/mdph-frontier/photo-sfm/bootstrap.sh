#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python -m pip install --target deps -r requirements.txt
mkdir -p data
base=https://documents.epfl.ch/groups/c/cv/cvlab-unit/www/data/multiview/data
for dataset in fountain herzjesu; do
  for kind in images cameras; do
    file="data/${dataset}_${kind}.tar.gz"
    if [ ! -s "$file" ]; then
      curl --fail --location --retry 2 --max-time 240 \
        "$base/${dataset}_dense/urd/${dataset}_dense_${kind}.tar.gz" \
        --output "$file.part"
      mv "$file.part" "$file"
    fi
  done
done
sha256sum -c data.sha256
for dataset in fountain herzjesu; do
  for kind in images cameras; do
    tar --extract --gzip --file="data/${dataset}_${kind}.tar.gz" --directory=data
  done
done
