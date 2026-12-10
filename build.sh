#!/usr/bin/env bash
# Rode no Linux ou no WSL2 (Windows). Primeira vez demora 20-40 min.
set -e
sudo apt-get update
sudo apt-get install -y git zip unzip openjdk-17-jdk python3-pip autoconf libtool pkg-config \
  zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev
pip install --user buildozer "cython<3"
export PATH="$HOME/.local/bin:$PATH"
buildozer android debug
echo "APK pronto em: $(ls bin/*.apk)"
