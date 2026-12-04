# guion-viral: estudio de mercado y guiones virales para Claude Code

Este plugin hace dos cosas en [Claude Code](https://claude.com/claude-code):

1. **Estudio de mercado en redes.** Busca los videos que están funcionando en tu nicho y los analiza fotograma a fotograma, junto con su audio. De ahí saca los patrones que se repiten y las oportunidades de esta semana.
2. **Guiones de video corto que retienen y venden**, con método propio: gancho y remate, desarrollo con micro enganches, llamado a la acción, auditoría I.G.I.I.S, verificación de datos y copys para el post.

Se instala con dos comandos. Después de eso, Claude ya conoce el método y sabe qué herramienta usar en cada paso.

La explicación de cada skill, conector y comando está en **[docs/GUIA.md](docs/GUIA.md)**.

---

## Instalación

Dentro de Claude Code (terminal o app de escritorio):

```
/plugin marketplace add danitiu/guion-viral
/plugin install guion-viral@crecer-con-dani
```

Reinicia Claude Code y ejecuta:

```
/guion-viral:configurar
```

Ese comando hace tres cosas:
- Revisa e instala las herramientas del análisis de video (Python, ffmpeg, yt-dlp y librerías). Te pide permiso antes.
- Te dice qué conectores tienes activos y cuáles te faltan.
- Te hace unas preguntas y crea tu perfil de marca en `marca/perfil.md`.

## Uso rápido

```
/guion-viral:estudio-mercado nicho finanzas personales, palabra clave "salir de deudas"
/guion-viral:gancho 10 ganchos contraintuitivos sobre ahorrar con sueldo mínimo
/guion-viral:guion ranking de las 5 peores deudas que puedes tener
/guion-viral:verificar guiones/ranking-deudas.md
```

También puedes hablarle normal: «hazme un reel sobre X» o «qué digo en mi próximo TikTok». La skill se activa sola.

## Actualizaciones

```
/plugin marketplace update crecer-con-dani
```

Tu copia es tuya y puedes editarla. Ten en cuenta que al actualizar se reemplazan los archivos del plugin con la versión oficial, así que tus cambios se pierden. Lo que vive en tu proyecto (`marca/`, `estudios/`, `guiones/`) no se toca nunca.

La versión oficial de este repositorio solo la modifica su autor.

## Licencia

Todos los derechos reservados. Puedes instalarlo y modificarlo para tu uso personal. No puedes redistribuirlo ni venderlo; los detalles están en [LICENSE](LICENSE).
