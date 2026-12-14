"""Competencia (2026-12-05): qué funciona AHORA (últimos 90 días) en tecnología y en curiosidades
(animales, planeta/geografía, historia) en español. Solo lee datos públicos. Gasto ~3.500 unidades.
Uso (desde la raíz Alucinateconelmundo):
  subida/.venv/bin/python investigacion/2026-12-05-analisis/competencia.py [--dias 90]
Escribe investigacion/2026-12-14-competencia/competencia.json
"""
import argparse, datetime as dt, json, re, sys
from pathlib import Path
BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE / "subida"))
from googleapiclient.discovery import build  # noqa
from subir import credenciales  # noqa

BUSQUEDAS = [
    ("Tecnología", "cómo funciona internet explicado"), ("Tecnología", "curiosidades tecnología shorts"),
    ("Tecnología", "cómo funciona tu móvil"), ("Tecnología", "datos curiosos informática"),
    ("Tecnología", "historia de la tecnología curiosidades"), ("Tecnología", "inteligencia artificial explicado fácil"),
    ("Tecnología", "cosas que no sabías de tu celular"), ("Tecnología", "secretos de la tecnología que usas cada día"),
    ("Animales", "curiosidades de animales"), ("Animales", "animales más peligrosos del mundo"),
    ("Animales", "datos curiosos animales shorts"), ("Animales", "animales que no sabías que existían"),
    ("Planeta", "lugares más extraños del mundo"), ("Planeta", "curiosidades del planeta tierra"),
    ("Planeta", "curiosidades de países"), ("Planeta", "el océano profundo curiosidades"),
    ("Historia", "historia curiosa datos que no sabías"), ("Historia", "misterios de la historia shorts"),
]
CANALES = {  # nombre -> pilar; se resuelven por búsqueda de canal (o caché)
    "Nate Gentile": "Tecnología", "Dot CSV": "Tecnología", "QuantumFracture": "Tecnología",
    "Date un Vlog": "Tecnología", "CdeCiencia": "Tecnología", "Topes de Gama": "Tecnología",
    "SORPRENDENTE": "Curiosidades", "BÚHO SABIO": "Curiosidades", "Curiosidad Animal": "Animales",
    "Andrés Andel": "Curiosidades", "Tigrazo": "Animales", "Curiosidades con Mike": "Curiosidades",
}
CACHE = BASE / "investigacion" / "radar-canales.json"

def seg(iso):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    d, h, mi, s = (int(x or 0) for x in m.groups()) if m else (0, 0, 0, 0)
    return d*86400 + h*3600 + mi*60 + s

def es_es(sn):
    lang = (sn.get("defaultAudioLanguage") or sn.get("defaultLanguage") or "").lower()
    if lang: return lang.startswith("es")
    t = sn["title"].lower()
    return bool(re.search(r"[ñ¿¡áéíóú]", t)) or any(p in t.split() for p in "el la los las de que y en un una por para con más como".split())

def main():
    p = argparse.ArgumentParser(); p.add_argument("--dias", type=int, default=90); a = p.parse_args()
    yt = build("youtube", "v3", credentials=credenciales(), cache_discovery=False)
    ahora = dt.datetime.now(dt.timezone.utc)
    desde = (ahora - dt.timedelta(days=a.dias)).strftime("%Y-%m-%dT%H:%M:%SZ")
    origen = {}
    for pilar, q in BUSQUEDAS:
        for dur in ("short", "medium"):
            r = yt.search().list(part="id", q=q, type="video", order="viewCount", publishedAfter=desde,
                                 relevanceLanguage="es", videoDuration=dur, maxResults=25).execute()
            for it in r.get("items", []): origen.setdefault(it["id"]["videoId"], pilar)
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    for nombre, pilar in CANALES.items():
        if nombre not in cache:
            r = yt.search().list(part="id", q=nombre, type="channel", maxResults=1).execute()
            if r.get("items"): cache[nombre] = r["items"][0]["id"]["channelId"]
        if nombre not in cache: continue
        c = yt.channels().list(part="contentDetails", id=cache[nombre]).execute().get("items", [])
        if not c: continue
        r = yt.playlistItems().list(part="contentDetails", playlistId=c[0]["contentDetails"]["relatedPlaylists"]["uploads"], maxResults=50).execute()
        for it in r.get("items", []): origen.setdefault(it["contentDetails"]["videoId"], "Canal:" + pilar)
    CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1))
    ids = list(origen); videos = []
    for i in range(0, len(ids), 50):
        videos += yt.videos().list(part="snippet,statistics,contentDetails", id=",".join(ids[i:i+50])).execute().get("items", [])
    canales = {}
    chs = sorted({v["snippet"]["channelId"] for v in videos})
    for i in range(0, len(chs), 50):
        for c in yt.channels().list(part="statistics,snippet", id=",".join(chs[i:i+50])).execute().get("items", []):
            st = c["statistics"]
            canales[c["id"]] = {"nombre": c["snippet"]["title"], "subs": int(st.get("subscriberCount", 0) or 0),
                                "videos": int(st.get("videoCount", 0) or 0), "vistas": int(st.get("viewCount", 0) or 0)}
    filas = []
    for v in videos:
        sn, st = v["snippet"], v.get("statistics", {})
        if not es_es(sn): continue
        pub = dt.datetime.fromisoformat(sn["publishedAt"].replace("Z", "+00:00"))
        dias = max((ahora - pub).days, 1)
        if dias > a.dias: continue
        vistas = int(st.get("viewCount", 0) or 0)
        if vistas < 5000: continue
        likes, coms = int(st.get("likeCount", 0) or 0), int(st.get("commentCount", 0) or 0)
        c = canales.get(sn["channelId"], {}); media = c.get("vistas", 0) / max(c.get("videos", 1), 1)
        dur = seg(v["contentDetails"]["duration"])
        filas.append({"id": v["id"], "url": f"https://youtu.be/{v['id']}", "pilar": origen[v["id"]], "titulo": sn["title"],
                      "canal": sn["channelTitle"], "subs": c.get("subs", 0), "publicado": sn["publishedAt"][:10], "dias": dias,
                      "duracion_s": dur, "tipo": "Short" if dur <= 180 else "Largo", "vistas": vistas, "likes": likes,
                      "comentarios": coms, "engagement_pct": round((likes + coms) / vistas * 100, 2),
                      "coment_por_mil": round(coms / vistas * 1000, 2), "outlier_media_canal": round(vistas / max(media, 1), 2),
                      "outlier_subs": round(vistas / max(c.get("subs", 0), 1000), 2), "vistas_dia": round(vistas / dias),
                      "descripcion": sn.get("description", "")[:300], "tags": sn.get("tags", [])[:12]})
    filas.sort(key=lambda f: f["vistas_dia"], reverse=True)
    dest = Path(__file__).resolve().parent / "competencia.json"
    dest.write_text(json.dumps({"generado": ahora.isoformat(), "dias": a.dias, "total": len(filas), "canales": canales, "videos": filas},
                               ensure_ascii=False, indent=1))
    print(len(filas), "vídeos ->", dest)

if __name__ == "__main__":
    main()
