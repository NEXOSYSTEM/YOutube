---
fecha: 2026-12-05
tags: [estilos, biblioteca, remotion]
---
# Biblioteca de estilos de vídeo del canal

Ocho recursos públicos para hacer vídeos **con código** (sin modelo de vídeo): Claude escribe la animación como página web o escena 3D, se renderiza fotograma a fotograma y se une con FFmpeg. Esto encaja con nuestro montaje (Remotion + FFmpeg en el Mac M4).
Revisado el 5-dic-2026. Los ocho existen en GitHub y están enlazados abajo.

Documentos de esta carpeta:
- [lemo-opuscar-99-estilos.md](lemo-opuscar-99-estilos.md): los 99 estilos en español, con para qué nos sirve cada uno.
- [mg-styles-15.md](mg-styles-15.md): los 15 estilos de motion graphics con su prompt.
- [prompts-destacados.md](prompts-destacados.md): prompts y casos que encajan con el nicho, y la guía de campo.

## 1. Los 8 recursos y si se pueden usar en un canal monetizado

| # | Recurso | Qué es | Licencia | ¿Uso comercial? | Qué guardamos |
|---|---|---|---|---|---|
| 1 | [lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) | 99 estilos de película en 15 categorías. Eliges uno, cuentas la historia y Claude hace la película en código | Código MIT · guías CC BY-NC 4.0 con permiso extra | **Sí.** Los vídeos que hagamos son nuestros, también comerciales, sin crédito obligatorio. Las guías se pueden seguir y adaptar para nuestros vídeos, pero no republicar | Catálogo en español (repo). Copia completa sin vídeos en el Mac |
| 2 | [mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) | 15 estilos de motion graphics, cada uno con película de 10 s, prompt y código | MIT | **Sí** | Catálogo (repo). Prompts, código, renderizador y muestras de música CC0 en el Mac |
| 3 | [ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase) | Kit para animar personajes pintados a mano (p5.js + p5.brush): 31 emociones y una guía para el modelo | MIT | **Sí, el código.** El personaje Clawd es de Anthropic: **no se usa**. Hay que hacer nuestro propio personaje | Copia en el Mac |
| 4 | [opus-video-prompts](https://github.com/joeseesun/opus-video-prompts) | 18 prompts completos y 54 casos públicos (en chino) | Sin licencia: cada prompt es de su autor | Solo para leer y aprender. No copiar tal cual | Enlaces y resumen (repo). Copia de lectura en el Mac |
| 5 | [awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos) | Vídeos virales hechos con Opus 5.5 y el prompt de cada creador (703 prompts) | MIT la lista; cada prompt es de su creador | Inspiración. Adaptar con nuestras palabras | Enlaces (repo). Copia de lectura en el Mac |
| 6 | [awesome-claude-5-5-videos](https://github.com/athemeroy/awesome-claude-5-5-videos) | Guía de campo: flujos, ficha de producción, controles, qué modelo para qué | CC BY 4.0 (sus textos) | **Sí**, citando la fuente | Resumen (repo). Copia en el Mac |
| 7 | [pdoom-video](https://github.com/mexicat/pdoom-video) | Videoclip hecho solo con código: letra sincronizada palabra a palabra tipo karaoke, render 4K | Código MIT. **La canción no es suya** | **Sí, el código** (motor, tipografía karaoke, alineado de letra). La canción **nunca** | Copia en el Mac **sin el audio** |
| 8 | [PDoomVideo](https://github.com/JohnHeibel/PDoomVideo) | Otro videoclip de la misma canción (p5.brush, con Clawd). Es el origen del kit nº 3 | Sin licencia | No: solo para mirar. Lo útil está en el nº 3, que sí es MIT | Solo enlace |

Reglas que salen de las licencias:
- **Nada de Clawd** (el personaje naranja de Anthropic), logos ni marcas de terceros en nuestros vídeos.
- **Nada de la canción de P(doom)** ni de música de las demos: la música se sintetiza (las muestras de mg-styles-15 son CC0) o sale de nuestras fuentes con licencia.
- Las guías de lemo-opuscar y los prompts ajenos **no se publican** en el repo (el repo es público): se enlazan.
- Fuentes tipográficas: solo libres (OFL). Material de terceros que entre en un vídeo: a `creditos.md`, como siempre.

## 2. Qué estilo usar en cada tipo de pieza

Las reglas del canal siguen igual. En **animales**, lo que se ve es sobre todo vídeo real del animal, y estos estilos solo entran como complemento (anatomía, mapas, escenas imposibles). En **tecnología e historia** pueden ser la base del vídeo.

| Pieza | Estilos recomendados | Cómo |
|---|---|---|
| **Short de tecnología (formato D, 3D isométrico, fondo negro)** | mg-styles-15 nº 02 *Isométrico 2,5D* y nº 05 *Render 3D*; lemo `iso-infographic`, `lowpoly-island`, `dark-keynote`, `teardown`, `hardcore-info`, `precise-mechanism`, `circuit-board`, `ascii-crt` | Base del vídeo. Fondo negro, cámara lenta continua, subtítulos en dos niveles (formato D) |
| **Animales** (complemento del vídeo real) | lemo `colored-pencil` (anatomía), `engraving` (lámina científica), `sketchnote`, `telestrator` (dibujar sobre el vídeo real), `thermal-camera`, `microscope`, `pip-simulation` (depredador y presa, evolución); prompt nº 18 (isla prehistórica) para animales extintos | 1-3 escenas por vídeo: «¿qué tiene por dentro?», «así caza», mapa de dónde vive |
| **Mapas y geografía, Latinoamérica** | lemo `map-explainer` (del globo al lugar), `satellite-briefing`, `flow-field` (vientos, corrientes, ríos), `lidar-survey` (ruinas bajo la selva), `silkscreen-poster`, `pen-plotter`; prompt nº 09 (circulación atmosférica) | Mapas animados del largo y Shorts de «lugares imposibles» |
| **Historia** | lemo `newsreel`, `visual-investigation`, `vintage-collage`, `archive-lighttable`, `kino-montage`, `comic-history` (pide generador de imágenes), `silent-film`; mg nº 09 *Collage*; prompts nº 03 y nº 11 | Base del vídeo con fotos de archivo de dominio público |
| **Subtítulos y rótulos de Shorts** | Tipografía karaoke de pdoom-video; mg nº 15 *Rótulos de variedades (9:16)* | Subtítulos palabra a palabra sincronizados con la voz |
| **Personaje propio del canal** | ClaudeAnimationBase (motor, 31 emociones, pincel de acuarela) con **nuestro** personaje: por ejemplo, la lupa del logo con ojos | Reacciones en gancho y cierre («¡No puede ser!») |

## 3. Cómo meterlo en nuestro flujo (Remotion)

Todos estos estilos funcionan igual: una página web que dibuja el fotograma de cualquier instante (`renderAt(t)` o similar), Chrome sin ventana la captura fotograma a fotograma y FFmpeg une imagen y sonido. Hay dos formas de usarlos:

**A. Escena suelta como clip (rápido, recomendado para probar)**
1. Elegir el estilo en el catálogo y pedirlo con la historia de la escena, por ejemplo: *«Lee `estilos/externos/lemo-opuscar/DIRECTOR.md`, `TECHNIQUE.md` y `styles/map-explainer/STYLE.md` y haz una escena vertical 1080×1920 de 12 s, sin voz ni música, sobre dónde vive el ajolote»*.
2. Se renderiza con su propio renderizador (`harness/render.mjs` en mg-styles-15, `render.mjs` en ClaudeAnimationBase) a MP4 **sin audio**.
3. El MP4 va a `material/<vídeo>/estilos/` y entra en Remotion como un clip más (`<OffthreadVideo>`). La voz de ElevenLabs (Thimsen), los subtítulos, el logo y la música se ponen en Remotion como siempre.

**B. Estilo fijo del canal (para formatos que se repiten)**
Pasar el estilo a un componente de Remotion: el `renderAt(t)` se convierte en `useCurrentFrame() / fps`. Las escenas Canvas/SVG van dentro de un componente React, y las de Three.js con `@remotion/three` (hay que instalarlo, ahora no está en `montaje/package.json`). Así lo haríamos con el formato D de tecnología y con los mapas.

Siempre:
- Voz: la nuestra (ElevenLabs Thimsen, x1,25, revisada con Whisper). Nunca las voces de las demos.
- Primero se aprueban el guion gráfico y 6-10 fotogramas clave; después se renderizan los 2-4 s más difíciles, y al final el vídeo entero (método de la guía nº 6).
- Render en el M4: Chrome con GPU (Metal). p5.brush con acuarela es lento (segundos por fotograma): para Shorts, pedir rellenos más ligeros.
- Animación hecha con código **no** es «contenido alterado o sintético» salvo que parezca real (p. ej. un 3D fotorrealista de un animal). En ese caso se marca.
- Tiempo: un estilo nuevo lleva 30-60 min de agente por película. Con nuestro objetivo de 15 min por largo, conviene usar los estilos para **escenas concretas** (vía A) y convertir en plantilla (vía B) solo los que se repitan.

## 4. Dónde está guardado

| Sitio | Qué hay |
|---|---|
| Repo `NEXOSYSTEM/YOutube`, carpeta `estilos/` | Este catálogo y los otros tres documentos (solo texto nuestro y enlaces) |
| Mac: `Alucinateconelmundo/estilos/` | El catálogo + `externos/` con las copias de los recursos 1-7 (sin vídeos de muestra ni el audio de P(doom); el nº 8 solo enlazado) |
| Cerebro: `Youtube/Investigación/2026-12-05 Biblioteca de estilos/` | El catálogo como notas de Obsidian |
| Archivos del proyecto: `youtube/estilos/` | Copia del catálogo |

Las copias de `externos/` son una foto del 5-dic-2026. Para actualizarlas, volver a descargar desde los enlaces de la tabla 1. `estilos/_paquetes/` (unos 120 MB) solo tiene los comprimidos con los que se pasaron al Mac y se puede borrar. Dentro de cada carpeta de `externos/` queda una carpeta `.git` vacía de un primer intento de descarga: no afecta a nada.
