---
fecha: 2026-12-05
tags: [métricas, competencia, tecnología, animales, planeta]
---
# Qué gusta en el canal y qué funciona en la competencia (5-dic-2026)

**Para qué sirve:** ver qué vídeos del canal gustan y por qué, comparar la semana de tecnología (23-29 nov) con animales y otros temas, ver qué funciona ahora en la competencia y elegir los guiones de la semana del 7 al 13 de diciembre.

**Fuentes:** YouTube Data API y YouTube Analytics API con el token del canal, a 5-dic (Analytics llega hasta el 4-dic). Competencia: 597 vídeos en español de los últimos 90 días (36 búsquedas de tecnología, animales, planeta e historia, más los últimos 50 vídeos de 12 canales de referencia). Scripts: `canal_completo.py` y `competencia.py` en esta carpeta. No se ha cambiado nada del canal. Actualiza y no repite el informe del 29-nov (`2026-11-29-metricas-del-canal.md`) ni el del nicho del 22-nov.

## En 7 líneas

1. **Desde el 29-nov no se ha publicado nada y el canal se ha parado:** de ~1.000 visualizaciones al día a 79 (30-nov), 20 (1-dic) y 3 (2-dic). Los Shorts viven 2-3 días en el feed; sin uno nuevo cada día, el canal desaparece. Lo primero es volver a publicar.
2. **Animales llega a más gente; tecnología engancha más.** Shorts de animales: 1.308 visualizaciones de media. De tecnología: 937. Pero tecnología tiene el doble de likes (2,3 % frente a 1,1 %), más gente que se queda viendo (54 % frente a 45 %) y más suscriptores por visualización (1,8 frente a 1,3 por cada 1.000).
3. **Lo que gusta: algo que tienes o haces + una sorpresa con cifra.** GPS-Einstein (41 likes, 5 suscriptores), pan a los patos, WhatsApp por un cable, la nube. Lo que no: temas abstractos o ya muy vistos (la IA se inventa cosas: 478; el primer bug: 288).
4. **Perdemos a la gente entre el segundo 5 y el 12.** En los Shorts de tecnología, el 40-45 % se va entre el 10 % y el 25 % del vídeo. El gancho funciona; lo que viene justo después, no.
5. **Los largos siguen muertos: 38 visualizaciones entre 5 largos.** No es la calidad: no les llega tráfico (el 96 % de las visualizaciones del canal viene del feed de Shorts).
6. **El 70 % del público es de Latinoamérica** (México 18 %, Argentina 8 %, Perú 6 %, Chile 6 %…) frente al 27 % de España, y el 59 % tiene entre 25 y 44 años. Argentina y Ecuador ven los Shorts casi enteros (74 % y 72 %).
7. **En la competencia, lo que más está creciendo en canales pequeños** son los Shorts de 60-120 s sobre **mitos del móvil**, **cuerpo de animales comunes** (gallinas, orcas, cangrejo herradura), **tops de 5 animales** y **geografía de Latinoamérica**. Los Shorts de 61-180 s enganchan el doble que los de menos de 60 s.

## 1. Nuestros vídeos

### Todos los Shorts publicados en esta etapa (orden de visualizaciones)

| Short | Tema | Dur. | Visualiz. | Likes | Se quedaron | % visto | Subs |
|---|---|---|---|---|---|---|---|
| ¡NO le des pan a los patos! | Animales | 0:28 | 1.642 | 27 (1,6 %) | 45 % | 70 % | 3 |
| 3 lugares donde los animales NO te tienen miedo | Animales/planeta | 0:34 | 1.607 | 18 | 51 % | 69 % | 3 |
| El ornitorrinco parece un peluche… y tiene VENENO | Animales | 0:29 | 1.335 | 16 | 45 % | 54 % | 1 |
| Este pez parece una piedra… | Animales | 0:31 | 1.301 | 4 | 38 % | **90 %** | 1 |
| Tu WhatsApp cruza el OCÉANO por un cable | Tecnología | 0:47 | 1.289 | 21 (5 coment.) | 52 % | 45 % | 3 |
| Sin EINSTEIN, tu GPS fallaría 10 km cada día | Tecnología | 0:49 | 1.269 | **41 (3,2 %)** | **62 %** | 48 % | **5** |
| «La nube» NO está en el cielo | Tecnología | 0:49 | 1.248 | 30 (2,4 %) | 57 % | 50 % | 2 |
| Por qué el WiFi va FATAL con el microondas | Tecnología | 0:44 | 1.244 | 22 | 56 % | 52 % | 0 |
| ¿Qué pasa si te pica un PEZ ARAÑA en la playa? | Animales | 0:28 | 1.231 | 11 | 42 % | 68 % | 2 |
| Cuando BORRAS una foto… no se borra | Tecnología | 0:48 | 741 | 17 | 52 % | 52 % | 0 |
| ¿Qué pasaría si DESAPARECIERAN los mosquitos? | Animales | 0:41 | 735 | 9 | 50 % | 61 % | 0 |
| Por qué la IA se INVENTA cosas | Tecnología | 0:53 | 478 | 9 | 49 % | 54 % | 2 |
| El primer BUG fue un insecto de verdad | Tecnología/historia | 0:50 | 288 | 12 | 49 % | 50 % | 0 |

