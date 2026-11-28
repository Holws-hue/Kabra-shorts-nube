#!/usr/bin/env python3
"""Subida a YouTube con OAuth propio. NO usa la sesion ni credenciales de vidIQ."""
from __future__ import annotations
import json, os
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

ROOT = Path(__file__).resolve().parent
CHANNEL = "UCVVL-jaERxc8YidEBwP9B3A"  # YouTube @mukabra
SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly",
]

def main():
    if os.environ.get("KABRA_PUBLICAR") != "SI":
        raise SystemExit("Bloqueada la subida: KABRA_PUBLICAR no esta autorizado.")
    keys = ("YOUTUBE_CLIENT_ID", "YOUTUBE_CLIENT_SECRET", "YOUTUBE_REFRESH_TOKEN")
    missing = [k for k in keys if not os.environ.get(k)]
    if missing:
        raise SystemExit("Faltan GitHub Secrets: " + ", ".join(missing))

    date_key = datetime.now(ZoneInfo("America/Argentina/Buenos_Aires")).strftime("%Y-%m-%d")
    marker = ROOT / "publicaciones" / (date_key + ".txt")
    if marker.exists():
        raise SystemExit("El dia " + date_key + " ya tiene un Short marcado como publicado.")
    outputs = sorted((ROOT / "02_SHORTS_LISTOS").glob("KABRA_SHORT_*.mp4"))
    if not outputs or not outputs[-1].stat().st_size:
        raise SystemExit("No hay un MP4 para subir. Ejecuta primero crear_short.py")
    creds = Credentials(
        token=None,
        refresh_token=os.environ["YOUTUBE_REFRESH_TOKEN"],
        token_uri="https://oauth2.googleapis.com/token",
        client_id=os.environ["YOUTUBE_CLIENT_ID"],
        client_secret=os.environ["YOUTUBE_CLIENT_SECRET"],
        scopes=SCOPES,
    )
    creds.refresh(Request())
    api = build("youtube", "v3", credentials=creds, cache_discovery=False)
    account_channels = api.channels().list(part="id", mine=True).execute().get("items", [])
    if CHANNEL not in [c.get("id") for c in account_channels]:
        raise SystemExit("Autorizacion incorrecta: el canal autenticado no es @mukabra. NO se subio nada.")

    date_label = datetime.now(ZoneInfo("America/Argentina/Buenos_Aires")).strftime("%d/%m/%Y")
    metadata = {
        "snippet": {
            "title": "KABRA ONLINE | MU Season 6 EP3 | PVP, eventos y Castle Siege #Shorts",
            "description": (
                "KABRA ONLINE - gameplay REAL del servidor. " + date_label + "\n\n"
                "PvP, gremios, Castle Siege, jefes y eventos.\n"
                "MU Online Season 6 Episodio 3 - EXP x1000\n\n"
                "JUGA GRATIS: https://mukabra.com\n\n"
                "#MUOnline #KabraOnline #MMORPG #Shorts #MUSeason6"
            ),
            "tags": ["MU Online", "KABRA ONLINE", "MMORPG", "MU S6", "PvP", "Castle Siege"],
            "categoryId": "20",
            "defaultLanguage": "es"
        },
        "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False}
    }
    media = MediaFileUpload(str(outputs[-1]), mimetype="video/mp4",
                            resumable=True, chunksize=8 * 1024 * 1024)
    request = api.videos().insert(part="snippet,status", body=metadata, media_body=media)
    response = None
    while response is None:
        progress, response = request.next_chunk()
        if progress:
            print("Progreso de subida:", round(progress.progress()*100), "%")
    vid = response.get("id")
    if not vid:
        raise SystemExit("YouTube no devolvio un ID de video.")
    privacy = response.get("status", {}).get("privacyStatus", "desconocido")
    url = "https://www.youtube.com/watch?v=" + vid
    print("ENVIADO A YOUTUBE:", url)
    print("Privacidad reportada:", privacy)
    if privacy != "public":
        print("IMPORTANTE: YouTube no confirmo que sea publico; revisar restricciones API/OAuth.")
    marker.parent.mkdir(exist_ok=True)
    marker.write_text("video_id=" + vid + "\nurl=" + url + "\nprivacidad=" + privacy + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
