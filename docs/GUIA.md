# Guía del plugin guion-viral

Esta guía explica qué hace cada pieza del plugin: las skills, los conectores (MCP) y los comandos. También explica cómo trabajan juntas.

---

## 1. Cómo funciona todo junto

```
 /configurar ──► herramientas instaladas + marca/perfil.md
      │
      ▼
 /estudio-mercado ──► estudios/<nicho>-<fecha>/estudio.md
      │                 (patrones, huecos, oportunidad de la semana, ideas)
      ▼
 /ideas · /estrategia ──► qué video toca y cuándo
      │
      ▼
 /guion  (o por partes: /formato → /gancho → /remate → /desarrollo → /cta)
      │
      ▼
 /igiis + /verificar ──► guion revisado, con datos comprobados
      │
      ▼
 aprobado ──► /copys ──► 3 descripciones para el post
```

**La idea clave.** El plugin trae el **método**, que es igual para todos. Lo de **cada creador** vive en su propio proyecto, en la carpeta `marca/`. Así el plugin se actualiza sin borrar nada tuyo, y el mismo plugin sirve para cualquier nicho.

| Carpeta en tu proyecto | Qué guarda | Quién la crea |
|---|---|---|
| `marca/perfil.md` | Nicho, oferta, público (dolores, miedos, deseos, objeciones), país, forma de hablar, cuentas y videos propios | `/configurar` |
| `marca/matriz-fundamental.md` | Las ideas clave de tu marca, que guían el ángulo de los guiones sin repetirse como eslogan | Tú |
| `marca/guiones-propios.md` | Tus guiones. Si existe, Claude imita tu voz en vez de la de los ejemplos | Tú |
| `marca/copys.md` | Tus mejores descripciones de posts, para imitar su estructura | Tú |
| `estudios/` | Un informe por estudio de mercado | `/estudio-mercado` |
| `guiones/` | Un archivo por guion, con sus copys al final | `/guion` |

---

## 2. Skills

Una skill es un manual de instrucciones que Claude lee cuando la tarea lo pide. No tienes que llamarla por su nombre: se activa sola cuando le pides algo que encaja con ella.

### creador-guion (la principal)
**Qué hace:** convierte un tema, una oferta o una idea en un guion de video corto listo para grabar. También hace el estudio de mercado.

**Cuándo se activa:** cuando pides un guion, un gancho, una idea de video, un calendario de contenido o un análisis de videos virales. Por ejemplo: «hazme un reel sobre X» o «cómo empiezo este TikTok».

**Qué sabe:**
- **La premisa.** Todo gira en torno a los dolores, miedos, deseos, necesidades, objeciones e ideas limitantes del público frente a tu oferta. En promedio hacen falta 8 contactos antes de una compra.
- **La estructura.** Inicio (gancho y remate), mitad (contexto, puntos clave y micro enganches) y final (conclusión y CTA).
- **La voz.** Se escribe como se habla, con nombres propios y escenas concretas, sin tono de noticiero. Las dudas van fuera del texto hablado.
- **La veracidad.** No inventa cifras ni casos: lo que no puede confirmar lo marca como `[DATO: …]`.

**Sus archivos de referencia** (Claude lee solo el que necesita en cada paso):

| Archivo | Contenido |
|---|---|
| `estrategia.md` | Puntos de contacto, pilares de contenido, semana tipo (2 de venta, 3 educativos, 1 de inspiración, 1 de humor) |
| `principios-igiis.md` | La regla I.G.I.I.S: identificación, emoción, intriga, interés general, simplificación |
| `ideas-ganadoras.md` | Cómo detectar símbolos y patrones ganadores |
| `estudio-mercado.md` | Los 4 pasos del estudio y sus leyes |
| `formatos.md` | Opciones, mímica, antes y después, VS, frontal, pantalla dividida, ranking, paso a paso |
| `ganchos.md` | 7 tipos de gancho con ejemplos y la curva de retención |
| `remates.md` | Riesgo inverso, contraposición, autoridad, mayoría, predicción + promesa |
| `desarrollo.md` | Contexto, puntos clave, micro enganches y 7 tipos de desarrollo |
| `cta.md` | CTA de seguimiento y de lead magnet; buen CTA y mal CTA |
| `guiones-ejemplo.md` | Guiones completos y literales, uno por tipo de desarrollo: el modelo de voz |

**Su herramienta:** el script `scripts/analizar_video.py` recibe una URL de TikTok, Instagram o YouTube, o un archivo de video, y entrega:

| Parte | Qué saca |
|---|---|
| Visual | Hojas de fotogramas (cada 0,5 s en los 3 primeros segundos), número de escenas, cortes por segundo, duración de cada plano |
| Audio | Transcripción con tiempos, palabras por segundo, tempo (BPM), silencios, golpes sonoros, volumen y canción (Shazam) |
| Métricas | Vistas, likes, comentarios, compartidos, fecha y sonido |

### verificador-datos
**Qué hace:** revisa un guion, un post o cualquier texto antes de publicarlo. Saca cada afirmación que se puede comprobar, la busca en la web y la clasifica:

| Clasificación | Significado |
|---|---|
| ✅ Correcta | Las fuentes la respaldan |
| 🟡 Mayormente correcta | Cierta, pero necesita un matiz |
| ⚠️ Dudosa o no verificable | No hay fuente suficiente |
| 🔶 Exagerada | Tiene base, pero está dicha demasiado fuerte |
| ❌ Incorrecta | Contradice las fuentes |
| 💬 Opinión | No hace falta verificarla |

Al final propone correcciones y da un veredicto: publicar tal cual, con cambios menores, revisar antes o no publicar.

