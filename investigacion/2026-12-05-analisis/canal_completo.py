"""Análisis completo del canal (2026-12-05): todos los vídeos con datos públicos + YouTube Analytics.
Uso (desde la raíz Alucinateconelmundo):
  subida/.venv/bin/python investigacion/2026-12-05-analisis/canal_completo.py
Escribe investigacion/2026-12-05-analisis/canal.json. Solo lee; no cambia nada del canal.
"""
import datetime as dt, json, re, sys
from pathlib import Path
BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE / "subida"))
from googleapiclient.discovery import build  # noqa
from subir import credenciales  # noqa

def seg(iso):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    d, h, mi, s = (int(x or 0) for x in m.groups()) if m else (0, 0, 0, 0)
    return d*86400 + h*3600 + mi*60 + s

cr = credenciales()
yt = build("youtube", "v3", credentials=cr, cache_discovery=False)
ya = build("youtubeAnalytics", "v2", credentials=cr, cache_discovery=False)
out = {"generado": dt.datetime.now().isoformat()}
ch = yt.channels().list(part="contentDetails,statistics", mine=True).execute()["items"][0]
out["canal"] = ch["statistics"]
pl = ch["contentDetails"]["relatedPlaylists"]["uploads"]
ids, tok = [], None
while True:
    r = yt.playlistItems().list(part="contentDetails", playlistId=pl, maxResults=50, pageToken=tok).execute()
    ids += [i["contentDetails"]["videoId"] for i in r["items"]]
    tok = r.get("nextPageToken")
    if not tok: break
vids = []
for i in range(0, len(ids), 50):
    r = yt.videos().list(part="snippet,statistics,contentDetails,status", id=",".join(ids[i:i+50])).execute()
    for v in r["items"]:
        sn, st = v["snippet"], v.get("statistics", {})
        vids.append({"id": v["id"], "titulo": sn["title"], "publicado": sn["publishedAt"],
                     "programado": v["status"].get("publishAt"), "privacidad": v["status"]["privacyStatus"],
                     "dur_s": seg(v["contentDetails"]["duration"]), "vistas": int(st.get("viewCount", 0)),
                     "likes": int(st.get("likeCount", 0)), "comentarios": int(st.get("commentCount", 0)),
                     "tags": sn.get("tags", [])[:10]})
out["videos"] = vids
hoy = dt.date.today()
E = (hoy - dt.timedelta(days=1)).isoformat()
def q(name, start="2025-01-01", **kw):
    try:
        r = ya.reports().query(ids="channel==MINE", startDate=start, endDate=E, **kw).execute()
        out[name] = {"cols": [c["name"] for c in r["columnHeaders"]], "rows": r.get("rows", [])}
        print("OK", name, len(out[name]["rows"]))
    except Exception as e:
        out[name] = {"error": str(e)[:300]}; print("ERR", name, str(e)[:200])
base = "views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained,subscribersLost,likes,comments,shares"
q("total", start="2026-11-01", metrics=base)
q("dia", start="2026-11-01", dimensions="day", metrics="views,subscribersGained,subscribersLost,estimatedMinutesWatched", sort="day")
q("tipo", start="2026-11-01", dimensions="creatorContentType", metrics=base)
q("por_video", dimensions="video", metrics=base, sort="-views", maxResults=200)
q("engaged", dimensions="video", metrics="views,engagedViews", sort="-views", maxResults=200)
# La Analytics API rechaza videoThumbnailImpressions/ClickRate en cualquier informe ("The query is not supported"); el CTR solo se ve en YouTube Studio.
out["ctr"] = {"error": "no disponible en la Analytics API; consultar en YouTube Studio"}
q("trafico", start="2026-11-01", dimensions="insightTrafficSourceType", metrics="views,estimatedMinutesWatched", sort="-views")
q("trafico_tipo", start="2026-11-01", dimensions="insightTrafficSourceType,creatorContentType", metrics="views", sort="-views")
q("pais", start="2026-11-01", dimensions="country", metrics="views,averageViewPercentage", sort="-views", maxResults=15)
q("edad", start="2026-11-01", dimensions="ageGroup", metrics="viewerPercentage")
q("sexo", start="2026-11-01", dimensions="gender", metrics="viewerPercentage")
# curva de retención de cada vídeo con datos (audienceWatchRatio por % de duración)
out["retencion"] = {}
for v in vids:
    try:
        r = ya.reports().query(ids="channel==MINE", startDate="2025-01-01", endDate=E, dimensions="elapsedVideoTimeRatio",
                               metrics="audienceWatchRatio,relativeRetentionPerformance", filters=f"video=={v['id']}").execute()
        if r.get("rows"): out["retencion"][v["id"]] = r["rows"]
    except Exception as e:
        out["retencion"][v["id"]] = {"error": str(e)[:150]}
dest = Path(__file__).resolve().parent / "canal.json"
dest.write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(len(vids), "vídeos ->", dest)
