#!/usr/bin/env bash
# Instalador de guion-viral para Claude Code (macOS / Linux).
#
# Instala TODO en un solo paso: skills, comandos /guion-* y herramientas del estudio de mercado.
#
# Uso desde internet:
#   curl -fsSL https://raw.githubusercontent.com/danitiu/guion-viral/main/instalar.sh | bash
# Opciones:
#   GUION_SIN_ANALISIS=1  -> solo skills y comandos
#   GUION_DESTINO=/ruta   -> otra carpeta .claude (para pruebas)
set -euo pipefail

claude="${GUION_DESTINO:-$HOME/.claude}"
paso() { printf '\n==> %s\n' "$1"; }

# 1. Archivos (copia local o descarga)
aqui="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" 2>/dev/null && pwd || true)"
if [ -n "$aqui" ] && [ -f "$aqui/skills/creador-guion/SKILL.md" ]; then
  origen="$aqui"
else
  paso "Descargando guion-viral desde GitHub"
  tmp="$(mktemp -d)"
  curl -fsSL https://github.com/danitiu/guion-viral/archive/refs/heads/main.tar.gz | tar -xz -C "$tmp"
  origen="$(find "$tmp" -maxdepth 1 -type d -name 'guion-viral*' | head -1)"
fi

# 2. Skills con respaldo
paso "Instalando skills en $claude/skills"
mkdir -p "$claude/skills"
sello="$(date +%Y%m%d-%H%M%S)"
for s in creador-guion verificador-datos; do
  if [ -d "$claude/skills/$s" ]; then
    mkdir -p "$claude/respaldos"
    mv "$claude/skills/$s" "$claude/respaldos/$s-$sello"
    echo "  Ya existia $s. Respaldo en: $claude/respaldos/$s-$sello"
  fi
  cp -R "$origen/skills/$s" "$claude/skills/"
  echo "  OK: $s"
done

# 3. Comandos
paso "Instalando comandos en $claude/commands"
mkdir -p "$claude/commands"
cp "$origen"/commands/*.md "$claude/commands/"
echo "  OK"

# 4. Herramientas de analisis
if [ -z "${GUION_SIN_ANALISIS:-}" ]; then
  paso "Instalando Python, ffmpeg y yt-dlp"
  if command -v brew >/dev/null 2>&1; then
    for p in python@3.12 ffmpeg yt-dlp; do brew list "$p" >/dev/null 2>&1 || brew install "$p"; done
  elif command -v apt-get >/dev/null 2>&1; then
    command -v ffmpeg >/dev/null 2>&1 || { sudo apt-get update && sudo apt-get install -y python3 python3-venv ffmpeg; }
    command -v yt-dlp >/dev/null 2>&1 || python3 -m pip install --user -U yt-dlp
  else
    echo "Instala a mano: Python 3.10+, ffmpeg y yt-dlp, y vuelve a ejecutar."; exit 1
  fi
  paso "Creando el entorno de analisis de video (puede tardar unos minutos)"
  venv="$claude/tools/video-analisis"
  [ -x "$venv/bin/python" ] || python3 -m venv "$venv"
  "$venv/bin/python" -m pip install --upgrade pip --quiet
  "$venv/bin/python" -m pip install -r "$origen/scripts/requirements.txt" --quiet
  "$venv/bin/python" -c "import faster_whisper, scenedetect, cv2, librosa, shazamio; print('  OK: librerias de analisis')"
fi

printf '\nListo. guion-viral quedo instalado.\nAbre una sesion NUEVA de Claude Code y escribe:  /guion-configurar\n'