**Cuándo se activa:** cuando pides «verifica», «haz fact check» o «revisa este guion antes de publicarlo». La skill creador-guion también la usa sola antes de entregar un guion.

---

## 3. Conectores (MCP) y herramientas externas

Un MCP es un conector que le da a Claude acceso a un servicio externo. El plugin **no trae conectores con claves**, porque cada uno depende de la cuenta de cada usuario y nadie debería compartir las suyas. El plugin sabe usar los que tengas conectados y `/configurar` te dice cuáles te faltan.

| Conector o herramienta | Para qué lo usa el plugin | ¿Obligatorio? | Cómo se activa |
|---|---|---|---|
| **Búsqueda web** | Verificar datos y buscar noticias del nicho | Sí | Viene con Claude Code |
| **Navegador integrado** (app de escritorio) o **Claude in Chrome** (extensión) | Buscar videos en TikTok e Instagram con tu sesión y leer vistas y fechas | Recomendado | El integrado viene con la app de escritorio. Chrome se instala desde la Chrome Web Store. Tú inicias sesión, nunca Claude |
| **vidIQ** | Tendencias y videos *outlier* en YouTube, TikTok e Instagram | Opcional | claude.ai → Configuración → Conectores |
| **yt-dlp** | Descargar los videos que se van a analizar y listar Shorts por palabra clave | Sí, para el estudio | Lo instala `/configurar` |
| **ffmpeg** | Sacar fotogramas y audio | Sí, para el estudio | Lo instala `/configurar` |
| **Python + librerías** (faster-whisper, scenedetect, opencv, librosa, shazamio) | Transcribir, detectar escenas, medir ritmo y reconocer canciones | Sí, para el estudio | Lo instala `/configurar` en `~/.claude/tools/video-analisis` |

**No incluidos.** El sistema original también tiene un panel de control con base de datos, conexión a Instagram para los mensajes directos, Google Calendar y un setter de ventas. No vienen en el plugin porque son cuentas y datos privados de su dueño.

---

## 4. Comandos

Todos se escriben con el prefijo `/guion-viral:`. Lo que pongas después del comando es la entrada.

| Comando | Qué hace | Ejemplo |
|---|---|---|
| `configurar` | Instala las herramientas de análisis, revisa los conectores y crea tu perfil de marca. Se usa una vez, al empezar | `/guion-viral:configurar` |
| `estudio-mercado` | Busca al menos 20 videos ganadores de 4 creadores o más (más de 400 mil vistas y menos de 3 meses). Los analiza y entrega patrones, huecos, la oportunidad de los últimos 3 días y de 3 a 5 ideas. Borra los videos al terminar | `/guion-viral:estudio-mercado nicho fitness, "bajar barriga"` |
| `ideas` | De 5 a 10 ideas de video con su símbolo ganador, dolor y gancho tentativo, a partir de tus estudios | `/guion-viral:ideas para la semana` |
| `estrategia` | Pilares y calendario semanal con objetivo y gancho por día | `/guion-viral:estrategia semana del 8 de diciembre` |
| `guion` | Guion completo: formato, gancho, remate, desarrollo, conclusión, CTA, I.G.I.I.S y datos verificados. Lo guarda en `guiones/` | `/guion-viral:guion por qué tu nevera gasta más luz de lo que crees` |
| `formato` | Recomienda el formato o la combinación y cómo grabarlo | `/guion-viral:formato video de 3 errores al invertir` |
| `gancho` | Ganchos del tipo que pidas, o 3 de tipos distintos, con uno recomendado | `/guion-viral:gancho 10 contraintuitivos sobre dormir mejor` |
| `remate` | 3 remates para tu gancho, con uno recomendado | `/guion-viral:remate "Dejé de ir al gimnasio y bajé 8 kilos"` |
| `desarrollo` | La mitad del video: contexto, 2 o 3 puntos clave y micro enganches | `/guion-viral:desarrollo storytelling para este gancho: …` |
| `cta` | 2 llamados a la acción (seguimiento y lead magnet) con intriga y razón | `/guion-viral:cta lead magnet con la palabra GUIA` |
| `igiis` | Califica cada letra de I.G.I.I.S, señala lo que falla y entrega la versión corregida | `/guion-viral:igiis guiones/mi-guion.md` |
| `verificar` | Informe de verificación de datos con fuentes y veredicto | `/guion-viral:verificar guiones/mi-guion.md` |
| `copys` | 3 descripciones para el post (compartir, pregunta y conversión) y cuál usar | `/guion-viral:copys guiones/mi-guion.md` |

---

## 5. Preguntas frecuentes

**¿Puedo cambiar el método?**
Sí, en tu copia. Los archivos del plugin quedan en tu computador y puedes editarlos. Al actualizar el plugin se reemplazan con la versión oficial y pierdes esos cambios. Si quieres adaptar el método a tu nicho sin perder nada, hazlo en tu carpeta `marca/`. La versión oficial del repositorio solo la cambia su autor.

**¿Funciona en Mac y Linux?**
Sí. `/configurar` usa Homebrew en Mac y apt en Linux. En Windows usa winget.

**¿Descarga videos de otros?**
Solo para analizarlos, y los borra al terminar. Quedan solo los datos del análisis. No vuelvas a publicar contenido ajeno.

**¿Qué pasa si Instagram no deja descargar un video?**
Claude te pide permiso para usar la sesión de tu navegador. Si no se lo das, te pide que descargues el video y le pases la ruta.

**¿Inventa datos?**
No. Lo que no puede comprobar queda marcado y aparece en «Datos por verificar».
