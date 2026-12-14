"""Estudio de tecnología (2026-12-14): Shorts y largos de tecnología en español de los últimos N días
y los últimos vídeos de los canales de tecnología pequeños/medianos que más destacan. Solo lee datos públicos.
Gasto ~2.600 unidades (24 búsquedas x 100 + listas baratas). Para si se acaba la cuota.
Uso (desde la raíz Alucinateconelmundo):
  subida/.venv/bin/python investigacion/2026-12-14-tecnologia/tecnologia.py [--dias 60]
  Solo los 7 largos que faltaron el 14-dic, sin pisar el JSON:
  ... tecnologia.py --desde-busqueda 17 --salida tecnologia-largos.json
Escribe investigacion/2026-12-14-tecnologia/tecnologia.json y muestra un resumen.
"""
import argparse, datetime as dt, json, re, statistics as st, sys
from pathlib import Path
BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE / "subida"))
from googleapiclient.discovery import build  # noqa
from googleapiclient.errors import HttpError  # noqa
from subir import credenciales  # noqa

# (tema, búsqueda, duración API: short <4 min, medium 4-20 min)
BUSQUEDAS = [
    ("Mitos del móvil", "mitos del celular", "short"),
    ("Mitos del móvil", "cosas que haces mal con tu celular", "short"),
    ("Trucos del móvil", "trucos ocultos del celular", "short"),
    ("Batería/carga", "batería del celular", "short"),
    ("Cómo funciona", "cómo funciona internet", "short"),
    ("Cómo funciona", "así funciona tu celular por dentro", "short"),
    ("Cómo se hace tech", "cómo se fabrican los chips", "short"),
    ("Privacidad", "tu celular te escucha", "short"),
    ("WhatsApp/apps", "whatsapp truco", "short"),
    ("IA", "inteligencia artificial explicada fácil", "short"),
    ("Historia tech", "historia de la tecnología curiosidades", "short"),
    ("Historia tech", "por qué el teclado", "short"),
    ("Internet/redes", "qué pasa cuando envías un mensaje", "short"),
    ("Videojuegos tech", "curiosidades de videojuegos", "short"),
    ("Hackers/seguridad", "hackers curiosidades", "short"),
    ("Objetos cotidianos", "por qué los objetos tienen", "short"),
    ("Largo explicado", "cómo funciona explicado", "medium"),
    ("Largo explicado", "inteligencia artificial explicada", "medium"),
    ("Largo historia", "historia de internet", "medium"),
    ("Largo historia", "historia de los videojuegos", "medium"),
    ("Largo mitos", "mitos de la tecnología", "medium"),
    ("Largo hackers", "el hackeo más grande de la historia", "medium"),
    ("Largo inventos", "inventos que cambiaron el mundo", "medium"),
    ("Largo móvil", "secretos de tu celular", "medium"),
]

def seg(iso):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    d, h, mi, s = (int(x or 0) for x in m.groups()) if m else (0, 0, 0, 0)
    return d*86400 + h*3600 + mi*60 + s

def fila(v, origen, subs, ahora):
    sn, s = v["snippet"], v["statistics"]; dur = seg(v["contentDetails"]["duration"])
    lang = (sn.get("defaultAudioLanguage") or sn.get("defaultLanguage") or "es").lower()
    if not lang.startswith("es"): return None
    vistas = int(s.get("viewCount", 0)); likes = int(s.get("likeCount", 0)); com = int(s.get("commentCount", 0))
    pub = dt.datetime.fromisoformat(sn["publishedAt"].replace("Z", "+00:00")); dias = max(1, (ahora - pub).days)
    sc = subs.get(sn["channelId"], {}).get("subs", 0)
    return dict(id=v["id"], url=f"https://youtu.be/{v['id']}", tema=origen, titulo=sn["title"],
        canal=sn["channelTitle"], canal_id=sn["channelId"], subs=sc, publicado=sn["publishedAt"][:10], dias=dias,
        duracion_s=dur, tipo="Short" if dur <= 180 else "Largo", vistas=vistas, likes=likes, comentarios=com,
        engagement_pct=round(100*(likes+com)/vistas, 2) if vistas else 0,
        coment_por_mil=round(1000*com/vistas, 2) if vistas else 0,
        vistas_dia=round(vistas/dias), outlier_subs=round(vistas/sc, 1) if sc else None,
        descripcion=sn.get("description", "")[:400], tags=sn.get("tags", [])[:15])

