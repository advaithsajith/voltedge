#!/bin/bash
# Builds everything that can be built on this Mac:
#   dist/VOLTEDGE-web.zip   -> upload to itch.io as the HTML5 (playable in browser) build
#   dist/VOLTEDGE-mac.zip   -> universal macOS app
# Windows (.exe) and Android (.apk) are built by .github/workflows/release.yml
# (or locally with Node / the Android SDK, see README).
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
VERSION="${VERSION:-$(sed -n 's/.*"version": "\(.*\)".*/\1/p' desktop/package.json)}"
echo "VOLTEDGE $VERSION"

# web / itch.io bundle (index.html must sit at the zip root for itch)
rm -f dist/VOLTEDGE-web.zip
(cd web && zip -qr -X ../dist/VOLTEDGE-web.zip index.html manifest.webmanifest sw.js icons)
echo "built dist/VOLTEDGE-web.zip"

VERSION="$VERSION" ./mac/build_mac.sh
ls -lh dist/*.zip
