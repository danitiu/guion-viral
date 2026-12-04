# Estudio de mercado en redes sociales

Sirve para aplicar el método de "ideas ganadoras" (`ideas-ganadoras.md`) con datos reales: encontrar los videos que funcionan en un nicho, analizarlos por dentro (lo visual y el audio) y sacar los **patrones ganadores** que se repiten, para usarlos en los guiones.

## Índice
1. Herramientas instaladas
2. Paso 1: encontrar los videos candidatos
3. Paso 2: analizar cada video (script)
4. Paso 3: mirar y escuchar (ficha por video)
5. Paso 4: patrones ganadores (informe)
6. Límites y buenas prácticas

---

## 1. Herramientas (las instala `/guion-viral:configurar`)
- Python del análisis: entorno aparte en `~/.claude/tools/video-analisis` (en Windows `Scripts\python.exe`; en macOS y Linux `bin/python`), con faster-whisper, scenedetect, opencv, librosa y shazamio.
- Script: `scripts/analizar_video.py`, dentro de la carpeta de esta skill (usa su ruta absoluta al ejecutarlo).
- yt-dlp, ffmpeg y ffprobe en el PATH (en Windows, winget los deja en `%LOCALAPPDATA%\Microsoft\WinGet\Links\`; el script los encuentra solo).

Si algo falta, no improvises: ejecuta `/guion-viral:configurar`.

## Leyes del estudio (no se negocian)
- **Mínimo 20 videos analizados por nicho, de al menos 4 creadores distintos.** Si no hay suficientes que cumplan el filtro, dilo y relaja primero el filtro de antigüedad, no el de cantidad.
- **Borra los videos, fotogramas y audios descargados** al terminar el análisis de cada video. Conserva solo `resumen.md`, `analisis.json` y `estudio.md`.
- **Oportunidad por temporalidad:** además de los patrones generales, saca los patrones comunes solo de los videos de los **últimos 3 días**, para detectar una polémica o tendencia de esta semana. Entrega: alerta (alta, media o baja), titular, patrones, polémicas y oportunidades (idea + gancho).
- Las métricas son las públicas de la plataforma. Si falta una, se dice; nunca se inventa.

## 2. Paso 1: encontrar los videos candidatos
Filtro del método: **más de 400 mil vistas y menos de 3 meses de antigüedad.** Busca por las palabras clave con más demanda del nicho.

Fuentes, de mejor a peor:
1. **Conector vidIQ** (si está conectado): tendencias, videos *outlier* (los que rinden muy por encima de lo normal en su canal) y estadísticas de canales en YouTube, Instagram y TikTok.
2. **Navegador con la sesión del usuario** (Claude in Chrome, o el navegador integrado después de que el usuario inicie sesión): busca la palabra clave en TikTok o Instagram y anota la URL, las vistas y la fecha de los resultados. Las contraseñas las escribe siempre el usuario, nunca Claude.
3. **yt-dlp sin navegador**:
   - YouTube Shorts: `yt-dlp "ytsearch30:<palabra clave> shorts" --flat-playlist --print "%(view_count)s|%(upload_date)s|%(url)s|%(title)s"`
   - Perfil de TikTok (para estudiar a un creador): `yt-dlp "https://www.tiktok.com/@cuenta" --flat-playlist -I 1:30 --print "%(view_count)s|%(upload_date)s|%(webpage_url)s"`
4. Las URLs que pegue el usuario.

Arma una lista con URL, vistas, fecha y cuenta, aplica el filtro y quédate con **al menos 20 videos de 4 creadores o más**. Si hay pocos que lo cumplan, dilo y ofrece relajar el filtro.

## 3. Paso 2: analizar cada video
```powershell
# Windows
& "$env:USERPROFILE\.claude\tools\video-analisis\Scripts\python.exe" -W ignore "<carpeta de la skill>\scripts\analizar_video.py" "<url o ruta>" "<carpeta>\<nn-cuenta>"
# macOS / Linux
~/.claude/tools/video-analisis/bin/python -W ignore "<carpeta de la skill>/scripts/analizar_video.py" "<url o ruta>" "<carpeta>/<nn-cuenta>"
```
Opciones:
- `--modelo base|small|medium`: calidad de la transcripción (por defecto `small`; `medium` es más lento).
- `--sin-shazam`: no identifica la canción.
- `--cookies-navegador chrome|edge|firefox|opera`: usa la sesión del navegador del usuario para videos que piden iniciar sesión (Instagram suele pedirlo). Pide permiso antes de usarla.
- `--max-frames 48`.

Guarda los estudios en una carpeta del proyecto del usuario, por ejemplo `estudios/<nicho>-<fecha>/`, no en temporales. Cada video tarda alrededor de un minuto en CPU; si son varios, ejecútalos en segundo plano. El mensaje "Unclosed client session" de aiohttp es inofensivo.

El script genera:
- `resumen.md`: metadatos (vistas, likes, comentarios, compartidos, fecha, sonido de la plataforma), ritmo de cortes, tempo, silencios, golpes sonoros, canción identificada, ritmo de habla, texto de los primeros 3 s y transcripción con tiempos.
- `hojas/hoja_XX.jpg`: fotogramas con marca de tiempo. Los primeros 3 s van cada 0,5 s (el gancho); después, uno por escena y uno cada 2 s.
- `frames/`: los fotogramas sueltos, para hacer zoom en uno concreto.
- `analisis.json`: todos los datos.

## 4. Paso 3: mirar y escuchar (ficha por video)
Lee `resumen.md` y **mira todas las hojas de contacto** (con la herramienta Read se ven como imágenes). Con eso llena la ficha:

```
## [cuenta] · [vistas] · [fecha] · [url]
Tipo de contenido: venta | educativo | inspiración | humor
Formato: ...            Desarrollo: ...          CTA: seguimiento | lead magnet | ninguno
Gancho (0–3 s): texto dicho + texto en pantalla + qué se ve + tipo de gancho
Remate: texto + tipo
Micro enganches: [tiempos y frases]
Visual: planos, encuadre, personas, lugar, texto en pantalla (estilo, posición), subtítulos, color, efectos, cortes/seg y si se aceleran
Auditivo: voz (ritmo en palabras/s, tono), música (canción o "sonido original"), tempo, efectos o golpes y dónde caen (¿coinciden con los cortes?), silencios usados como pausa dramática
Dolor/deseo/miedo/necesidad que toca:
Palabras clave del nicho:
I.G.I.I.S: I ✔/✘ · G ✔/✘ · I ✔/✘ · I ✔/✘ · S ✔/✘
Por qué crees que funcionó (1–2 líneas):
```

Para el audio: no puedes escuchar, así que interpreta los datos. Los golpes sonoros fuertes suelen ser efectos de sonido, whooshes o cambios de canción. Si coinciden con un corte de escena, la edición va "al golpe". Un volumen que sube por segundos indica tensión creciente. Mucho silencio con voz indica un formato hablado sin música.

## 5. Paso 4: patrones ganadores (informe)
Cuando tengas las fichas, entrega:
1. **Tabla comparativa** de todos los videos, con columnas para cada símbolo del método: formato de edición, tema, dolor o deseo, palabras clave, personas, lugar, tipo de gancho, música, cortes/seg y duración.
2. **Patrones ganadores**: los símbolos que se repiten en varios videos, indicando en cuántos de cuántos aparece cada uno. Un símbolo repetido en varios ganadores es un patrón que hay que usar.
3. **Huecos**: lo que nadie está haciendo y podría diferenciar al usuario.
4. **3 a 5 ideas de video** para la oferta del usuario que usen esos patrones, cada una con gancho propuesto, formato y tipo de contenido. Si el usuario quiere, conviértelas en guiones completos con el flujo de `SKILL.md`.

Guarda el informe como `estudio.md` en la carpeta del estudio, con la sección «Oportunidad por temporalidad» al final.

## 6. Límites y buenas prácticas
- Descarga solo para analizar. No vuelvas a publicar contenido ajeno.
- Los métricas vienen de la plataforma en el momento de la descarga. Si falta alguna (Instagram a veces no da vistas), dilo; no la inventes.
- La identificación de canciones usa el servicio de Shazam y puede fallar con sonidos originales o voces encima.
- Instagram y, a veces, TikTok bloquean la descarga sin sesión. Usa `--cookies-navegador` con el permiso del usuario, o pídele que descargue el video y te pase la ruta.
