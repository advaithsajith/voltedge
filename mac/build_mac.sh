#!/bin/bash
# Builds dist/VOLTEDGE-mac.zip : a universal (Apple Silicon + Intel) VOLTEDGE.app
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT=$(pwd)
OUT="$ROOT/dist"; APP="$OUT/VOLTEDGE.app"; TMP="$ROOT/build/mac"
VERSION="${VERSION:-1.0.0}"
rm -rf "$APP" "$TMP"; mkdir -p "$APP/Contents/MacOS" "$APP/Contents/Resources" "$TMP"

for arch in arm64 x86_64; do
  swiftc -O -target "$arch-apple-macos13.0" -framework Cocoa -framework WebKit mac/main.swift -o "$TMP/voltedge-$arch"
done
lipo -create "$TMP/voltedge-arm64" "$TMP/voltedge-x86_64" -output "$APP/Contents/MacOS/VOLTEDGE"

[ -f build/VOLTEDGE.icns ] || { python3 tools/make_icons.py; iconutil -c icns build/VOLTEDGE.iconset -o build/VOLTEDGE.icns; }
cp build/VOLTEDGE.icns "$APP/Contents/Resources/VOLTEDGE.icns"
mkdir -p "$APP/Contents/Resources/web"
cp -R web/index.html web/manifest.webmanifest web/icons "$APP/Contents/Resources/web/"

cat > "$APP/Contents/Info.plist" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>CFBundleName</key><string>VOLTEDGE</string>
  <key>CFBundleDisplayName</key><string>VOLTEDGE</string>
  <key>CFBundleIdentifier</key><string>com.voltedge.game</string>
  <key>CFBundleVersion</key><string>$VERSION</string>
  <key>CFBundleShortVersionString</key><string>$VERSION</string>
  <key>CFBundleExecutable</key><string>VOLTEDGE</string>
  <key>CFBundleIconFile</key><string>VOLTEDGE</string>
  <key>CFBundlePackageType</key><string>APPL</string>
  <key>LSMinimumSystemVersion</key><string>13.0</string>
  <key>LSApplicationCategoryType</key><string>public.app-category.action-games</string>
  <key>NSHighResolutionCapable</key><true/>
  <key>NSSupportsAutomaticGraphicsSwitching</key><true/>
  <key>NSHumanReadableCopyright</key><string>© 2026 VOLTEDGE</string>
</dict></plist>
PLIST

codesign --force --deep --sign - "$APP"
rm -f "$OUT/VOLTEDGE-mac.zip"
ditto -c -k --keepParent "$APP" "$OUT/VOLTEDGE-mac.zip"
echo "built $OUT/VOLTEDGE-mac.zip"
