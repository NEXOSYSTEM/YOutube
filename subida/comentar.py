"""Publica el comentario de créditos de cada vídeo YA publicado (la API no deja comentar en vídeos privados/programados).

Recorre videos/*/publicacion.json: si la hora de publicación ya pasó y aún no tiene «comentario», publica
comentario-creditos.txt como comentario del canal, con una pregunta para comentar. En los Shorts pone delante el enlace al largo
de publicacion.json["largo"] (o, si no hay, al largo del mismo día). Guarda el id del comentario en publicacion.json.
OJO: la API de YouTube NO permite fijar comentarios: hay que fijarlo a mano en Studio o en la app (2 toques).

Uso: subida/.venv/bin/python subida/comentar.py [--prueba]
"""
import datetime as dt, json, sys
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
from subir import credenciales, log
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

BASE = Path(__file__).resolve().parent.parent
MADRID = ZoneInfo("Europe/Madrid")
DESDE = "2026-11-18"  # 29-nov: la API mostró que ningún vídeo tenía el comentario del canal


def texto(c, pub):
    """Comentario del canal: pregunta para comentar + enlace al largo (Shorts) + créditos."""
    t = (c / "comentario-creditos.txt").read_text(encoding="utf-8").strip()
    cab = "¿Lo sabías? Comenta «No puede ser» o «Ya lo sabía» 👇"
    if pub.get("tipo") == "short":
        largo = None
        if pub.get("largo"):  # carpeta del largo relacionado (puesta en publicacion.json)
            f = BASE / "videos" / pub["largo"] / "publicacion.json"
            largo = json.loads(f.read_text()) if f.exists() else None
        else:
            for f in BASE.glob(f"videos/{c.name[:10]}-largo-*/publicacion.json"):
                largo = json.loads(f.read_text()); break
        if largo:
            ahora = dt.datetime.now(MADRID).strftime("%Y-%m-%d %H:%M")
            if largo["publica"] > ahora:
                return None  # el largo aún no es público: se comenta en la siguiente pasada
            cab += f"\n\n{pub.get('largo_texto', '▶️ Vídeo completo:')} {largo['titulo']}\n{largo['url']}"
    return f"{cab}\n\n{t}"


def trozos(t, maximo=8000):
    """Parte el texto por líneas en trozos que YouTube acepta (límite real ≈10.000 caracteres)."""
    out, cur = [], ""
    for linea in t.split("\n"):
        if cur and len(cur) + len(linea) + 1 > maximo:
            out.append(cur.rstrip()); cur = ""
        cur += linea + "\n"
    out.append(cur.rstrip())
    return out


def main():
    prueba = "--prueba" in sys.argv
    ahora = dt.datetime.now(MADRID)
    yt = None
    for p in sorted(BASE.glob("videos/*/publicacion.json")):
        pub = json.loads(p.read_text())
        if pub["publica"] < DESDE or pub.get("comentario") or not (p.parent / "comentario-creditos.txt").exists():
            continue
        cuando = dt.datetime.strptime(pub["publica"], "%Y-%m-%d %H:%M").replace(tzinfo=MADRID)
        if cuando > ahora:
            continue
        t = texto(p.parent, pub)
        if t is None:
            continue
        if prueba:
            print(f"[prueba] {p.parent.name}: {t[:120]!r}…"); continue
        yt = yt or build("youtube", "v3", credentials=credenciales())
        ch = yt.channels().list(part="id", mine=True).execute()["items"][0]["id"]
        try:
            partes = trozos(t)
            r = yt.commentThreads().insert(part="snippet", body={"snippet": {"channelId": ch, "videoId": pub["id"],
                                           "topLevelComment": {"snippet": {"textOriginal": partes[0]}}}}).execute()
            for resto in partes[1:]:  # créditos que no caben: como respuestas al propio comentario
                yt.comments().insert(part="snippet", body={"snippet": {"parentId": r["id"], "textOriginal": resto}}).execute()
        except HttpError as e:
            log(f"Comentario NO publicado en {pub['url']} ({e.resp.status})"); continue
        pub["comentario"] = r["id"]
        p.write_text(json.dumps(pub, ensure_ascii=False, indent=1))
        log(f"Comentario de créditos publicado en {pub['url']} (falta fijarlo a mano)")


if __name__ == "__main__":
    main()
