"""Analiza un video corto (TikTok / Reels / Shorts / archivo local) para el estudio de mercado.

Produce en la carpeta de salida:
  video.mp4, audio.wav, info.json (metadatos de la plataforma)
  frames/            fotogramas sueltos (inicio denso + un fotograma por escena)
  hojas/hoja_XX.jpg  hojas de contacto con marca de tiempo (para mirarlas de un vistazo)
  analisis.json      todos los datos
  resumen.md         resumen legible para Claude

Uso:
  python analizar_video.py <url-o-ruta> <carpeta_salida> [--modelo small] [--sin-shazam]
                           [--cookies-navegador chrome|edge|firefox|opera] [--max-frames 48]
"""
import argparse
import asyncio
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

WINGET_LINKS = Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "WinGet" / "Links"


def herramienta(nombre):
    ruta = shutil.which(nombre) or shutil.which(nombre + ".exe")
    if ruta:
        return ruta
    candidato = WINGET_LINKS / (nombre + ".exe")
    if candidato.exists():
        return str(candidato)
    sys.exit(f"No encuentro '{nombre}'. Instálalo (winget) o añádelo al PATH.")


FFMPEG = herramienta("ffmpeg")
FFPROBE = herramienta("ffprobe")


def correr(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError(f"Falló: {' '.join(map(str, cmd[:3]))}...\n{r.stderr[-1500:]}")
    return r.stdout


def mmss(t):
    return f"{int(t // 60):02d}:{t % 60:05.2f}"


# ---------------------------------------------------------------- descarga
def obtener_video(fuente, out, cookies):
    destino = out / "video.mp4"
    if Path(fuente).exists():
        shutil.copy(fuente, destino)
        return destino, {}
    ytdlp = herramienta("yt-dlp")
    cmd = [ytdlp, fuente, "-o", str(out / "video.%(ext)s"),
           "-f", "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[ext=mp4]/bv*+ba/b",
           "--merge-output-format", "mp4", "--write-info-json", "--no-playlist",
           "--ffmpeg-location", str(Path(FFMPEG).parent)]
    if cookies:
        cmd += ["--cookies-from-browser", cookies]
    correr(cmd)
    info = {}
    for f in out.glob("video*.info.json"):
        crudo = json.loads(f.read_text(encoding="utf-8"))
        claves = ["title", "description", "uploader", "uploader_id", "channel", "upload_date",
                  "timestamp", "duration", "view_count", "like_count", "comment_count",
                  "repost_count", "save_count", "webpage_url", "track", "artist", "tags"]
        info = {k: crudo.get(k) for k in claves if crudo.get(k) is not None}
        (out / "info.json").write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
        f.unlink()
    if not destino.exists():
        otros = [p for p in out.glob("video.*") if p.suffix != ".json"]
        if not otros:
            raise RuntimeError("yt-dlp no descargó ningún video.")
        otros[0].rename(destino)
    return destino, info


def duracion(video):
    return float(correr([FFPROBE, "-v", "error", "-show_entries", "format=duration",
                         "-of", "default=nw=1:nk=1", str(video)]).strip())


# ---------------------------------------------------------------- visual
def detectar_escenas(video):
    from scenedetect import ContentDetector, detect
    escenas = detect(str(video), ContentDetector(threshold=27.0))
    seg = lambda tc: tc.seconds if isinstance(getattr(type(tc), "seconds", None), property) else tc.get_seconds()
    return [(seg(s), seg(e)) for s, e in escenas]


def tiempos_de_frames(dur, escenas, maximo):
    ts = {round(t, 2) for t in [0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0] if t < dur}  # gancho denso
    for ini, fin in escenas:
        ts.add(round(min(ini + 0.15, dur - 0.05), 2))
    paso = 2.0
    t = 4.0
    while t < dur:
        ts.add(round(t, 2))
        t += paso
    ts = sorted(ts)
    if len(ts) > maximo:  # conserva el gancho y reparte el resto
        gancho = [x for x in ts if x <= 3.0]
        resto = [x for x in ts if x > 3.0]
        k = maximo - len(gancho)
        resto = [resto[int(i * len(resto) / k)] for i in range(k)] if k > 0 else []
        ts = gancho + resto
    return ts


def extraer_frames(video, ts, carpeta):
    import cv2
    carpeta.mkdir(exist_ok=True)
    cap = cv2.VideoCapture(str(video))
    rutas = []
    for t in ts:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
        ok, img = cap.read()
        if not ok:
            continue
        h, w = img.shape[:2]
        escala = 540 / max(h, w)
        img = cv2.resize(img, (int(w * escala), int(h * escala)))
        ruta = carpeta / f"f_{t:07.2f}.jpg"
        cv2.imwrite(str(ruta), img, [cv2.IMWRITE_JPEG_QUALITY, 85])
        rutas.append((t, ruta))
    cap.release()
    return rutas


def hojas_de_contacto(frames, carpeta, por_hoja=12, columnas=4):
    import cv2
    import numpy as np
    carpeta.mkdir(exist_ok=True)
    hojas = []
    for n in range(0, len(frames), por_hoja):
        grupo = frames[n:n + por_hoja]
        imgs = []
        for t, ruta in grupo:
            img = cv2.imread(str(ruta))
            img = cv2.resize(img, (300, int(300 * img.shape[0] / img.shape[1])))
            cv2.rectangle(img, (0, 0), (110, 30), (0, 0, 0), -1)
            cv2.putText(img, mmss(t), (5, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 255, 255), 2)
            imgs.append(img)
        alto = max(i.shape[0] for i in imgs)
        imgs = [cv2.copyMakeBorder(i, 0, alto - i.shape[0], 0, 0, cv2.BORDER_CONSTANT) for i in imgs]
        while len(imgs) % columnas:
            imgs.append(np.zeros_like(imgs[0]))
        filas = [np.hstack(imgs[i:i + columnas]) for i in range(0, len(imgs), columnas)]
        ruta = carpeta / f"hoja_{len(hojas) + 1:02d}.jpg"
        cv2.imwrite(str(ruta), np.vstack(filas), [cv2.IMWRITE_JPEG_QUALITY, 80])
        hojas.append(str(ruta))
    return hojas


# ---------------------------------------------------------------- audio
def extraer_audio(video, out):
    wav = out / "audio.wav"
    correr([FFMPEG, "-y", "-i", str(video), "-vn", "-ac", "1", "-ar", "16000", str(wav)])
    return wav


def transcribir(wav, modelo):
    from faster_whisper import WhisperModel
    import librosa
    m = WhisperModel(modelo, device="cpu", compute_type="int8")
    # se pasa el audio ya decodificado: evita depender de la versión de PyAV
    y, _ = librosa.load(str(wav), sr=16000, mono=True)
    segs, info = m.transcribe(y, vad_filter=True, word_timestamps=True)
    salida = []
    palabras = 0
    for s in segs:
        n = len(s.words or [])
        palabras += n
        salida.append({"inicio": round(s.start, 2), "fin": round(s.end, 2), "texto": s.text.strip()})
    return {"idioma": info.language, "segmentos": salida, "palabras": palabras}


def rasgos_audio(wav, dur):
    import librosa
    import numpy as np
    y, sr = librosa.load(str(wav), sr=16000)
    tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
    rms = librosa.feature.rms(y=y)[0]
    tiempos = librosa.times_like(rms, sr=sr)
    por_seg = []
    for s in range(int(np.ceil(dur))):
        mask = (tiempos >= s) & (tiempos < s + 1)
        v = float(rms[mask].mean()) if mask.any() else 0.0
        por_seg.append(round(20 * np.log10(v + 1e-6), 1))
    umbral = np.percentile(rms, 20) * 1.1
    silencio = float((rms < max(umbral, 1e-4)).mean())
    onset = librosa.onset.onset_strength(y=y, sr=sr)
    picos = librosa.onset.onset_detect(onset_envelope=onset, sr=sr, units="time")
    fuerza = onset[librosa.time_to_frames(picos, sr=sr)] if len(picos) else []
    corte = np.percentile(onset, 97) if len(onset) else 0
    golpes = [round(float(t), 2) for t, f in zip(picos, fuerza) if f >= corte]
    return {
        "tempo_bpm": round(float(np.atleast_1d(tempo)[0]), 1),
        "volumen_db_por_segundo": por_seg,
        "proporcion_silencio": round(silencio, 2),
        "golpes_sonoros_s": golpes[:40],
    }


def identificar_musica(wav):
    from shazamio import Shazam

    async def _r():
        return await Shazam().recognize(str(wav))
    try:
        r = asyncio.run(_r())
        t = r.get("track")
        if not t:
            return {"encontrada": False}
        return {"encontrada": True, "titulo": t.get("title"), "artista": t.get("subtitle"),
                "url": t.get("url")}
    except Exception as e:  # servicio externo: no debe tumbar el análisis
        return {"encontrada": False, "error": str(e)[:200]}


# ---------------------------------------------------------------- resumen
def escribir_resumen(out, d):
    i, v, a = d["info"], d["visual"], d["audio"]
    L = [f"# Análisis de video", ""]
    if i:
        L += [f"- **Cuenta:** {i.get('uploader') or i.get('channel', '?')}",
              f"- **URL:** {i.get('webpage_url', '?')}",
              f"- **Fecha:** {i.get('upload_date', '?')}  ·  **Vistas:** {i.get('view_count', '?')}  ·  "
              f"**Likes:** {i.get('like_count', '?')}  ·  **Comentarios:** {i.get('comment_count', '?')}  ·  "
              f"**Compartidos:** {i.get('repost_count', '?')}",
              f"- **Descripción:** {(i.get('description') or '')[:300]}"]
        if i.get("track"):
            L.append(f"- **Sonido (plataforma):** {i.get('track')} — {i.get('artist', '')}")
    L += [f"- **Duración:** {d['duracion_s']} s", "",
          "## Visual",
          f"- Escenas: {v['num_escenas']}  ·  plano medio: {v['plano_medio_s']} s  ·  cortes/seg: {v['cortes_por_segundo']}",
          f"- Cortes en los primeros 3 s: {v['cortes_primeros_3s']}",
          f"- Hojas de contacto (mirarlas): " + ", ".join(Path(h).name for h in v["hojas"]),
          "", "## Audio",
          f"- Tempo: {a['rasgos'].get('tempo_bpm')} BPM  ·  silencio: {int(a['rasgos'].get('proporcion_silencio', 0) * 100)} %",
          f"- Golpes sonoros fuertes (s): {a['rasgos'].get('golpes_sonoros_s')}",
          f"- Música: {a['musica']}",
          f"- Ritmo de habla: {a['palabras_por_segundo']} palabras/s  ·  idioma: {a['transcripcion'].get('idioma')}",
          "", "## Gancho (primeros 3 s)", a["gancho_texto"] or "(sin voz)",
          "", "## Transcripción con tiempos"]
    for s in a["transcripcion"].get("segmentos", []):
        L.append(f"- [{mmss(s['inicio'])}–{mmss(s['fin'])}] {s['texto']}")
    (out / "resumen.md").write_text("\n".join(L), encoding="utf-8")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("fuente")
    p.add_argument("salida")
    p.add_argument("--modelo", default="small", help="Whisper: tiny/base/small/medium")
    p.add_argument("--sin-shazam", action="store_true")
    p.add_argument("--cookies-navegador", default=None)
    p.add_argument("--max-frames", type=int, default=48)
    a = p.parse_args()

    out = Path(a.salida)
    out.mkdir(parents=True, exist_ok=True)
    print("1/5 Obteniendo video...")
    video, info = obtener_video(a.fuente, out, a.cookies_navegador)
    dur = round(duracion(video), 2)

    print("2/5 Detectando escenas y extrayendo fotogramas...")
    escenas = detectar_escenas(video) or [(0.0, dur)]
    cortes = [round(s, 2) for s, _ in escenas[1:]]
    frames = extraer_frames(video, tiempos_de_frames(dur, escenas, a.max_frames), out / "frames")
    hojas = hojas_de_contacto(frames, out / "hojas")

    print("3/5 Extrayendo y transcribiendo audio...")
    wav = extraer_audio(video, out)
    trans = transcribir(wav, a.modelo)

    print("4/5 Analizando sonido...")
    rasgos = rasgos_audio(wav, dur)
    musica = {"omitida": True} if a.sin_shazam else identificar_musica(wav)

    print("5/5 Escribiendo resumen...")
    gancho = " ".join(s["texto"] for s in trans["segmentos"] if s["inicio"] < 3.0)
    datos = {
        "fuente": a.fuente, "duracion_s": dur, "info": info,
        "visual": {
            "num_escenas": len(escenas), "cortes_s": cortes,
            "plano_medio_s": round(dur / max(len(escenas), 1), 2),
            "cortes_por_segundo": round(len(cortes) / dur, 2) if dur else 0,
            "cortes_primeros_3s": sum(1 for c in cortes if c <= 3.0),
            "frames": [str(r) for _, r in frames], "hojas": hojas,
        },
        "audio": {
            "transcripcion": trans, "rasgos": rasgos, "musica": musica, "gancho_texto": gancho,
            "palabras_por_segundo": round(trans["palabras"] / dur, 2) if dur else 0,
        },
    }
    (out / "analisis.json").write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
    escribir_resumen(out, datos)
    print(f"Listo: {out / 'resumen.md'}")


if __name__ == "__main__":
    main()
