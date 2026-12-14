"""Nichos virales (2026-12-14): qué nichos de Shorts en español tienen más picos de audiencia
en los últimos 30 días, fuera y dentro de nuestro nicho. Solo lee datos públicos.
Gasto ~2.100 unidades (21 búsquedas x 100 + listas baratas). Para si se acaba la cuota.
Uso (desde la raíz Alucinateconelmundo):
  subida/.venv/bin/python investigacion/2026-12-14-nichos-virales/nichos_virales.py [--dias 30]
Escribe investigacion/2026-12-14-nichos-virales/nichos.json y muestra un resumen por nicho.
"""
import argparse, datetime as dt, json, re, statistics as st, sys
from pathlib import Path
BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE / "subida"))
from googleapiclient.discovery import build  # noqa
from googleapiclient.errors import HttpError  # noqa
from subir import credenciales  # noqa

NICHOS = [  # (nicho, búsqueda) - un solo término amplio por nicho para no gastar cuota
    ("Animales", "curiosidades de animales"),
    ("Animales peligrosos", "animales más peligrosos"),
    ("Mar profundo", "criaturas del fondo del mar"),
    ("Tecnología/celular", "cosas que no sabías de tu celular"),
    ("IA", "inteligencia artificial curiosidades"),
    ("Ciencia", "experimentos de ciencia curiosos"),
    ("Espacio", "datos del universo que dan miedo"),
    ("Cuerpo humano", "datos curiosos del cuerpo humano"),
    ("Psicología", "datos psicológicos curiosos"),
    ("Historia", "historia que no te contaron"),
    ("Misterios", "misterios sin resolver"),
    ("Geografía/países", "curiosidades de países"),
    ("Latinoamérica", "curiosidades de latinoamérica"),
    ("Lugares", "lugares más extraños del mundo"),
    ("Cómo se hace", "cómo se fabrica"),
    ("Comida", "curiosidades de la comida"),
    ("Dinero", "datos curiosos del dinero"),
    ("Qué pasaría si", "qué pasaría si"),
    ("Ingeniería", "obras de ingeniería increíbles"),
    ("Supervivencia", "cómo sobrevivir si"),
    ("Mitos", "mitos que todos creen"),
]

def seg(iso):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    d, h, mi, s = (int(x or 0) for x in m.groups()) if m else (0, 0, 0, 0)
    return d*86400 + h*3600 + mi*60 + s

def main():
    p = argparse.ArgumentParser(); p.add_argument("--dias", type=int, default=30); a = p.parse_args()
    yt = build("youtube", "v3", credentials=credenciales(), cache_discovery=False)
    ahora = dt.datetime.now(dt.timezone.utc)
    desde = (ahora - dt.timedelta(days=a.dias)).strftime("%Y-%m-%dT%H:%M:%SZ")
    origen = {}
    for nicho, q in NICHOS:
        try:
            r = yt.search().list(part="id", q=q, type="video", order="viewCount", publishedAfter=desde,
                                 relevanceLanguage="es", videoDuration="short", maxResults=50).execute()
        except HttpError as e:
            print("Cuota o error en", nicho, "->", e.status_code if hasattr(e, "status_code") else e); break
        for it in r.get("items", []): origen.setdefault(it["id"]["videoId"], nicho)
    ids = list(origen); vids = []
    for i in range(0, len(ids), 50):
        r = yt.videos().list(part="snippet,statistics,contentDetails", id=",".join(ids[i:i+50])).execute()
        vids += r.get("items", [])
    canales = {v["snippet"]["channelId"] for v in vids}; subs = {}; cl = list(canales)
    for i in range(0, len(cl), 50):
        r = yt.channels().list(part="statistics", id=",".join(cl[i:i+50])).execute()
        for c in r.get("items", []): subs[c["id"]] = int(c["statistics"].get("subscriberCount", 0) or 0)
    filas = []
    for v in vids:
        sn, s = v["snippet"], v["statistics"]; dur = seg(v["contentDetails"]["duration"])
        if dur > 180: continue
        lang = (sn.get("defaultAudioLanguage") or sn.get("defaultLanguage") or "es").lower()
        if not lang.startswith("es"): continue
        vistas = int(s.get("viewCount", 0)); likes = int(s.get("likeCount", 0)); com = int(s.get("commentCount", 0))
        pub = dt.datetime.fromisoformat(sn["publishedAt"].replace("Z", "+00:00")); dias = max(1, (ahora - pub).days)
        sc = subs.get(sn["channelId"], 0)
        filas.append(dict(id=v["id"], url=f"https://youtube.com/shorts/{v['id']}", nicho=origen[v["id"]],
            titulo=sn["title"], canal=sn["channelTitle"], subs=sc, publicado=sn["publishedAt"][:10], dias=dias,
            duracion_s=dur, vistas=vistas, likes=likes, comentarios=com,
            engagement_pct=round(100*(likes+com)/vistas, 2) if vistas else 0,
            coment_por_mil=round(1000*com/vistas, 2) if vistas else 0,
            vistas_dia=round(vistas/dias), outlier_subs=round(vistas/sc, 1) if sc else None))
    out = BASE / "investigacion" / "2026-12-14-nichos-virales" / "nichos.json"
    out.write_text(json.dumps(dict(generado=ahora.isoformat(), dias=a.dias, total=len(filas), videos=filas),
                              ensure_ascii=False, indent=1))
    print(f"{len(filas)} Shorts en español guardados en {out}")
    print("nicho | n | mediana vistas | vistas/día med | engagement med % | coment/1000 med | >1M | outliers>10x subs (canal<100k)")
    for nicho, _ in NICHOS:
        f = [x for x in filas if x["nicho"] == nicho]
        if not f: continue
        med = lambda k: st.median(x[k] for x in f)
        out10 = sum(1 for x in f if x["outlier_subs"] and x["outlier_subs"] >= 10 and x["subs"] < 100000)
        print(f"{nicho} | {len(f)} | {med('vistas'):.0f} | {med('vistas_dia'):.0f} | {med('engagement_pct'):.2f} | "
              f"{med('coment_por_mil'):.2f} | {sum(1 for x in f if x['vistas'] >= 1e6)} | {out10}")

if __name__ == "__main__":
    main()