«Se quedaron» = visualizaciones en las que la persona no pasó de largo (engaged views). Los Shorts del 29-nov y anteriores ya han tenido sus días de feed, así que la comparación es justa.

### Tecnología frente a animales

| Bloque | Shorts | Visualiz. media | Likes / visualiz. | Se quedaron | Seg. vistos | Subs / 1.000 |
|---|---|---|---|---|---|---|
| Animales (18-21 nov) | 6 | **1.308** | 1,1 % | 45 % | 21 s | 1,3 |
| Tecnología (23-29 nov) | 7 | 937 | **2,3 %** | **54 %** | **24 s** | **1,8** |

**Por qué gusta lo que gusta:**
- **Los 4 mejores de tecnología hablan de algo que el espectador tiene en la mano** (WhatsApp, GPS, WiFi, «la nube» de sus fotos) y dan **una cifra o imagen sorprendente** (10 km al día, un cable bajo el océano). Los 2 peores hablan de algo abstracto (la IA) o de historia sin conexión con el espectador (el primer bug).
- **En animales, lo que más se ve es lo que la gente hace o podría vivir** (dar pan a los patos, pisar un pez araña en la playa, ir a un lugar donde los animales no huyen). Los «qué pasaría si…» rinden la mitad.
- **Los Shorts cortos de animales (28-34 s) se ven casi enteros y se repiten** (la curva empieza por encima del 100 %: la gente los vuelve a ver), pero dan pocos likes. Los de tecnología, de 44-53 s, consiguen más likes y suscriptores, pero se pierde mucha gente al principio.

### Dónde se va la gente (curvas de retención)

| Short | Al 10 % | Al 25 % | Al 50 % | Al final |
|---|---|---|---|---|
| GPS-Einstein | 105 % | 59 % | 43 % | 10 % |
| WhatsApp-cable | 105 % | 63 % | 35 % | 8 % |
| La nube | 114 % | 60 % | 43 % | 21 % |
| Primer bug | 99 % | 55 % | 45 % | 8 % |
| Pez piedra | 150 % | 123 % | 79 % | 55 % |
| Pan a los patos | 116 % | 100 % | 61 % | 27 % |

(Más del 100 % = parte del público lo vuelve a ver.)

**Lectura:** en tecnología se va el 40-45 % del público **entre el segundo 5 y el 12**. Es el momento en el que el guion pasa del gancho a la explicación («para entenderlo, primero…»). En los de animales que funcionan, en ese tramo sigue saliendo el animal haciendo algo y no hay explicación. YouTube los compara con vídeos de duración parecida y los de tecnología quedan por debajo de la media (0,35-0,52 de 1).

### Largos

| Largo | Dur. | Visualiz. | % visto |
|---|---|---|---|
| Los 10 peces más VENENOSOS del océano | 8:23 | 12 | 30 % |
| Qué pasa en 1 SEGUNDO cuando envías un WhatsApp | 6:57 | 5 | 5 % |
| Qué pasa DENTRO de una IA cuando le preguntas algo | 6:39 | 3 | 3 % |
| Cómo sabe tu MÓVIL dónde estás | 6:25 | 13 | 31 % |
| Pesaba 27 TONELADAS y hoy cabe en tu bolsillo | 6:32 | 13 | 66 % |

De 14.451 visualizaciones en noviembre, 38 fueron de largos. Solo 28 llegaron desde «vídeo relacionado» y ninguna desde los Shorts (siguen sin enlazar).

### Público

