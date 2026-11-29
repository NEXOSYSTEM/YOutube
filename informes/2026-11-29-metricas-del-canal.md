# Métricas del canal y cómo subirlas (29-nov-2026)

**Para qué sirve:** ver cómo va el canal tras la semana de animales (18-22 nov) y la de tecnología (23-29 nov), compararlo con el estudio de engagement del nicho (`investigacion/2026-11-22-engagement-nicho.md`) y decidir qué cambiar primero.

**Fuente:** YouTube Data API (datos públicos a 29-nov, 17:30 España) y YouTube Analytics API (`subida/analytics_canal.py`, del 1 al 26-nov: Analytics va 2-3 días por detrás, así que aún no incluye los Shorts del 27 y 28 ni los dos de hoy). No se ha cambiado nada del canal.

## En 6 líneas

1. **Suscriptores: de 20 a 30 en una semana (+50 %).** 17.050 visualizaciones desde siempre.
2. **Los Shorts sostienen el canal:** cada uno saca entre 700 y 1.600 visualizaciones en el feed, sin depender de los suscriptores.
3. **Los largos no despegan: 29 visualizaciones entre los 4 publicados.** Los Shorts dicen «en el vídeo largo del canal», pero no enlazan al largo.
4. **Tecnología engancha el doble que animales** (2,2 % de likes frente a 1,1 %) y saca 4 veces más comentarios por cada 1.000 visualizaciones, aunque cada Short llega a algo menos de gente.
5. **Nuestros Shorts duran 28-53 s;** en el nicho enganchan el doble los de 61-90 s.
6. **El 96 % de las visualizaciones llega desde el feed de Shorts** y el 3 % desde la búsqueda. Casi nadie entra por el canal ni por suscripción.

## Shorts: animales frente a tecnología

| Bloque | Shorts | Visualiz. media | Likes / visualiz. | Coment. / 1.000 | Edad |
|---|---|---|---|---|---|
| Animales (18-21 nov) | 6 | **1.306** | 1,1 % | 0,13 | 8-11 días |
| Tecnología (23-28 nov) | 6 | 985 | **2,2 %** | **0,68** | 1-6 días |
| Tecnología con 4+ días | 3 | 1.003 | 1,7 % | 1,0 | 4-6 días |
| Nicho, Shorts de 30-60 s | — | — | 1,4 % de engagement | 0,13 (mediana) | — |

Cómo leerlo: en un canal así de pequeño, un Short recibe casi todas sus visualizaciones en los 2-3 primeros días, así que la diferencia de edad pesa poco. **Animales llega a más gente; tecnología hace que la gente reaccione.** Los dos bloques llevaban el mismo cierre «Comenta "No puede ser" o "Ya lo sabía"», así que la diferencia de comentarios viene del tema, no del cierre. Coincide con el estudio del nicho: informática tiene el engagement más alto y la menor competencia en español.

**Los mejores y los peores**

| Short | Visualiz. | Likes | Qué tiene |
|---|---|---|---|
| ¡NO le des pan a los patos! | 1.637 | 1,6 % | Orden directa + algo que haces tú |
| 3 lugares donde los animales NO te tienen miedo | 1.606 | 1,1 % | Lista + lugar concreto |
| Sin EINSTEIN, tu GPS fallaría 10 km cada día | 1.266 en 2 días | **3,2 %** | Cifra concreta + nombre famoso + tu móvil |
| Tu WhatsApp cruza el OCÉANO por un cable | 1.289 | 1,6 % (3 coment.) | Objeto cotidiano + sorpresa de escala |
| Por qué la IA se INVENTA cosas | **476** | 1,9 % | Tema que ya se ha visto mucho, sin cifra ni sorpresa |
| ¿Qué pasaría si DESAPARECIERAN los mosquitos? | 735 | 1,2 % | Pregunta muy repetida en el nicho |

Patrón: funcionan los títulos con **algo que el espectador hace o tiene** (pan, WhatsApp, GPS) y **una sorpresa medible** (10 km, un océano). Flojean las preguntas genéricas que ya circulan por todas partes (IA, mosquitos).

## Largos

| Largo | Dur. | Días | Visualiz. |
|---|---|---|---|
| Los 10 peces más VENENOSOS del océano | 8:23 | 11 | 11 |
| Qué pasa en 1 SEGUNDO cuando envías un WhatsApp | 6:57 | 6 | 5 |
| Qué pasa DENTRO de una IA cuando le preguntas algo | 6:39 | 4 | 0 |
| Cómo sabe tu MÓVIL dónde estás | 6:25 | 2 | 13 |

El de peces tenía (dato de Studio del 22-nov) 301 impresiones y un 2,0 % de clics en la miniatura. Con 30 suscriptores YouTube apenas enseña los largos en Inicio, y no les llega tráfico desde los Shorts porque no hay enlace. Cada largo cuesta horas de producción para menos de 15 visualizaciones.

## Retención, suscriptores y tráfico (YouTube Analytics, 1-26 nov)

**Retención por Short.** «Se quedaron viendo» = visualizaciones en las que la persona no pasó de largo (engaged views / visualizaciones).

