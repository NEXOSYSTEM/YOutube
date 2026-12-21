# Semana del 15 al 21 de diciembre de 2026 · guiones

*Escrito el 14/12/2026 a partir del [informe de la semana 7-13 dic](../../informes/2026-12-14-metricas-semana-07-13.md) y de la [competencia de los últimos 30 días](../../investigacion/2026-12-14-competencia/). Ritmo actual: **7 Shorts + 1 largo**. Horario: lunes a viernes 19:00, sábado 17:00, domingo 16:00 (hora de España). Voz ElevenLabs «Thimsen» x1,25 · subtítulos siempre · animación de suscribirse.*

**Estado: PENDIENTE DEL OK DE LUIS.** Con su sí, cada pieza se produce, pasa `comprobar.py` y se sube programada a su hora (regla 2), máximo 4 subidas al día.

## Qué cambia por las métricas

1. **El primer elemento de la lista o el primer giro, antes del segundo 4**, y un mini regancho en el 8-10. Es donde perdimos al 40-57 % en hipopótamo, cargar de noche y GTA. El top 5 de pájaros, que entra en la lista enseguida, retuvo al 73 %.
2. **Más tops y cuentas atrás:** 2 de 7 (playa, renos en 3 datos) y el largo, del 10 al 1.
3. **Final de 2 s como máximo:** la pregunta y el suscríbete van encima del último plano, y algunos Shorts terminan en bucle (perro). *Propuesta: cambia la regla 4d («versión de 2 s al final»).*
4. **Largo sin la intro de la lupa de 8 s** (logo de 3 s) y el primer suscríbete tras el n.º 8 (≈1:50). El 28 % se iba en los primeros 15 s. *Propuesta: cambia las reglas 10 y 4d.*
5. **Temporada de Navidad** en 2 piezas (renos, nochebuena) y **verano del hemisferio sur** en una (playa).
6. **Ni un día sin Short:** el miércoles 9, sin Short, hubo 126 visualizaciones; los demás días, 1.300-1.700.

## Calendario

| Día | Hora | Pieza | Pilar | Título | Lleva a | Archivo |
|---|---|---|---|---|---|---|
| Mar 15 | 19:00 | Short ≈60 s | Animales | Los renos de Papá Noel son… CHICAS 🦌🎄 | Largo animal peligroso Latam | [short-15-lun-renos-chicas.md](short-15-lun-renos-chicas.md) |
| Mié 16 | 19:00 | Short ≈55 s | Tecnología | NO metas el celular mojado en ARROZ (lo dice Apple) 🍚📱 | Largo GPS | [short-16-mar-celular-arroz.md](short-16-mar-celular-arroz.md) |
| Jue 17 | 19:00 | Short ≈60 s | Geografía | La cascada MÁS ALTA del mundo tiene nombre de piloto ✈️ | **Largo nuevo** | [short-17-mie-salto-angel.md](short-17-mie-salto-angel.md) |
| Jue 17 | 19:00 | **Largo** ≈6,5 min | Geografía | Lo más EXTREMO de cada país de Latinoamérica (el n.º 1 parece Marte) | — | [largo-17-mie-extremo-cada-pais-latam.md](largo-17-mie-extremo-cada-pais-latam.md) |
| Vie 18 | 19:00 | Short ≈62 s | Animales | 5 animales PELIGROSOS que puedes pisar en la playa 🏖️⚠️ | Largo animal peligroso Latam | [short-18-jue-playa-peligrosos.md](short-18-jue-playa-peligrosos.md) |
| Sáb 19 | 17:00 | Short ≈58 s | Tecnología | El modo incógnito NO te esconde (y Google tuvo que admitirlo) 🕵️ | Largo GPS | [short-19-vie-modo-incognito.md](short-19-vie-modo-incognito.md) |
| Dom 20 | 16:00 | Short ≈60 s | Historia | La flor de NAVIDAD es mexicana… y se llama como un político 🌺 | **Largo nuevo** | [short-20-sab-flor-nochebuena.md](short-20-sab-flor-nochebuena.md) |
| Lun 21 | 19:00 | Short ≈55 s | Animales | Tu perro casi no ve esta pelota ROJA 🐶🔴 | Largo animal peligroso Latam | [short-21-dom-perro-pelota-roja.md](short-21-dom-perro-pelota-roja.md) |

*Corrección 14-dic, noche: la tabla tenía los días de la semana corridos uno (el 15 de diciembre de 2026 es martes). Las fechas no cambian; la hora sale del día real: sábado 19 a las 17:00, domingo 20 a las 16:00 y lunes 21 a las 19:00. El Short extra de los regalos es el martes 22 a las 19:00.*

**Rotación:** animales, tecnología, geografía, animales, tecnología, historia, animales. Nunca el mismo pilar dos días seguidos.
**Estilos (regla 19):** tecnología en formato D (isométrico en negro); animales en vídeo real con el animal entero y complementos ≤20 %; geografía con `GloboLatam`; historia con mesa de luz, collage y grabado. Plantillas ya hechas en `montaje/src/s07.jsx` (globo, isométrico, lámina a lápiz, karaoke). Nuevas: filtro «vista UV» (renos) y filtro «visión de perro» (dicromático), las dos con código.
**Veo e IA:** no se usan. Ninguna pieza lleva la marca de contenido sintético.
**Voz:** ≈9.000 caracteres (largo ≈7.800 + 7 Shorts ≈1.050 cada uno). La cuota de ElevenLabs se renueva el 18-dic.
**Pendiente de la semana pasada:** el Short «5 lugares de Latinoamérica que parecen de otro planeta» sigue sin subir (no llega al 70 % de vídeo; esperaba tu A/B). Propuesta: descartarlo, porque el largo nuevo cubre Uyuni, Lençóis y Atacama.

**Qué se mide el 21-dic:** % visto de los Shorts (objetivo ≥ 60 %) y retención entre los segundos 5 y 10; finales (que no caigan más de 10 puntos en los últimos 3 s); largo: pérdida en los primeros 15 s (objetivo < 20 %) y visualizaciones (objetivo ≥ 200); suscriptores (objetivo: 50).