- **Países:** España 27 %, México 18 %, Argentina 8 %, Perú 6 %, Chile 6 %, Colombia 5 %, Honduras 3 %, Venezuela, República Dominicana, Guatemala, EE. UU., Bolivia, El Salvador, Ecuador.
- **Edad:** 25-34 años 33 %, 35-44 años 26 %, 45-54 años 14 %; menores de 25, solo el 16 %. **Hombres 59 %, mujeres 41 %.**
- Es un público adulto y sobre todo latinoamericano: temas del día a día (el móvil, la casa, la comida, los animales comunes) y ejemplos de Latinoamérica le tocan más que los temas muy españoles o muy juveniles.

## 2. La competencia (últimos 90 días)

### Qué engancha según la duración del Short (597 vídeos)

| Duración | Engagement mediano | Comentarios / 1.000 |
|---|---|---|
| Menos de 30 s | 1,8 % | 0,13 |
| 31-60 s | 2,1 % | 0,22 |
| **61-90 s** | **4,3 %** | **0,65** |
| 91-180 s | 4,3 % | 0,75 |

Se confirma lo del 22-nov: **los Shorts de 61-90 s enganchan el doble**. Todos los nuestros han durado 28-53 s.

### Tecnología

**Canales pequeños que han explotado este trimestre (lo que podemos copiar en formato, no en contenido):**

