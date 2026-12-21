#!/bin/bash

set -e

PACKAGE="cwl"
VERSION="1.0.0"
ARCH="all"

PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
BUILD_DIR="$PROJECT_DIR/build"
PKG_DIR="$BUILD_DIR/${PACKAGE}"

echo "Building CWL Debian Package..."

# Cleaning Previous Builds

rm -rf "$BUILD_DIR"

# Creating Package Directories

mkdir -p "$PKG_DIR/usr/lib/cwl"
mkdir -p "$PKG_DIR/usr/bin"
mkdir -p "$PKG_DIR/DEBIAN"

# Copy Python Files

cp "$PROJECT_DIR/main.py" "$PKG_DIR/usr/lib/cwl/"
cp "$PROJECT_DIR/arg.py" "$PKG_DIR/usr/lib/cwl/"

# Create Executable

cat > "$PKG_DIR/usr/bin/cwl" <<'EOF'
#!/bin/sh
exec /usr/bin/python3 /usr/lib/cwl/arg.py "$@"
EOF

chmod 755 "$PKG_DIR/usr/bin/cwl"

# Package Metadata

cat > "$PKG_DIR/DEBIAN/control" <<EOF
Package: ${PACKAGE}
Version: ${VERSION}
Section: net
Priority: optional
Architecture: ${ARCH}
Depends: python3
Maintainer: Momin Jan <mominjan2025@gmail.com>
Description: Command-Line Web Launcher
 CWL creates and manages standalone web applications
 using Chromium browser app mode.
 .
 Features include dedicated browser profiles,
 persistent login sessions and desktop integration.
EOF

# Building Package

OUTPUT="$PROJECT_DIR/${PACKAGE}_${VERSION}_${ARCH}.deb"

dpkg-deb --root-owner-group --build "$PKG_DIR" "$OUTPUT"

echo ""
echo "CWL Package successfully created!"

# Installing Package

echo "Installing CWL...."

sudo apt install -y "$OUTPUT"

echo ""
echo "CWL successfully installed!"
echo "Run 'cwl --help' to get started."