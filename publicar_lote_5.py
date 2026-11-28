#!/usr/bin/env python3
"""Carga hasta cinco Shorts KABRA a la cuenta correcta de YouTube.
SOLO se ejecuta con KABRA_PUBLICAR=SI, credenciales OAuth propias y activacion de Actions.
Publica de manera programada para 11, 13, 15, 17 y 19 h ARG."""
import os, json, sys
from pathlib import Path
from datetime import datetime, time, timedelta
from zoneinfo import ZoneInfo
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

ROOT=Path(__file__).resolve().parent
CHANNEL="UCVVL-jaERxc8YidEBwP9B3A"
ZONE=ZoneInfo("America/Argentina/Buenos_Aires")
SCOPES=["https://www.googleapis.com/auth/youtube.upload","https://www.googleapis.com/auth/youtube.readonly"]

def main():
    if os.environ.get("KABRA_PUBLICAR")!="SI":
        print("MODO PRUEBA: la publicacion automatica esta desactivada.");return
    needed=["YOUTUBE_CLIENT_ID","YOUTUBE_CLIENT_SECRET","YOUTUBE_REFRESH_TOKEN"]
    missing=[name for name in needed if not os.environ.get(name)]
    if missing: raise SystemExit("No se publico nada. Faltan secretos OAuth: "+", ".join(missing))
    day=datetime.now(ZONE).date()
    daycode=day.strftime("%Y%m%d")
    files=sorted((ROOT/"02_SHORTS_LISTOS"/"diarios").glob("KABRA_AUTO_"+daycode+"_*.mp4"))
    if len(files)!=5: raise SystemExit("No se publica lote incompleto: se encontraron "+str(len(files))+" MP4")
    creds=Credentials(token=None,refresh_token=os.environ["YOUTUBE_REFRESH_TOKEN"],
       token_uri="https://oauth2.googleapis.com/token",
       client_id=os.environ["YOUTUBE_CLIENT_ID"],
       client_secret=os.environ["YOUTUBE_CLIENT_SECRET"],scopes=SCOPES)
    creds.refresh(Request())
    youtube=build("youtube","v3",credentials=creds,cache_discovery=False)
    channels=youtube.channels().list(part="id",mine=True).execute().get("items",[])
    if CHANNEL not in [ch.get("id") for ch in channels]:
        raise SystemExit("OAuth no pertenece a @mukabra. No se publicara ningun video.")
    topics=["CASTLE SIEGE","PVP Y GUILDS","EXP X1000","EVENTOS Y BOSSES","SUMATE A KABRA"]
    planned=[11,13,15,17,19]
    now=datetime.now(ZONE)
    for index,video in enumerate(files):
        slot=index+1
        marker=ROOT/"publicaciones"/(daycode+"_auto_"+str(slot)+".txt")
        if marker.exists():
            print("Ya entregado, omitiendo",video.name);continue
        when=datetime.combine(day,time(planned[index],0),tzinfo=ZONE)
        if when<=now+timedelta(minutes=15):
            when=when+timedelta(days=1)
        title="KABRA ONLINE | "+topics[index]+" | MU S6 EP3 #Shorts"
        desc=("KABRA ONLINE - MU ONLINE Season 6 Episodio 3.\n"
            "Gameplay real, narracion argentina y marcos personalizados.\n"
            "EXP x1000 | PvP | Guilds | Eventos | Castle Siege.\n"
            "JUGA GRATIS: https://mukabra.com\n"
            "#MUOnline #KabraOnline #MUOnlineArgentina #Shorts")
        # La API de YouTube solo programa videos PUBLICOS desde un estado privado.
        body={"snippet":{"title":title,"description":desc,"tags":["MU Online","KABRA ONLINE","PvP","Castle Siege","MMORPG"],"categoryId":"20","defaultLanguage":"es"},
              "status":{"privacyStatus":"private","publishAt":when.isoformat(),"selfDeclaredMadeForKids":False}}
        request=youtube.videos().insert(part="snippet,status",body=body,
              media_body=MediaFileUpload(str(video),mimetype="video/mp4",resumable=True,chunksize=8*1024*1024))
        response=None
        while response is None:
            progress,response=request.next_chunk()
            if progress: print("Video",slot,"progreso",round(progress.progress()*100),"%",flush=True)
        if not response or not response.get("id"): raise RuntimeError("YouTube no devolvio ID en video "+str(slot))
        vid=response["id"]
        marker.parent.mkdir(exist_ok=True)
        marker.write_text("video_id="+vid+"\nurl=https://www.youtube.com/watch?v="+vid+
            "\nprogramado_hora_arg="+when.isoformat()+"\n",encoding="utf-8")
        print("Video",slot,"creado en YouTube:",vid,"programado",when.isoformat(),flush=True)
    print("Programacion completada. Si Google restringe la aplicacion, puede quedar en PRIVADO.")

if __name__=="__main__":
    try: main()
    except Exception as e: print("ERROR PUBLICACION LOTE:",str(e),file=sys.stderr);sys.exit(1)