| Short | Canal (subs) | Visualiz. | Qué tiene |
|---|---|---|---|
| [¿Por qué tu celular frena la carga al 80 %? No es un bug, es protección](https://youtu.be/N8D1-D-xnhI) | 2.850 | 871.000 (37× su media) | Algo que te pasa con tu móvil + explicación |
| [Cómo funcionan las redes 1G, 2G, 3G, 4G y 5G](https://youtu.be/W_zPXyJg7tw) | 3.050 | 468.000 (20×) · 4,1 % | «Cómo funciona» de algo que usas, 73 s |
| [Meter el celular mojado en arroz NO lo salva](https://youtu.be/iNXdTyzUibg) | 10.800 | 532.000 | Mito del móvil desmentido, 118 s |
| [Tu teléfono NO se quema por cargar de noche. Le pasa algo peor](https://youtu.be/eXHBcdS56X4) | 333 | 119.000 | Mito + giro «algo peor» |
| [¿Por qué la fórmula del WD-40 nunca fue patentada?](https://youtu.be/W274Bu9f6BQ) | 8.750 | 2,7 M (41×) | Objeto de casa + historia secreta |
| [¿Cómo evolucionaron los neumáticos?](https://youtu.be/-QA4KBy6Ajc) | 26.300 | 2,9 M | Evolución visual de un objeto |
| [El Éxito de Anthropic explicado como si tuvieras 5 años](https://youtu.be/ABpaKsPhFCE) (largo, 12 min) | 595 | 239.000 (15×) | IA explicada fácil, en largo |

**Los grandes (Nate Gentile, Date un Vlog, QuantumFracture)** viven de GTA VI, de la IA y de noticias del momento. Funcionan por su cara y su comunidad; no son un modelo para un canal de narración.

**Patrón de tecnología:** «**Tu móvil / tu WhatsApp / tu cargador** + mito o cosa que haces mal + explicación en 60-120 s». Palabra «celular» en el título para Latinoamérica (o «móvil» y «celular» en la descripción). Engagement mediano de los Shorts de tecnología: 4,3 % (el más alto de todos los temas) y 0,77 comentarios por cada 1.000.

### Animales

| Short | Canal (subs) | Visualiz. | Qué tiene |
|---|---|---|---|
| [Así se forma un huevo dentro de una gallina](https://youtu.be/9M4bjFRfrh8) | 47.900 | 8,4 M (36×) | Animal común + «por dentro» |
| [¿Por qué las gallinas se comen las piedras?](https://youtu.be/gQ6RqJs0NUo) | 47.900 | 6 M (26×) | Animal común + rareza que has visto |
| [¿Por qué las ORCAS NUNCA comen humanos?](https://youtu.be/1nlz3HGTt8I) | 23.900 | 7,8 M (47×) | Pregunta que todos se hacen + «nunca» |
| [¿Sabías que este animal tiene sangre azul y salva millones de vidas?](https://youtu.be/pQ_W5322MtM) | 34.900 | 849.000 · 7,3 % | Animal raro + te afecta a ti, 3 min |
| [5 serpientes más mortíferas que acechan cerca de tu casa](https://youtu.be/BGlzHWD4oQ8) | 12.700 | 1 M (41×) | Top 5 + peligro cerca de ti |
| Tigrazo: [Los cinco animales que ponen huevos de las formas más extrañas](https://youtu.be/GKVCk51hPeE), [Los 5 perros más grandes del planeta](https://youtu.be/V2Frp9eMKQk) | 1,17 M | 1-4 M cada uno · 5-16 % | Top 5, 60-85 s, cierre «Comenta…» |

**Patrón de animales:** dos que funcionan ahora mismo:
1. **«¿Por qué [animal común] hace [cosa rara]?»** o **«Así es [algo] por dentro»**, de 60 s. Animales que todos conocen (gallina, gato, perro, vaca, orca). Gran alcance, engagement medio.
2. **Top 5 de Tigrazo**, de 60-85 s: «Los 5 [animales] más [extraños / grandes / peligrosos] del mundo». Es el de más engagement de todo el estudio (5-16 % y de 3 a 9 comentarios por cada 1.000).

Los recopilatorios de clips ajenos («captados en cámara») siguen sumando visualizaciones, pero no se pueden monetizar con material de otros y tienen engagement bajo (1 %). No es nuestro camino.

### Planeta y geografía

| Short | Canal (subs) | Visualiz. | Qué tiene |
|---|---|---|---|
| [¿Qué país de Latinoamérica se hundiría último?](https://youtu.be/emPzs48vAN4) | 17.500 | 4 M (21×) | Latinoamérica + pregunta con ranking |
| [El origen inesperado del nombre Alemania](https://youtu.be/32vAWfSWus4) | 3.960 | 1 M (422×) | Origen de un nombre, 80 s |
| [Estos 7 países tienen un nombre que les puso España](https://youtu.be/Myg3g6Mi3_M) | 2.910 | 739.000 | España + Latinoamérica |
| [El país más pequeño de LATAM](https://youtu.be/lhSuJJAqAk8) | 519.000 | 1,2 M | Superlativo + Latinoamérica |
| [Encontramos otra Tierra… y hay un problema](https://youtu.be/0nwqols_3e8) | 1.010 | 174.000 (18×) | Espacio + giro |

**Patrón de planeta:** **Latinoamérica como protagonista** + superlativo o ranking («el más pequeño», «se hundiría último», «nombre que les puso España»). Engagement mediano de 2,7 % y los outliers más altos del estudio (mediana 2,7× su canal). Encaja con nuestro público (70 % latinoamericano) y con nuestra voz de España.

### Historia

Poca muestra este trimestre. Lo que funciona en canales pequeños es el **misterio concreto** en 80-120 s («Dentro de Chichén Itzá hay otra pirámide… y dentro, otra», 13× su canal), mejor si es de Latinoamérica.

### Largos en canales pequeños

Los únicos largos que rompen sin suscriptores son **listas de peligro con número** («[Los 10 PERROS GUARDIANES más PELIGROSOS del mundo](https://youtu.be/xF_XoqizDz8)», 361.000 visualizaciones en un canal de 806 suscriptores; «[Los 7 NIVELES de PRIMATES más PELIGROSOS](https://youtu.be/Fp7hdipZRNg)», 159.000 con 325) y la **IA explicada fácil** (Anthropic, 239.000 con 595). Duran 9-14 minutos.

## 3. Qué cambiar (por orden)

1. **Volver a publicar ya, 1 Short al día.** Es lo único que mantiene vivo el feed. Con el ritmo aprobado (Short diario a las 18:00), la semana del 7-dic debería tener 7 Shorts.
2. **Shorts de 60-90 s, con un segundo gancho entre el segundo 5 y el 8.** Nada de «para entenderlo, primero…» en ese tramo: un dato nuevo o una imagen fuerte («y lo peor no es eso…», el número 5 del top que ya asoma). La explicación, después del segundo 12.
3. **Mezclar los temas en la misma semana:** 3 de animales (alcance), 2 de tecnología (likes y suscriptores), 2 de planeta o historia de Latinoamérica (público). Así se compara en la misma semana.
4. **Títulos con «tu» + cosa cotidiana + sorpresa o mito** («Tu móvil…», «¿Por qué las gallinas…?»). En tecnología escribir «celular» en el título o la descripción, además de «móvil».
5. **Un solo largo a la semana, en formato lista de peligro o mapa de Latinoamérica**, y enlazado con «Vídeo relacionado» desde 3 Shorts (eso lo tiene que hacer Luis en Studio, o Claude por el navegador si Luis lo pide).
6. **Mantener el cierre «Comenta "No puede ser" o "Ya lo sabía"»** y contestar los comentarios en la primera hora.

## 4. Propuesta para la semana del 7 al 13 de diciembre

Hay 9 guiones ya escritos que nunca se produjeron (carpeta `guiones/2026-11-22-semana-23-29/pasan-a-semana-30/`). Se pueden reutilizar 4, alargándolos a 60-90 s y metiendo el segundo gancho.

| Día | Tema | Short (60-90 s, 18:00) | Por qué | Base |
|---|---|---|---|---|
| Lun 7 | Animales | **Los 5 pájaros más peligrosos del mundo 🦅🌎** | Top 5 de Tigrazo + «peligroso» | Guion short-24 (ya escrito) |
| Mar 8 | Tecnología | **Cargar el celular por la noche NO lo estropea… pero esto sí 🔋** | Mito del móvil (formato que ha explotado en 3 canales pequeños) | Nuevo |
| Mié 9 | Planeta | **5 lugares de Latinoamérica que parecen de otro planeta 🌎** | Latinoamérica + lugar real (formato A) | Guion short-25 (adaptar a Latinoamérica) |
| Jue 10 | Animales | **¿Por qué el hipopótamo mata más gente que el tiburón? 🦛** | «¿Por qué…?» de animal conocido + cifra | Guion short-26 (ya escrito) |
| Vie 11 | Tecnología | **¿Qué pasa de verdad si no pones el modo avión en el avión? ✈️📱** | Algo que haces tú + mito | Nuevo |
| Sáb 12 | Animales | **Las 5 criaturas más extrañas de las profundidades 🐙🌊** | Top 5 + océano (lo que mejor funcionó en 2025) | Guion short-28 (ya escrito) |
| Dom 13 | Historia/planeta | **Estos 7 países de Latinoamérica tienen nombre… por un error 🗺️** (o «Por qué el teclado no está en orden alfabético ⌨️») | Origen de nombres (422× en un canal pequeño) / objeto cotidiano con historia | Nuevo |

**Largo de la semana (uno solo, 7-8 min):** **«El animal más peligroso de cada país de Latinoamérica»**, con mapa en la miniatura. Es el formato «de cada…» con más outliers del estudio del 22-nov y apunta al 70 % de nuestro público. Se puede rehacer a partir del guion del largo del continente (`largo-25-continente-cambios.md`). Publicarlo el miércoles 9 y enlazarlo desde los Shorts del lunes, jueves y sábado.

**Qué medir el 13-dic:** Shorts de 60-90 s frente a los anteriores (likes, «se quedaron», segundos vistos); retención en el segundo 5-12; visualizaciones del largo con Shorts enlazados (objetivo: más de 100); suscriptores (objetivo: 45).

## 5. Horarios (añadido el 5-dic por la noche)

**Nuestro público (Studio → Audiencia → Horas de actividad, últimos 28 días, hora de España):** el pico entre semana va de las 20:00 a las 23:00; el sábado empieza a las 18:00 y el domingo a las 17:00. De 5:00 a 13:00 casi no hay nadie conectado.

**Competencia:** hora de subida de los 80 Shorts con más visualizaciones diarias del estudio (máximo 4 por canal; fecha de subida pública de cada vídeo), en hora de España:

| Franja (España) | Shorts | Equivale en México |
|---|---|---|
| 18:00-21:59 | **30 (38 %)**, la hora más repetida es las 20:00 | 11:00-14:59 |
| 0:00-7:59 | 20 (25 %) | 17:00-00:59 del día anterior (canales centrados en Latinoamérica) |
| 14:00-17:59 | 15 (19 %) | 7:00-10:59 |
| 22:00-23:59 | 11 (14 %) | 15:00-16:59 |
| 8:00-13:59 | 4 (5 %) | 1:00-6:59 |

**Conclusión:** las dos fuentes coinciden: los Shorts que más funcionan salen entre las 18:00 y las 22:00 de España, sobre todo a las 20:00, justo cuando se conecta nuestro público. Por eso la propuesta es publicar de lunes a viernes a las 19:00, el sábado a las 17:00 y el domingo a las 16:00 (1 hora antes del pico), o justo en el pico (20:00 / 18:00 / 17:00).
