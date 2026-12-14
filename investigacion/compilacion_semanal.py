"""Compilación semanal (2026-12-14). La lanza herramientas/estudio_nichos.py los domingos, después del estudio diario.

Junta los 7 últimos estudios diarios (investigacion/nichos/) y los radares de la semana, y escribe
investigacion/nichos/AAAA-MM-DD-semana.md + brief-guiones.json: lo más visto de la semana, qué nichos tienen más
capacidad de audiencia, patrones de títulos y la retención real de nuestros Shorts (Analytics). Es la base para
preparar el lote de guiones del lunes (regla: Luis aprueba los guiones antes de renderizar).

Cuota: ~3 unidades de la Data API (refresca las vistas del top) + Analytics API (cuota aparte). Sin búsquedas.
Uso: subida/.venv/bin/python investigacion/compilacion_semanal.py
"""
import collections, datetime as dt, json, re, shutil, statistics, sys
from pathlib import Path
from zoneinfo import ZoneInfo

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE / "subida"))
from googleapiclient.discovery import build  # noqa: E402
from subir import credenciales  # noqa: E402
from nichos_diario import NICHOS, PILAR_RADAR  # noqa: E402

MADRID = ZoneInfo("Europe/Madrid")
DIR = BASE / "investigacion" / "nichos"
CEREBRO = Path("/Users/luis/Desktop/Youtube/Youtube/Investigación/Nichos diarios")
VACIAS = set("""de la el los las un una y que en del por con para es se su al lo más mas como qué no este esta son
cómo esto eso shorts short viral parati fyp the and you""".split())


