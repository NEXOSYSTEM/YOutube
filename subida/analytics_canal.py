"""Métricas de YouTube Analytics del canal (retención, CTR, suscriptores, tráfico). Uso: .venv/bin/python analytics_canal.py [carpeta_salida]"""
import sys, json
sys.path.insert(0, "/Users/luis/Desktop/Youtube/Alucinateconelmundo/subida")
from subir import credenciales
from googleapiclient.discovery import build
ya = build("youtubeAnalytics","v2",credentials=credenciales(),cache_discovery=False)
S, E = "2026-11-01", "2026-11-28"
out = {}
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
def q(name, **kw):
    try:
        r = ya.reports().query(ids="channel==MINE", startDate=kw.pop("start",S), endDate=E, **kw).execute()
        out[name] = {"cols":[c["name"] for c in r["columnHeaders"]], "rows":r.get("rows",[])}
        print("OK", name, len(out[name]["rows"]))
    except Exception as e:
        out[name] = {"error": str(e)[:300]}; print("ERR", name, str(e)[:300])
base = "views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained,subscribersLost,likes,comments,shares"
q("total", metrics=base)
q("dia", dimensions="day", metrics="views,subscribersGained,subscribersLost,estimatedMinutesWatched", sort="day")
q("tipo", dimensions="creatorContentType", metrics=base)
q("por_video", dimensions="video", metrics=base, sort="-views", maxResults=50, start="2025-01-01")
q("engaged", dimensions="video", metrics="views,engagedViews", sort="-views", maxResults=50, start="2025-01-01")
q("ctr", dimensions="video", metrics="videoThumbnailImpressions,videoThumbnailImpressionsClickRate", sort="-videoThumbnailImpressions", maxResults=50, start="2025-01-01")
q("trafico", dimensions="insightTrafficSourceType", metrics="views,estimatedMinutesWatched", sort="-views")
q("trafico_tipo", dimensions="insightTrafficSourceType,creatorContentType", metrics="views", sort="-views")
q("pais", dimensions="country", metrics="views,averageViewPercentage", sort="-views", maxResults=10)
q("subs_video", dimensions="video", metrics="subscribersGained", sort="-subscribersGained", maxResults=25, start="2025-01-01")
json.dump(out, open(OUT+"/analytics.json","w"), ensure_ascii=False, indent=1)
