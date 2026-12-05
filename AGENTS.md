# Instrucciones para agentes (Antigravity, Claude, Gemini…)

Responde siempre en **español**. Proyecto del canal de YouTube «Alucínate con el mundo» de Luis. Totalmente separado de AlphaHub.

Reglas obligatorias (detalle en `REGLAS-DEL-CANAL.md`):

1. Enseña siempre los guiones a Luis antes de producir un vídeo.
2. **No subas nada a YouTube** hasta que Luis lo diga.
3. Clips de vídeo del tema antes que fotos (≥ 70 % de vídeo).
4. Animales siempre completos, de cabeza a cola; primeros planos solo si el guion habla de esa parte.
5. Voz: Qwen3-TTS «ryan», español de España, x1,25 real, revisada con Whisper.
6. Siempre subtítulos (quemados + `.srt`).
7. Largos: gancho 15–30 s → intro de la lupa → contenido. Shorts: sin intro, logo pequeño arriba a la izquierda.
8. Solo licencias con uso comercial; créditos en `creditos.md`.
9. Cada vídeo en su carpeta con fecha dentro de `videos/`.
10. Actualiza `ESTADO.md` en tareas largas y avisa a Luis al empezar, al terminar y si algo falla.
11. Nunca subas al repo `credenciales/`, `herramientas/claves-stock.txt`, tokens ni material pesado.
12. Planos con IA: Veo (Gemini) solo para escenas concretas; reglas, cuota y registro en `docs/veo.md`. Archivar cada clip con `herramientas/veo/archivar.py`.
13. Estilo visual según el tema (reglas 19-21 de `REGLAS-DEL-CANAL.md`, Luis 5-dic-2026): tecnología = isométrico 2,5D en fondo negro (formato D); animales = vídeo real entero + láminas `colored-pencil`/`telestrator` como complemento (máx. 20 %); geografía y Latinoamérica = `map-explainer`; historia = `archive-lighttable` + `vintage-collage` + `engraving`; Shorts con subtítulos karaoke. Catálogo en `estilos/`.
