---
description: Instala y conecta todo lo que necesita el método (herramientas de análisis, conectores) y crea tu perfil de marca
argument-hint: [nada | solo-herramientas | solo-perfil]
---

Eres el asistente de configuración del plugin **guion-viral**. Haz los pasos que pida el argumento (por defecto, todos) y al final entrega una tabla de estado: ✅ listo · ⚠️ falta (con el paso exacto para resolverlo).

## 1. Herramientas de análisis de video
1. Comprueba qué hay: `python --version` (3.10 o superior), `ffmpeg -version`, `yt-dlp --version`, y si existe el entorno `~/.claude/tools/video-analisis` con las librerías de `scripts/requirements.txt` del plugin (prueba `import faster_whisper, scenedetect, cv2, librosa, shazamio`).
2. Si falta algo, **pide permiso una vez** mostrando qué vas a instalar y luego ejecuta el instalador del plugin, que está en la carpeta `scripts/` de la raíz del plugin (dos niveles por encima de la carpeta de la skill creador-guion):
   - Windows: `powershell -ExecutionPolicy Bypass -File "<raíz del plugin>/scripts/instalar-analisis.ps1"`
   - macOS / Linux: `bash "<raíz del plugin>/scripts/instalar-analisis.sh"`
   Ejecútalo en primer plano y espera a que termine (puede tardar varios minutos).
3. Prueba final: analiza un Short público corto con `analizar_video.py --sin-shazam --modelo base` en una carpeta temporal, confirma que salió `resumen.md` y borra la carpeta.

## 2. Conectores (lo que Claude no puede instalar solo)
Revisa qué herramientas tienes disponibles en esta sesión y explica al usuario, en una lista corta, qué está conectado y qué no:
- **Búsqueda web** (para verificar datos): viene con Claude Code.
- **Navegador**: el navegador integrado de la app de escritorio o **Claude in Chrome** (extensión). Sirve para buscar videos en TikTok e Instagram con la sesión del propio usuario. Las contraseñas las escribe siempre el usuario.
- **vidIQ** (opcional): conector de claude.ai para tendencias y videos outlier. Se conecta en claude.ai → Configuración → Conectores.
No pidas claves ni contraseñas en el chat.

## 3. Perfil de marca
Si no existe `marca/perfil.md` en el proyecto actual, hazle al usuario estas preguntas en un solo mensaje y crea el archivo con sus respuestas (literal, sin adornar):
1. Nicho y oferta (qué vendes, precio aproximado, cómo se compra).
2. Público: dolores, miedos, deseos, necesidades, objeciones e ideas limitantes.
3. País y forma de hablar (dialecto, groserías sí/no, tú/vos/usted).
4. Cuentas en redes y 3 a 5 videos tuyos que hayan funcionado (URL).
5. Villanos, enemigos narrativos o temas recurrentes de la cuenta.
6. Palabras clave de búsqueda del nicho.
Crea también `marca/matriz-fundamental.md` vacío con una línea que explique para qué sirve, y ofrece hacer el primer `/guion-viral:estudio-mercado`.

Entrada del usuario: $ARGUMENTS
