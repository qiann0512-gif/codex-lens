#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
arch=$(uname -m)
app="build/mac-$arch/Codex Lens.app"
bin="$app/Contents/MacOS"
mkdir -p "$bin" "$app/Contents/Resources"
cp LICENSE "$app/Contents/Resources/"
cp dist/CodexLens "$bin/"
swiftc -O -parse-as-library -target "$arch-apple-macos13.0" mac/Lens.swift -o "$bin/Lens"
cat > "$app/Contents/Info.plist" <<'PLIST'
<?xml version="1.0" encoding="UTF-8"?>
<plist version="1.0"><dict>
<key>CFBundleIdentifier</key><string>io.github.qiann0512-gif.codex-lens</string>
<key>CFBundleName</key><string>Codex Lens</string>
<key>CFBundleExecutable</key><string>Lens</string>
<key>CFBundlePackageType</key><string>APPL</string>
<key>CFBundleShortVersionString</key><string>1.3.1</string>
<key>CFBundleVersion</key><string>131</string>
<key>LSMinimumSystemVersion</key><string>13.0</string>
<key>NSHighResolutionCapable</key><true/>
</dict></plist>
PLIST
plutil -lint "$app/Contents/Info.plist"
codesign --force --sign - "$app"
codesign --verify --deep --strict "$app"
zip="CodexLens-macOS-$arch.zip"
ditto -c -k --keepParent "$app" "$zip"
testdir=$(mktemp -d)
trap 'rm -rf "$testdir"' EXIT
ditto -x -k "$zip" "$testdir"
unpacked="$testdir/Codex Lens.app"
codesign --verify --deep --strict "$unpacked"
test -x "$unpacked/Contents/MacOS/Lens"
HOME="$testdir" "$unpacked/Contents/MacOS/CodexLens" --root fixture --no-open --summary-json | python3 -c 'import json,sys; assert json.load(sys.stdin)["sessions"] == 1'
grep -q 'const local={' "$testdir/.codex-lens/report.html"
