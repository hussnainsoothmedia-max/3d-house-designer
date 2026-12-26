#!/bin/bash
# Fetches the furniture, materials and trees the scenes use into ./assets, and Blender's Python module into ./venv.
set -e
cd "$(dirname "$0")"
(cd tools && npm install --no-audit --no-fund)
node tools/decode.mjs tools/node_modules/fitout-assets/models assets/fit
node tools/trees.mjs assets/trees
cp -r tools/node_modules/@dgreenheck/ez-tree/src/lib/assets/{bark,leaves} assets/trees/
cp tools/node_modules/@dgreenheck/ez-tree/src/app/public/grass.jpg assets/trees/
python3.13 -m venv venv
venv/bin/pip install bpy==5.3.1 pillow numpy