| Short | Dur. | % medio visto | Se quedaron | Subs ganados |
|---|---|---|---|---|
| Por qué el WiFi va FATAL con el microondas | 0:44 | 51,8 % | **56,2 %** | 0 |
| Tu WhatsApp cruza el OCÉANO por un cable | 0:47 | 45,1 % | 51,7 % | 3 |
| 3 lugares donde los animales NO te tienen miedo | 0:34 | 69,4 % | 51,2 % | 3 |
| ¿Qué pasaría si DESAPARECIERAN los mosquitos? | 0:41 | 60,8 % | 50,2 % | 0 |
| Por qué la IA se INVENTA cosas | 0:53 | 55,6 % | 48,6 % | 2 |
| Cuando BORRAS una foto… no se borra | 0:48 | 53,3 % | 47,5 % | 0 |
| ¡NO le des pan a los patos! | 0:28 | 69,6 % | 45,0 % | 3 |
| El ornitorrinco parece un peluche… | 0:29 | 53,9 % | 45,1 % | 1 |
| ¿Qué pasa si te pica un PEZ ARAÑA? | 0:28 | 68,0 % | 42,4 % | 2 |
| Este pez parece una piedra… | 0:31 | **90,1 %** | 37,9 % | 1 |
| Whales (antiguo, 2025) | 0:42 | 55,7 % | 29,7 % | **6** |

| Bloque | % medio visto | Se quedaron | Seg. vistos de media | Subs por 1.000 visualiz. |
|---|---|---|---|---|
| Animales (6 Shorts) | 68,6 % | 45,2 % | 21 s | 1,3 |
| Tecnología (4 Shorts con datos) | 51,4 % | **52,6 %** | 24 s | 1,5 |

Cómo leerlo:
- **Tecnología engancha mejor desde el primer segundo:** pasa de largo menos gente (47 % frente a 55 %). Como sus Shorts son más largos, el % visto baja, pero los segundos vistos suben. El gancho funciona; lo que falla es la segunda mitad.
- **Los Shorts cortos de animales se ven casi enteros** (el pez piedra, al 90 %) pero retienen menos al inicio. Un Short de 28 s visto al 70 % son solo 20 s de visionado.
- **Ningún Short pasa de 30 s de visionado medio.** Para llegar a Shorts de 60-90 s hace falta un giro o dato nuevo hacia la mitad (el «regancho» de los largos) para no perder a la gente en la segunda parte.
- **Suscriptores:** +15 y −3 en noviembre, todos desde Shorts. El que más trae sigue siendo «Whales» (6), un Short antiguo con ballenas y emociones, no datos.

**Largos.** 14 visualizaciones en total con datos, un 30,5 % visto de media (2:33 de 8:23 en el de peces). 9 de esas 14 llegaron desde «vídeo relacionado» y ninguna desde los Shorts. Confirma la acción 1.

**De dónde vienen las visualizaciones**

| Origen | Visualiz. | % |
|---|---|---|
| Feed de Shorts | 10.598 | 95,7 % |
| Búsqueda de YouTube | 369 | 3,3 % |
| Página del canal | 56 | 0,5 % |
| Suscripciones / notificaciones | 9 | 0,1 % |
| Vídeo relacionado | 9 | 0,1 % |

**Países:** España 30 %, México 16 %, Argentina 8 %, Chile 7 %, Perú 6 %, Colombia 4 %. Argentina ve los Shorts casi enteros (88,7 % de media frente al 53 % de España): merece un tema pensado para el Cono Sur.

**CTR de miniaturas:** la API de Analytics no da impresiones ni CTR (YouTube solo los enseña en Studio). En los Shorts del feed apenas cuenta, porque no se elige por miniatura. El último dato del largo de peces es un 2,0 % de clics sobre 301 impresiones (Studio, 22-nov); para un canal nuevo lo normal está entre el 2 % y el 10 %. Si Luis quiere seguirlo, se mira en Studio → Contenido → largo → Estadísticas → Alcance.

## Acciones, por orden de prioridad

1. **Enlazar cada Short a su largo con «Vídeo relacionado»** (Studio → Short → Detalles → Vídeo relacionado). Es el único enlace que se puede tocar dentro de un Short y hoy no está puesto en ninguno. La API no permite hacerlo; lo hace Luis en 2 minutos por Short, o Claude por el navegador con su permiso. También se puede poner el enlace al largo en la primera línea del comentario fijado. *Impacto alto, coste casi nulo.*
2. **Bajar a 1 largo por semana y subir los Shorts a 60-90 s.** La semana de tecnología lleva 3 largos publicados con 18 visualizaciones en total (y un cuarto hoy). Ese tiempo rinde más en Shorts más largos, que en el nicho doblan el engagement (2,9 % frente a 1,4 %). El largo de la semana, en formato mapa o comparativa («El animal más peligroso de cada país de Latinoamérica»), que es lo que más dispara los outliers en el estudio.
3. **Alternar animales y tecnología en la misma semana**, en vez de bloques de una semana: animales para llegar a gente nueva, tecnología para likes y comentarios. Propuesta: 4 de animales y 3 de tecnología a la semana, y comparar a las 2 semanas.
4. **Títulos con objeto cotidiano + cifra o sorpresa concreta** (modelo GPS-Einstein y pan a los patos). Evitar preguntas que ya ha hecho todo el nicho («¿qué pasaría si…?», «por qué la IA…») salvo que lleven un dato que nadie espera.
5. **Contestar cada comentario en la primera hora** y fijar el mejor. Con 5 comentarios en total, cada respuesta cuenta y anima a otros a escribir.
6. **Meter un regancho a mitad de cada Short** (un segundo dato o giro hacia los 20-25 s), para que los de 60-90 s no pierdan a la gente en la segunda parte. Hoy nadie pasa de 30 s de visionado medio.
7. **Añadir retención y «se quedaron viendo» a `subida/informe48h.py`** ahora que la Analytics API está activa (cambio en el script, no en el canal).
8. **Seguir con la prueba de hora** ya prevista a partir del 30-nov (Shorts a las 18:00 frente a las 21:00 de España).

## Qué mirar dentro de 2 semanas (13-dic)

- Visualizaciones de los largos que tengan Shorts enlazados (objetivo: más de 100 cada uno).
- Shorts de 60-90 s frente a los de menos de 60 s: likes por visualización y «se quedaron viendo».
- Suscriptores: objetivo 60.