def videos(yt, ids):
    out = []
    for i in range(0, len(ids), 50):
        out += yt.videos().list(part="snippet,statistics,contentDetails", id=",".join(ids[i:i+50])).execute().get("items", [])
    return out

def main():
    p = argparse.ArgumentParser(); p.add_argument("--dias", type=int, default=60)
    p.add_argument("--desde-busqueda", type=int, default=0, help="índice de la primera búsqueda (17 = solo los largos que faltaron)")
    p.add_argument("--salida", default="tecnologia.json"); a = p.parse_args()
    yt = build("youtube", "v3", credentials=credenciales(), cache_discovery=False)
    ahora = dt.datetime.now(dt.timezone.utc)
    desde = (ahora - dt.timedelta(days=a.dias)).strftime("%Y-%m-%dT%H:%M:%SZ")
    origen = {}
    for tema, q, dur in BUSQUEDAS[a.desde_busqueda:]:
        try:
            r = yt.search().list(part="id", q=q, type="video", order="viewCount", publishedAfter=desde,
                                 relevanceLanguage="es", videoDuration=dur, maxResults=50).execute()
        except HttpError as e:
            print("Cuota o error en", q, "->", e); break
        for it in r.get("items", []): origen.setdefault(it["id"]["videoId"], tema)
    vids = videos(yt, list(origen))
    cl = list({v["snippet"]["channelId"] for v in vids}); canales = {}
    for i in range(0, len(cl), 50):
        r = yt.channels().list(part="snippet,statistics,contentDetails", id=",".join(cl[i:i+50])).execute()
        for c in r.get("items", []):
            canales[c["id"]] = dict(nombre=c["snippet"]["title"], pais=c["snippet"].get("country"),
                subs=int(c["statistics"].get("subscriberCount", 0) or 0), videos=int(c["statistics"].get("videoCount", 0) or 0),
                vistas=int(c["statistics"].get("viewCount", 0) or 0),
                uploads=c["contentDetails"]["relatedPlaylists"]["uploads"], creado=c["snippet"]["publishedAt"][:10])
    filas = [f for f in (fila(v, origen[v["id"]], canales, ahora) for v in vids) if f]
    # Canales a estudiar a fondo: los de <1M subs con más vídeos por encima de sus suscriptores
    puntos = {}
    for f in filas:
        c = canales.get(f["canal_id"])
        if c and 1000 <= c["subs"] < 1_000_000 and f["outlier_subs"] and f["outlier_subs"] >= 2:
            puntos[f["canal_id"]] = puntos.get(f["canal_id"], 0) + f["outlier_subs"]
    top = sorted(puntos, key=lambda k: -puntos[k])[:18]
    ultimos = []
    for cid in top:
        try:
            r = yt.playlistItems().list(part="contentDetails", playlistId=canales[cid]["uploads"], maxResults=30).execute()
        except HttpError as e:
            print("Error lista", canales[cid]["nombre"], e); continue
        ids = [it["contentDetails"]["videoId"] for it in r.get("items", [])]
        for v in videos(yt, ids):
            f = fila(v, "Canal:" + canales[cid]["nombre"], canales, ahora)
            if f: ultimos.append(f)
    out = Path(__file__).resolve().parent / a.salida
    out.write_text(json.dumps(dict(generado=ahora.isoformat(), dias=a.dias, busqueda=filas, canales_estudiados=top,
                                   canales=canales, ultimos_de_canales=ultimos), ensure_ascii=False, indent=1))
    print(f"{len(filas)} vídeos de búsqueda y {len(ultimos)} de {len(top)} canales en {out}")
    for t in ("Short", "Largo"):
        f = [x for x in filas if x["tipo"] == t]
        if f: print(t, len(f), "mediana vistas", st.median(x["vistas"] for x in f), "eng", st.median(x["engagement_pct"] for x in f))
    for cid in top: print(canales[cid]["nombre"], canales[cid]["subs"], round(puntos[cid], 1))

if __name__ == "__main__":
    main()
