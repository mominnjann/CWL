#!/bin/bash

set -e

# Checking if a supported browser is already installed

if command -v google-chrome-stable >/dev/null 2>&1 || command -v google-chrome >/dev/null 2>&1; then
    echo "Google Chrome is already installed."
    exit 0
fi

ARCH="$(uname -m)"

# Installing a browser using the system package manager

if command -v apt >/dev/null 2>&1 && [ "$ARCH" = "x86_64" ]; then
    wget -O /tmp/google-chrome.deb https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
    sudo apt install -y /tmp/google-chrome.deb
elif command -v dnf >/dev/null 2>&1 && [ "$ARCH" = "x86_64" ]; then
    sudo dnf install -y https://dl.google.com/linux/direct/google-chrome-stable_current_x86_64.rpm
elif command -v zypper >/dev/null 2>&1 && [ "$ARCH" = "x86_64" ]; then
    sudo zypper install -y https://dl.google.com/linux/direct/google-chrome-stable_current_x86_64.rpm
elif command -v pacman >/dev/null 2>&1; then
    sudo pacman -S --noconfirm chromium
else
    echo "Could not install a browser automatically."
    echo "Please install Google Chrome or a non-snap Chromium manually."
    exit 1
fi

echo "Browser installed."