"""Compara dos semanas del canal con Data + Analytics API. Uso: .venv/bin/python semanal.py"""
import sys, json
sys.path.insert(0, "/Users/luis/Desktop/Youtube/Alucinateconelmundo/subida")
from subir import credenciales
from googleapiclient.discovery import build
c = credenciales()
ya = build("youtubeAnalytics","v2",credentials=c,cache_discovery=False)
yt = build("youtube","v3",credentials=c,cache_discovery=False)
OUT = "/Users/luis/Desktop/Youtube/Alucinateconelmundo/informes/2026-12-14-semanal/datos.json"
W = {"anterior":("2026-11-30","2026-12-06"), "actual":("2026-12-07","2026-12-13")}
base = "views,engagedViews,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained,subscribersLost,likes,comments,shares"
out = {}
def q(name, s, e, **kw):
    try:
        r = ya.reports().query(ids="channel==MINE", startDate=s, endDate=e, **kw).execute()
        out[name] = {"cols":[h["name"] for h in r["columnHeaders"]], "rows":r.get("rows",[])}
    except Exception as ex:
        out[name] = {"error": str(ex)[:300]}
    print(name, out[name].get("error") or len(out[name]["rows"]))
for k,(s,e) in W.items():
    q(k+"_total", s, e, metrics=base)
    q(k+"_dia", s, e, dimensions="day", metrics="views,engagedViews,subscribersGained,subscribersLost,estimatedMinutesWatched", sort="day")
    q(k+"_tipo", s, e, dimensions="creatorContentType", metrics=base)
    q(k+"_video", s, e, dimensions="video", metrics=base, sort="-views", maxResults=50)
    q(k+"_trafico", s, e, dimensions="insightTrafficSourceType", metrics="views,estimatedMinutesWatched", sort="-views")
    q(k+"_pais", s, e, dimensions="country", metrics="views,averageViewPercentage", sort="-views", maxResults=10)
    q(k+"_ctr", s, e, dimensions="video", metrics="videoThumbnailImpressions,videoThumbnailImpressionsClickRate", sort="-videoThumbnailImpressions", maxResults=50)
# vídeos de los últimos 21 días con stats acumuladas
ch = yt.channels().list(part="contentDetails,statistics", mine=True).execute()["items"][0]
out["canal"] = ch["statistics"]
up = ch["contentDetails"]["relatedPlaylists"]["uploads"]
ids=[]; tok=None
while len(ids)<60:
    r = yt.playlistItems().list(part="contentDetails", playlistId=up, maxResults=50, pageToken=tok).execute()
    ids += [i["contentDetails"]["videoId"] for i in r["items"]]; tok=r.get("nextPageToken")
    if not tok: break
vids=[]
for i in range(0,len(ids),50):
    r = yt.videos().list(part="snippet,statistics,contentDetails,status", id=",".join(ids[i:i+50])).execute()
    for v in r["items"]:
        vids.append({"id":v["id"],"titulo":v["snippet"]["title"],"pub":v["snippet"]["publishedAt"],"estado":v["status"]["privacyStatus"],"programado":v["status"].get("publishAt"),"dur":v["contentDetails"]["duration"],**v["statistics"]})
out["videos"]=vids
# retención de los vídeos publicados desde el 30-nov
rec=[v for v in vids if v["pub"]>="2026-11-29" and v["estado"]=="public"]
for v in rec:
    try:
        r = ya.reports().query(ids="channel==MINE", startDate="2026-11-29", endDate="2026-12-13", dimensions="elapsedVideoTimeRatio", metrics="audienceWatchRatio", filters="video=="+v["id"]).execute()
        out.setdefault("retencion",{})[v["id"]] = r.get("rows",[])
    except Exception as ex:
        out.setdefault("retencion",{})[v["id"]] = str(ex)[:200]
    try:
        r = ya.reports().query(ids="channel==MINE", startDate="2026-11-29", endDate="2026-12-13", metrics=base, filters="video=="+v["id"]).execute()
        out.setdefault("acum",{})[v["id"]] = dict(zip([h["name"] for h in r["columnHeaders"]], (r.get("rows") or [[]])[0]))
    except Exception as ex:
        out.setdefault("acum",{})[v["id"]] = str(ex)[:200]
json.dump(out, open(OUT,"w"), ensure_ascii=False, indent=1)
print("ok", len(vids))
