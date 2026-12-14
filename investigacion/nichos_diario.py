"""Estudio diario de nichos (2026-12-14). Lo lanza herramientas/estudio_nichos.py cada día a las 9:15 (launchd).

Qué hace:
1. Rota 15 nichos (los 4 pilares del canal + candidatos nuevos) y cada día busca 5 de ellos: los Shorts en español
   con más vistas de los últimos 7 días. Así cada nicho se mide cada 3 días.
2. Sigue los Shorts ya vistos (hasta 10 días) y vuelve a pedir sus estadísticas: crecimiento real día a día.
3. Añade las últimas subidas de la competencia (radar-canales.json) y, lunes y jueves, lo que encontró radar.py.
4. Puntúa cada nicho por «capacidad de audiencia» y escribe investigacion/nichos/AAAA-MM-DD-nichos.md (+ .json),
   con copia en el cerebro (bóveda Obsidian).

Cuota de la API (10.000/día, se reinicia a las 9:00 de España; las subidas gastan ~2.050 por pieza y como mucho 4/día
= 8.200): búsquedas 5 × 100 = 500 + seguimiento y canales ~20 → ~520 unidades. Lunes y jueves no busca (radar.py ya
gasta ~1.300 ese día y aquí se reutiliza su resultado) → ~20 unidades. Nunca pasa de MAX_UNIDADES.
Retención de vídeos ajenos: la API no la da. Se usa como aproximación el engagement (likes y comentarios por vista);
la retención real solo existe para nuestros vídeos (Analytics), y va en la compilación semanal.

Uso (desde la raíz Alucinateconelmundo): subida/.venv/bin/python investigacion/nichos_diario.py [--sin-busquedas]
"""
import argparse, datetime as dt, json, math, re, shutil, statistics, sys
from pathlib import Path
from zoneinfo import ZoneInfo

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE / "subida"))
from googleapiclient.discovery import build  # noqa: E402
from subir import credenciales  # noqa: E402

MADRID = ZoneInfo("Europe/Madrid")
DIR = BASE / "investigacion" / "nichos"
SEGUIMIENTO = DIR / "seguimiento.json"
CACHE_CANALES = BASE / "investigacion" / "radar-canales.json"
CEREBRO = Path("/Users/luis/Desktop/Youtube/Youtube/Investigación/Nichos diarios")
MAX_UNIDADES = 700
POR_DIA = 5
DIAS_SEGUIMIENTO = 10
MIN_MUESTRA = 5
DIAS_BUSQUEDA = 7  # con 48 h la búsqueda devuelve muy pocos resultados

# (nicho, ¿pilar actual del canal?, búsqueda). Cambiar aquí para probar otros nichos.
NICHOS = [
    ("Animales", True, "curiosidades de animales"),
    ("Animales peligrosos", True, "animales más peligrosos del mundo"),
    ("Informática y tecnología", True, "curiosidades de tecnología"),
    ("Geografía y países", True, "curiosidades de países del mundo"),
    ("Historia curiosa", True, "historia curiosa datos que no sabías"),
    ("Espacio y universo", False, "curiosidades del universo espacio"),
    ("Cuerpo humano", False, "curiosidades del cuerpo humano"),
    ("Océano profundo", False, "criaturas del océano profundo"),
    ("Dinosaurios y prehistoria", False, "dinosaurios curiosidades"),
    ("Misterios sin resolver", False, "misterios sin resolver"),
    ("Mitología", False, "mitología curiosidades"),
    ("Ciencia y experimentos", False, "experimentos de ciencia increíbles"),
    ("Psicología", False, "datos psicológicos curiosos"),
    ("Comida y curiosidades", False, "curiosidades de la comida"),
    ("Récords y extremos", False, "récords mundiales increíbles"),
]
PILAR_RADAR = {"Animales": "Animales", "Informática": "Informática y tecnología", "Geografía": "Geografía y países",
               "Historia": "Historia curiosa"}


class Cuota:
    def __init__(self):
        self.gastado = 0

    def gastar(self, n):
        if self.gastado + n > MAX_UNIDADES:
            raise RuntimeError(f"Tope de cuota del estudio ({MAX_UNIDADES}) alcanzado")
        self.gastado += n


