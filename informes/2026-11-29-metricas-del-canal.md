# Métricas del canal y cómo subirlas (29-nov-2026)

**Para qué sirve:** ver cómo va el canal tras la semana de animales (18-22 nov) y la de tecnología (23-29 nov), compararlo con el estudio de engagement del nicho (`investigacion/2026-11-22-engagement-nicho.md`) y decidir qué cambiar primero.

**Fuente:** YouTube Data API con el token del canal, datos públicos a 29-nov a las 17:30 (España). Retención, CTR de miniaturas y origen de los suscriptores necesitan la **YouTube Analytics API**, que está desactivada en el proyecto de Google Cloud. En cuanto Luis la habilite se completa la sección «Retención y CTR» con `subida/analytics_canal.py`. No se ha cambiado nada del canal.

## En 5 líneas

1. **Suscriptores: de 20 a 30 en una semana (+50 %).** 17.050 visualizaciones desde siempre.
2. **Los Shorts sostienen el canal:** cada uno saca entre 700 y 1.600 visualizaciones en el feed, sin depender de los suscriptores.
3. **Los largos no despegan: 29 visualizaciones entre los 4 publicados.** Los Shorts dicen «en el vídeo largo del canal», pero no enlazan al largo.
4. **Tecnología engancha el doble que animales** (2,2 % de likes frente a 1,1 %) y saca 4 veces más comentarios por cada 1.000 visualizaciones, aunque cada Short llega a algo menos de gente.
5. **Nuestros Shorts duran 28-53 s;** en el nicho enganchan el doble los de 61-90 s.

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

## Retención y CTR

_Pendiente de habilitar la YouTube Analytics API._ Último dato disponible (Studio, 22-nov): los Shorts de animales retenían entre el 48 % y el 90 % de su duración y «se quedaron viendo» entre el 27 % y el 54 %; el largo de peces, un 30,5 % visto.

## Acciones, por orden de prioridad

1. **Enlazar cada Short a su largo con «Vídeo relacionado»** (Studio → Short → Detalles → Vídeo relacionado). Es el único enlace que se puede tocar dentro de un Short y hoy no está puesto en ninguno. La API no permite hacerlo; lo hace Luis en 2 minutos por Short, o Claude por el navegador con su permiso. También se puede poner el enlace al largo en la primera línea del comentario fijado. *Impacto alto, coste casi nulo.*
2. **Bajar a 1 largo por semana y subir los Shorts a 60-90 s.** La semana de tecnología lleva 3 largos publicados con 18 visualizaciones en total (y un cuarto hoy). Ese tiempo rinde más en Shorts más largos, que en el nicho doblan el engagement (2,9 % frente a 1,4 %). El largo de la semana, en formato mapa o comparativa («El animal más peligroso de cada país de Latinoamérica»), que es lo que más dispara los outliers en el estudio.
3. **Alternar animales y tecnología en la misma semana**, en vez de bloques de una semana: animales para llegar a gente nueva, tecnología para likes y comentarios. Propuesta: 4 de animales y 3 de tecnología a la semana, y comparar a las 2 semanas.
4. **Títulos con objeto cotidiano + cifra o sorpresa concreta** (modelo GPS-Einstein y pan a los patos). Evitar preguntas que ya ha hecho todo el nicho («¿qué pasaría si…?», «por qué la IA…») salvo que lleven un dato que nadie espera.
5. **Contestar cada comentario en la primera hora** y fijar el mejor. Con 5 comentarios en total, cada respuesta cuenta y anima a otros a escribir.
6. **Habilitar la YouTube Analytics API** para medir retención, CTR y suscriptores por vídeo, y que `subida/informe48h.py` deje de usar solo datos públicos.
7. **Seguir con la prueba de hora** ya prevista a partir del 30-nov (Shorts a las 18:00 frente a las 21:00 de España).

## Qué mirar dentro de 2 semanas (13-dic)

- Visualizaciones de los largos que tengan Shorts enlazados (objetivo: más de 100 cada uno).
- Shorts de 60-90 s frente a los de menos de 60 s: likes por visualización y «se quedaron viendo».
- Suscriptores: objetivo 60.
