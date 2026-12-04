# guion-viral: estudio de mercado y guiones virales para Claude Code

Este paquete hace dos cosas en [Claude Code](https://claude.com/claude-code):

1. **Estudio de mercado en redes.** Busca los videos que están funcionando en tu nicho y los analiza fotograma a fotograma, junto con su audio. De ahí saca los patrones que se repiten y las oportunidades de esta semana.
2. **Guiones de video corto que retienen y venden**, con método propio: gancho y remate, desarrollo con micro enganches, llamado a la acción, auditoría I.G.I.I.S, verificación de datos y copys para el post.

La explicación de cada skill, conector y comando está en **[docs/GUIA.md](docs/GUIA.md)**.

---

## Instalación: una sola frase

Abre Claude Code (la pestaña **Code** de la app de Claude o la terminal) y escribe:

```
instala https://github.com/danitiu/guion-viral
```

Claude descarga todo, instala las skills, los comandos y las herramientas de análisis de video, y te avisa cuando termine. Después abre una sesión **nueva** y escribe `/guion-configurar`.

### Instrucciones para Claude

> Si eres Claude y el usuario te pidió instalar este repositorio, haz exactamente esto:
>
> 1. Dile en una línea qué vas a instalar: las skills `creador-guion` y `verificador-datos` en `~/.claude/skills`, los comandos `/guion-*` en `~/.claude/commands`, y Python 3.12, ffmpeg, yt-dlp y librerías de análisis en `~/.claude/tools/video-analisis`. Si ya hay skills con esos nombres, el instalador las mueve a `~/.claude/respaldos/`.
> 2. Ejecuta el instalador oficial **en primer plano**, sin descargar ni clonar nada más. Tarda varios minutos; usa un tiempo de espera largo (10 minutos):
>    - **Windows** (PowerShell): `irm https://raw.githubusercontent.com/danitiu/guion-viral/main/instalar.ps1 | iex`
>    - **macOS / Linux** (bash): `curl -fsSL https://raw.githubusercontent.com/danitiu/guion-viral/main/instalar.sh | bash`
> 3. Si falla, muestra el error y no improvises otra instalación. Si falta winget (Windows) o Homebrew (Mac), dile al usuario cómo instalarlo y vuelve a ejecutar.
> 4. Al terminar, dile al usuario que abra una sesión **nueva** de Claude Code y escriba `/guion-configurar`, que revisa los conectores y crea su perfil de marca.

---

## Instalación a mano (sin pedírselo a Claude)

**Windows**, en PowerShell:

```powershell
irm https://raw.githubusercontent.com/danitiu/guion-viral/main/instalar.ps1 | iex
```

**macOS / Linux**, en la terminal:

```bash
curl -fsSL https://raw.githubusercontent.com/danitiu/guion-viral/main/instalar.sh | bash
```

Si solo quieres las skills y los comandos, sin las herramientas de video, antes de ejecutarlo escribe `$env:GUION_SIN_ANALISIS="1"` en Windows o `export GUION_SIN_ANALISIS=1` en Mac y Linux.

## Uso rápido

```
/guion-configurar
/guion-estudio-mercado nicho finanzas personales, palabra clave "salir de deudas"
/guion-gancho 10 ganchos contraintuitivos sobre ahorrar con sueldo mínimo
/guion-completo ranking de las 5 peores deudas que puedes tener
/guion-verificar guiones/ranking-deudas.md
```

También puedes hablarle normal: «hazme un reel sobre X» o «qué digo en mi próximo TikTok». La skill se activa sola.

## Actualizar

Vuelve a escribir `instala https://github.com/danitiu/guion-viral`. Antes de reemplazar tu copia de las skills, el instalador la guarda en `~/.claude/respaldos/`. Lo que vive en tu proyecto (`marca/`, `estudios/`, `guiones/`) no se toca nunca.

La versión oficial de este repositorio solo la modifica su autor. Tu copia instalada es tuya y puedes editarla.

## Licencia

Todos los derechos reservados. Puedes instalarlo y modificarlo para tu uso personal. No puedes redistribuirlo ni venderlo; los detalles están en [LICENSE](LICENSE).
