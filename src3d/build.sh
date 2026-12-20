#!/bin/sh
# Rebuilds /assets/3d/app.js from src3d/main.js (three.js is bundled and minified).
# Run from the repository root: sh src3d/build.sh
set -e
cd "$(dirname "$0")"
[ -d node_modules/three ] || npm install --no-audit --no-fund
npx esbuild main.js --bundle --minify --format=esm --target=es2020 --outfile=../assets/3d/app.js
