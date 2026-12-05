---
fecha: 2026-12-05
tags: [estilos, prompts, biblioteca]
---
# Prompts de vídeo: los que nos sirven

Los prompts son de sus autores. Aquí solo se enlazan y se resumen: no se copian al repo.
Copias locales (Mac, para leer): `estilos/externos/opus-video-prompts/`, `estilos/externos/awesome-opus5-5-videos/` y `estilos/externos/awesome-claude-5-5-videos/`.

## opus-video-prompts: 18 prompts y 54 casos

[joeseesun/opus-video-prompts](https://github.com/joeseesun/opus-video-prompts). En chino, con el prompt original. **Sin licencia**: sirve para leer y aprender a escribir prompts. No se copia ni se publica. Los que encajan con el canal:

| # | Qué es | Para nosotros |
|---|---|---|
| [03](https://github.com/joeseesun/opus-video-prompts/blob/main/prompts/03-china-5000-years-lineart.md) | 5.000 años de historia de China en una línea animada (prompt de una frase) | Historia exprés: «la historia de X en 60 s» |
| [05](https://github.com/joeseesun/opus-video-prompts/blob/main/prompts/05-transformer-explainer-js.md) | Cómo funciona un Transformer, en JS | Tecnología: cómo funciona la IA |
| [06](https://github.com/joeseesun/opus-video-prompts/blob/main/prompts/06-room-to-quarks-zoom.md) | Zoom de una habitación hasta los quarks | Shorts de escalas («lo más pequeño / lo más grande») |
| [07](https://github.com/joeseesun/opus-video-prompts/blob/main/prompts/07-business-explainer-30s.md) | Plantilla de explicador de 30 s para rellenar | Base para Shorts explicativos |
| [09](https://github.com/joeseesun/opus-video-prompts/blob/main/prompts/09-atmospheric-circulation-tts.md) | Circulación atmosférica con voz TTS y subtítulos | Geografía: clima, vientos, corrientes |
| [11](https://github.com/joeseesun/opus-video-prompts/blob/main/prompts/11-austerlitz-film.md) | Película de la batalla de Austerlitz (4-5 min) | Historia larga: batallas con mapas animados |
| [12](https://github.com/joeseesun/opus-video-prompts/blob/main/prompts/12-remotion-app-promo-1.md) y [13](https://github.com/joeseesun/opus-video-prompts/blob/main/prompts/13-remotion-app-promo-2.md) | Promos hechas con **Remotion** | Cómo pedirle escenas a Claude en nuestro propio montaje |
| [18](https://github.com/joeseesun/opus-video-prompts/blob/main/prompts/18-prehistoric-island-threejs.md) | Isla prehistórica en Three.js con dinosaurios animados | Animales extintos y prehistoria (donde no hay vídeo real) |

## awesome-opus5-5-videos: más de 700 prompts

[yihui-dev/awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos) (MIT la lista; cada prompt y vídeo es de su creador). 703 prompts en `data/videos.json`, clasificados en motion graphics (369), 3D (117), explicadores (116) e interactivos (101). Se ven al lado de una versión rehecha en [Skillry](https://skillry.dev/ai-videos/opus-5-5).
Algunos que encajan:
- [Punto Nemo, el lugar más aislado de la Tierra](https://x.com/hariBuilds_/status/2106440528435007643) (explicador con datos): geografía.
- [250 años de historia de EE. UU. en animación de arena](https://x.com/Michaelzsguo/status/2102592355165782312): historia exprés.
- [Historia de la IA en 1 minuto](https://x.com/jdverolme/status/2105013143596302685): tecnología.
- [Los próximos 30 años de la Tierra en un plano](https://x.com/theSethian/status/2106447666519384517): espacio y futuro.
- [Short vertical 1080×1920 en three.js](https://x.com/AGIOyaZ/status/2103167623303397647): referencia de formato vertical.
- [Receta del Negroni como explicador](https://x.com/Ror_Fly/status/2102853258582880547): «cómo se hace X» paso a paso.

Para buscar más: filtrar `data/videos.json` por `category` y por palabras del prompt (animal, map, history, chip…).

## awesome-claude-5-5-videos: la guía de campo

[athemeroy/awesome-claude-5-5-videos](https://github.com/athemeroy/awesome-claude-5-5-videos) (**CC BY 4.0** para sus textos y tablas; las publicaciones, vídeos y prompts enlazados son de sus autores). No es una lista de enlaces, es un método. Lo más útil:
- [Ficha de producción para copiar](https://github.com/athemeroy/awesome-claude-5-5-videos/blob/main/docs/production-brief.md): objetivo, derechos de cada material, plano a plano, controles y costes. Encaja con nuestra regla de créditos y licencias.
- [Qué efectos le van bien a Claude](https://github.com/athemeroy/awesome-claude-5-5-videos/blob/main/docs/visual-effects-fit.md): tres controles antes de renderizar todo:
  1. guion gráfico y fotogramas clave aprobados;
  2. renderizar primero los 2-4 s más difíciles y revisarlos;
  3. película entera, con duración, texto, sonido y sincronía revisados.
- Guía de modelos: Fable 5.2 para 3D complejo y piezas largas; Opus 5.5 para motion graphics; Sonnet 5.5 como ayudante barato para escenas sueltas.
