"""Responde, como el canal, a los comentarios aprobados por Luis (29-nov-2026). Uso: subida/.venv/bin/python subida/responder.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from subir import credenciales
from googleapiclient.discovery import build

RESPUESTAS = {
    "UgxZKi9kUWbrYNRBYI54AaABAg": "¡Pues sí! Los relojes de los satélites se adelantan unos 38 microsegundos al día por la relatividad, y sin corregirlo el GPS se desviaría unos 10 km diarios 🛰️",
    "UgxyQMAlRyMkxATLx3Z4AaABAg": "¡Gracias por ser el primero! ❤️ ¿Lo sabías o te ha sorprendido?",
    "UgzChB3qducd_-XGUsh4AaABAg": "¡Y se esconde bajo la arena de la orilla! Si te pica: agua caliente sin quemarte y al médico 🩺",
}
yt = build("youtube", "v3", credentials=credenciales(), cache_discovery=False)
for parent, texto in RESPUESTAS.items():
    r = yt.comments().insert(part="snippet", body={"snippet": {"parentId": parent, "textOriginal": texto}}).execute()
    print("Respondido:", parent, "→", r["id"])