def main():
    hoy = dt.datetime.now(MADRID)
    desde = hoy.date() - dt.timedelta(days=6)
    diarios = [p for p in sorted(DIR.glob("*-nichos.json")) if p.name[:10] >= f"{desde}"]
    shorts, notas = {}, collections.defaultdict(list)
    for p in diarios:
        d = json.loads(p.read_text())
        for n, x in d.get("notas", {}).items():
            notas[n].append(x)
        for f in d.get("shorts", []):
            shorts[f["id"]] = f  # se queda la toma más reciente
    for p in sorted((BASE / "investigacion").glob("*-radar.json")):
        if p.name[:10] >= f"{desde}":
            for f in json.loads(p.read_text()):
                pilar = f["origen"].split(" (")[0]
                if f.get("short") and f["id"] not in shorts:
                    shorts[f["id"]] = {"id": f["id"], "url": f"https://youtu.be/{f['id']}", "titulo": f["titulo"],
                                       "canal": f["canal"], "nicho": PILAR_RADAR.get(pilar, f["origen"]),
                                       "vistas": f["vistas"], "vph": round(f["vph"]), "x_media": round(f["x_media"], 1),
                                       "engagement_pct": round((f["likes"] + f["coment"]) / max(f["vistas"], 1) * 100, 2)}

    yt = build("youtube", "v3", credentials=credenciales(), cache_discovery=False)
    top_ids = [f["id"] for f in sorted(shorts.values(), key=lambda f: f["vistas"], reverse=True)[:150]]
    for i in range(0, len(top_ids), 50):  # vistas al día de hoy (1 unidad por 50)
        for v in yt.videos().list(part="statistics", id=",".join(top_ids[i:i + 50])).execute().get("items", []):
            shorts[v["id"]]["vistas"] = int(v["statistics"].get("viewCount", 0) or 0)
    top = sorted(shorts.values(), key=lambda f: f["vistas"], reverse=True)[:25]

    pilar = {n: es for n, es, _ in NICHOS}
    rk = sorted(((n, statistics.mean(x["nota"] for x in xs), statistics.median(x["mediana_vph"] for x in xs),
                  statistics.median(x["mediana_engagement_pct"] for x in xs),
                  statistics.median(x["pct_canales_pequenos"] for x in xs), len(xs)) for n, xs in notas.items()),
                key=lambda r: r[1], reverse=True)
    por_nicho = collections.defaultdict(list)
    for f in shorts.values():
        por_nicho[f["nicho"]].append(f["vistas"])

    palabras = collections.Counter(w for f in top for w in re.findall(r"[a-záéíóúñü]{4,}", f["titulo"].lower())
                                   if w not in VACIAS)
    con_num = sum(bool(re.search(r"\d", f["titulo"])) for f in top)
    con_preg = sum("?" in f["titulo"] for f in top)
    con_emoji = sum(bool(re.search(r"[\U0001F300-\U0001FAFF]", f["titulo"])) for f in top)

    # Nuestros Shorts de la semana: retención real (Analytics va 2-3 días por detrás)
    propios = []
    try:
        ya = build("youtubeAnalytics", "v2", credentials=credenciales(), cache_discovery=False)
        r = ya.reports().query(ids="channel==MINE", startDate=f"{hoy.date() - dt.timedelta(days=13)}",
                               endDate=f"{hoy.date()}", dimensions="video",
                               metrics="views,averageViewPercentage,averageViewDuration,likes,subscribersGained",
                               sort="-views", maxResults=15).execute()
        filas = r.get("rows", [])
        titulos = {}
        if filas:
            for v in yt.videos().list(part="snippet", id=",".join(x[0] for x in filas)).execute().get("items", []):
                titulos[v["id"]] = v["snippet"]["title"]
        propios = [{"id": x[0], "titulo": titulos.get(x[0], x[0]), "vistas": x[1], "retencion_pct": round(x[2]),
                    "duracion_media_s": x[3], "likes": x[4], "subs": x[5]} for x in filas]
    except Exception as e:  # noqa: BLE001
        print("Analytics no disponible:", str(e)[:200])

    L = [f"# Compilación semanal de nichos — semana del {desde:%d-%m} al {hoy:%d-%m-%Y}", "",
         f"Base para el lote de guiones de la semana que viene. {len(diarios)} estudios diarios y "
         f"{len(shorts)} Shorts seguidos.", "",
         "## Nichos con más capacidad de audiencia esta semana", "",
         "| # | Nicho | ¿Pilar? | Nota media | Vistas/h (mediana) | Engagement % | Canales pequeños | Veces medido |",
         "|---|---|---|---|---|---|---|---|"]
    for i, (n, nota, vph, eng, peq, k) in enumerate(rk, 1):
        L.append(f"| {i} | {n} | {'sí' if pilar.get(n) else 'candidato'} | **{nota:.1f}** | {vph:,.0f} | {eng:.2f} | "
                 f"{peq:.0f} % | {k} |".replace(",", "."))
    candidatos = [r for r in rk[:5] if not pilar.get(r[0])]
    if candidatos:
        L += ["", f"**Candidatos que superan a algún pilar:** {', '.join(r[0] for r in candidatos)}. "
              "Se pueden probar como ángulo dentro de un pilar (p. ej. océano → animales, espacio → geografía) "
              "sin cambiar el nicho del canal sin el OK de Luis."]
    L += ["", "## Lo más visto de la semana (25 Shorts)", "",
          "| # | Título | Canal | Nicho | Vistas | Engagement % | × media |", "|---|---|---|---|---|---|---|"]
    for i, f in enumerate(top, 1):
        t = f["titulo"].replace("|", "/")
        L.append(f"| {i} | [{t}]({f['url']}) | {f['canal']} | {f['nicho']} | {f['vistas']:,} | "
                 f"{f.get('engagement_pct', 0)} | {f.get('x_media', 0)} |".replace(",", "."))
    L += ["", "## Patrones de títulos (top 25)", "",
          f"- Palabras que más se repiten: {', '.join(w for w, _ in palabras.most_common(15))}",
          f"- Con número: {con_num} de {len(top)} · con pregunta: {con_preg} · con emoji: {con_emoji}", ""]
    if propios:
        L += ["## Nuestros vídeos (últimos 14 días, Analytics)", "",
              "| Título | Vistas | Retención media | Duración vista | Likes | Subs ganados |", "|---|---|---|---|---|---|"]
        for f in propios:
            L.append(f"| [{f['titulo'].replace('|', '/')}](https://youtu.be/{f['id']}) | {f['vistas']} | "
                     f"{f['retencion_pct']} % | {f['duracion_media_s']} s | {f['likes']} | {f['subs']} |")
        L.append("")
    L += ["## Para los guiones de la semana que viene", "",
          "_Pendiente: al preparar el lote del lunes, Claude propone aquí las piezas de la semana (1 Short diario + "
          "1 largo cada 2 días) a partir de los 3 nichos con más nota y de los temas del top 25, adaptados a nuestros "
          "pilares (Animales al centro) y a las reglas del canal. Luis aprueba los guiones antes de renderizar._", ""]
    out = DIR / f"{hoy:%Y-%m-%d}-semana.md"
    out.write_text("\n".join(L), encoding="utf-8")
    (DIR / "brief-guiones.json").write_text(json.dumps(
        {"semana": f"{desde}/{hoy.date()}", "ranking_nichos": [{"nicho": r[0], "pilar": pilar.get(r[0], False),
                                                                 "nota": round(r[1], 1)} for r in rk],
         "top_shorts": top, "palabras_titulos": palabras.most_common(20), "propios": propios},
        ensure_ascii=False, indent=1))
    try:
        CEREBRO.mkdir(parents=True, exist_ok=True)
        shutil.copy(out, CEREBRO / out.name)
    except OSError as e:
        print("No se pudo copiar al cerebro:", e)
    print(f"Compilación semanal lista: {out}")


if __name__ == "__main__":
    main()