def segundos(iso):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    d, h, mi, s = (int(x or 0) for x in m.groups()) if m else (0, 0, 0, 0)
    return d * 86400 + h * 3600 + mi * 60 + s


PT = re.compile(r"[ãõ]|ção|ções|\b(você|não|muito|isso|está|pra|cachorro|então)\b")


def en_espanol(sn):
    lang = (sn.get("defaultAudioLanguage") or sn.get("defaultLanguage") or "").lower()
    if lang:
        return lang.startswith("es")
    t = f"{sn['title']} {sn.get('description', '')[:200]}".lower()
    return not PT.search(t)


def nichos_de_hoy(hoy):
    i = (hoy.toordinal() * POR_DIA) % len(NICHOS)
    return [NICHOS[(i + k) % len(NICHOS)] for k in range(POR_DIA)]


def puntuar(filas):
    """Capacidad de audiencia de un nicho con sus Shorts del día (0-100 aprox.).
    Velocidad (mediana de vistas/h del top 10) × engagement × accesibilidad (cuántos del top son de canales pequeños)."""
    top = sorted(filas, key=lambda f: f["vph"], reverse=True)[:10]
    if len(top) < MIN_MUESTRA:  # con 1-4 Shorts la nota es ruido
        return None
    vph = statistics.median(f["vph"] for f in top)
    eng = statistics.median(f["engagement_pct"] for f in top)
    peq = sum(f["subs"] < 100_000 for f in top) / len(top)
    outl = statistics.median(f["x_media"] for f in top)
    nota = min(math.log10(max(vph, 1)) / math.log10(50_000), 1) * 50 + min(eng, 10) / 10 * 25 + peq * 15 + min(outl, 10) / 10 * 10
    return {"n": len(filas), "mediana_vph": round(vph), "mediana_engagement_pct": round(eng, 2),
            "pct_canales_pequenos": round(peq * 100), "mediana_x_media": round(outl, 1), "nota": round(nota, 1)}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--sin-busquedas", action="store_true", help="no gasta búsquedas (lunes y jueves, tras radar.py)")
    a = p.parse_args()
    DIR.mkdir(parents=True, exist_ok=True)
    yt = build("youtube", "v3", credentials=credenciales(), cache_discovery=False)
    cuota = Cuota()
    ahora = dt.datetime.now(dt.timezone.utc)
    hoy = dt.datetime.now(MADRID)
    seg = json.loads(SEGUIMIENTO.read_text()) if SEGUIMIENTO.exists() else {}
    origen = {}  # videoId -> nicho

    medidos = []
    if not a.sin_busquedas:
        desde = (ahora - dt.timedelta(days=DIAS_BUSQUEDA)).strftime("%Y-%m-%dT%H:%M:%SZ")
        for nicho, _, q in nichos_de_hoy(hoy.date()):
            cuota.gastar(100)
            r = yt.search().list(part="id", q=q, type="video", videoDuration="short", order="viewCount",
                                 publishedAfter=desde, relevanceLanguage="es", maxResults=50).execute()
            for it in r.get("items", []):
                origen.setdefault(it["id"]["videoId"], nicho)
            medidos.append(nicho)
    else:  # lunes y jueves: reutiliza el radar de hoy (ya pagado)
        radar = BASE / "investigacion" / f"{hoy:%Y-%m-%d}-radar.json"
        if radar.exists():
            for f in json.loads(radar.read_text()):
                pilar = f["origen"].split(" (")[0]
                if f.get("short") and pilar in PILAR_RADAR:
                    origen.setdefault(f["id"], PILAR_RADAR[pilar])
            medidos = sorted(set(origen.values()))

    # Competencia: últimas subidas (1 unidad por canal + 1 por cada 50 canales)
    comp = json.loads(CACHE_CANALES.read_text()) if CACHE_CANALES.exists() else {}
    if comp:
        cuota.gastar(1)
        nombre_de = {v: k for k, v in comp.items()}
        for c in yt.channels().list(part="contentDetails", id=",".join(list(comp.values())[:50])).execute().get("items", []):
            cuota.gastar(1)
            r = yt.playlistItems().list(part="contentDetails", playlistId=c["contentDetails"]["relatedPlaylists"]["uploads"],
                                        maxResults=10).execute()
            for it in r.get("items", []):
                if it["contentDetails"].get("videoPublishedAt", "") >= (ahora - dt.timedelta(days=3)).isoformat()[:19]:
                    origen.setdefault(it["contentDetails"]["videoId"], f"Competencia: {nombre_de[c['id']]}")

    # Seguimiento: los Shorts de días anteriores que aún tienen menos de DIAS_SEGUIMIENTO días
    limite = (ahora - dt.timedelta(days=DIAS_SEGUIMIENTO)).isoformat()
    seg = {k: v for k, v in seg.items() if v["publicado"] >= limite}
    ids = list(dict.fromkeys(list(origen) + list(seg)))
    videos = []
    for i in range(0, len(ids), 50):
        cuota.gastar(1)
        videos += yt.videos().list(part="snippet,statistics,contentDetails", id=",".join(ids[i:i + 50])).execute().get("items", [])
    cids = sorted({v["snippet"]["channelId"] for v in videos})
    canales = {}
    for i in range(0, len(cids), 50):
        cuota.gastar(1)
        for c in yt.channels().list(part="statistics", id=",".join(cids[i:i + 50])).execute().get("items", []):
            s = c["statistics"]
            canales[c["id"]] = {"subs": int(s.get("subscriberCount", 0) or 0),
                                "media": int(s.get("viewCount", 0) or 0) / max(int(s.get("videoCount", 1) or 1), 1)}

    filas = []
    for v in videos:
        sn, st = v["snippet"], v.get("statistics", {})
        dur = segundos(v["contentDetails"].get("duration"))
        if dur > 180 or not en_espanol(sn):
            continue
        pub = dt.datetime.fromisoformat(sn["publishedAt"].replace("Z", "+00:00"))
        horas = max((ahora - pub).total_seconds() / 3600, 1)
        vistas, likes, coms = (int(st.get(k, 0) or 0) for k in ("viewCount", "likeCount", "commentCount"))
        c = canales.get(sn["channelId"], {"subs": 0, "media": 0})
        nicho = origen.get(v["id"]) or seg.get(v["id"], {}).get("nicho", "?")
        prev = seg.get(v["id"], {}).get("tomas", [])
        crec = None
        if prev:  # vistas/h reales desde la última toma
            t0 = dt.datetime.fromisoformat(prev[-1]["t"])
            crec = round((vistas - prev[-1]["vistas"]) / max((ahora - t0).total_seconds() / 3600, 1))
        fila = {"id": v["id"], "url": f"https://youtu.be/{v['id']}", "titulo": sn["title"], "canal": sn["channelTitle"],
                "nicho": nicho, "subs": c["subs"], "publicado": sn["publishedAt"], "horas": round(horas), "dur": dur,
                "vistas": vistas, "likes": likes, "comentarios": coms, "vph": round(vistas / horas),
                "vph_ultimo_dia": crec, "engagement_pct": round((likes + coms) / max(vistas, 1) * 100, 2),
                "x_media": round(vistas / c["media"], 1) if c["media"] else 0, "nuevo_hoy": v["id"] in origen}
        filas.append(fila)
        tomas = prev + [{"t": ahora.isoformat(), "vistas": vistas, "likes": likes, "comentarios": coms}]
        seg[v["id"]] = {"nicho": nicho, "titulo": sn["title"], "canal": sn["channelTitle"], "publicado": sn["publishedAt"],
                        "tomas": tomas[-DIAS_SEGUIMIENTO:]}
    SEGUIMIENTO.write_text(json.dumps(seg, ensure_ascii=False, indent=1))

    # Puntuación por nicho (solo los Shorts encontrados hoy para los nichos medidos)
    notas = {n: puntuar([f for f in filas if f["nicho"] == n and f["nuevo_hoy"]]) for n in medidos}
    notas = {n: x for n, x in notas.items() if x}
    pilar = {n: es for n, es, _ in NICHOS}

    # Media móvil de 7 días con los informes anteriores
    historico = {}
    for js in [j for j in sorted(DIR.glob("*-nichos.json")) if not j.name.startswith(f"{hoy:%Y-%m-%d}")][-6:]:
        for n, x in json.loads(js.read_text()).get("notas", {}).items():
            historico.setdefault(n, []).append(x["nota"])
    for n, x in notas.items():
        historico.setdefault(n, []).append(x["nota"])

    out = DIR / f"{hoy:%Y-%m-%d}-nichos.md"
    L = [f"# Estudio diario de nichos — {hoy:%Y-%m-%d %H:%M}", "",
         f"Shorts en español de los últimos 7 días (sin portugués). Gasto de cuota hoy: **{cuota.gastado} unidades**"
         + (" (lunes/jueves: datos del radar, sin búsquedas nuevas)." if a.sin_busquedas else "."), "",
         "**Nota** (0-100) = velocidad (mediana de vistas/h del top 10 en escala logarítmica, 50.000 v/h = 50) + engagement (likes y comentarios por "
         "vista, hasta 25) + canales pequeños en el top (<100.000 subs, hasta 15) + vistas frente a la media del canal "
         "(hasta 10). Una nota alta con muchos canales pequeños = hay audiencia y se puede entrar.", "",
         "## Nichos medidos hoy", "",
         "| Nicho | ¿Pilar? | Nota | Vistas/h (mediana) | Engagement % | Canales pequeños | × media | Shorts |",
         "|---|---|---|---|---|---|---|---|"]
    for n, x in sorted(notas.items(), key=lambda kv: kv[1]["nota"], reverse=True):
        L.append(f"| {n} | {'sí' if pilar.get(n) else 'candidato'} | **{x['nota']}** | {x['mediana_vph']:,} | "
                 f"{x['mediana_engagement_pct']} | {x['pct_canales_pequenos']} % | {x['mediana_x_media']} | {x['n']} |".replace(",", "."))
    pocos = [n for n in medidos if n not in notas]
    if pocos:
        L += ["", f"Sin datos suficientes hoy (<{MIN_MUESTRA} Shorts en español): {', '.join(pocos)}."]
    L += ["", "## Ranking de nichos (media de los últimos 7 informes)", "",
          "| # | Nicho | ¿Pilar? | Nota media | Veces medido |", "|---|---|---|---|---|"]
    rk = sorted(historico.items(), key=lambda kv: statistics.mean(kv[1]), reverse=True)
    for i, (n, xs) in enumerate(rk, 1):
        L.append(f"| {i} | {n} | {'sí' if pilar.get(n) else 'candidato'} | {statistics.mean(xs):.1f} | {len(xs)} |")
    L += ["", "## Shorts más virales ahora (top 15 por vistas/h)", "",
          "| # | Título | Canal | Nicho | Vistas | Vistas/h | Último día (v/h) | Engagement % | × media |",
          "|---|---|---|---|---|---|---|---|---|"]
    for i, f in enumerate(sorted(filas, key=lambda f: f["vph"], reverse=True)[:15], 1):
        t = f["titulo"].replace("|", "/")
        ud = f"{f['vph_ultimo_dia']:,}" if f["vph_ultimo_dia"] is not None else "nuevo"
        L.append(f"| {i} | [{t}]({f['url']}) | {f['canal']} | {f['nicho']} | {f['vistas']:,} | {f['vph']:,} | {ud} | "
                 f"{f['engagement_pct']} | {f['x_media']} |".replace(",", "."))
    L += ["", "_Retención de vídeos ajenos: la API de YouTube no la da; el engagement es la aproximación. "
          "La retención real de nuestros Shorts va en la compilación semanal (domingo)._", ""]
    out.write_text("\n".join(L), encoding="utf-8")
    (DIR / f"{hoy:%Y-%m-%d}-nichos.json").write_text(json.dumps(
        {"generado": ahora.isoformat(), "cuota": cuota.gastado, "medidos": medidos, "notas": notas, "shorts": filas},
        ensure_ascii=False, indent=1))
    try:
        CEREBRO.mkdir(parents=True, exist_ok=True)
        shutil.copy(out, CEREBRO / out.name)
    except OSError as e:
        print("No se pudo copiar al cerebro:", e)
    print(f"Estudio de nichos listo: {out} ({len(filas)} Shorts, {cuota.gastado} unidades)")


if __name__ == "__main__":
    main()
