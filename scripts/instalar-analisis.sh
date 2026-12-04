#!/usr/bin/env bash
# Instala las herramientas de analisis de video del plugin guion-viral (macOS / Linux).
set -euo pipefail
aqui="$(cd "$(dirname "$0")" && pwd)"
if command -v brew >/dev/null 2>&1; then
  brew install python@3.12 ffmpeg yt-dlp
elif command -v apt-get >/dev/null 2>&1; then
  sudo apt-get update && sudo apt-get install -y python3 python3-venv ffmpeg
  python3 -m pip install --user -U yt-dlp
else
  echo "Instala a mano: Python 3.10+, ffmpeg y yt-dlp"; exit 1
fi
venv="$HOME/.claude/tools/video-analisis"
python3 -m venv "$venv"
"$venv/bin/python" -m pip install --upgrade pip
"$venv/bin/python" -m pip install -r "$aqui/requirements.txt"
echo "Listo: herramientas de analisis instaladas en $venv"
