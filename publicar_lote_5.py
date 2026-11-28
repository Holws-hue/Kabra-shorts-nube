#!/usr/bin/env python3
"""Carga hasta cinco Shorts KABRA a la cuenta correcta de YouTube.
SOLO se ejecuta con KABRA_PUBLICAR=SI, credenciales OAuth propias y activacion de Actions.
Programa a las 12, 15:30, 18:30, 20:30 y 22:30 de Argentina."""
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
    planned=[(12,0),(15,30),(18,30),(20,30),(22,30)]
    now=datetime.now(ZONE)
    # Lotes completos: si la ejecucion llega tarde, los 5 salen manana.
    first_release=datetime.combine(day,time(*planned[0]),tzinfo=ZONE)
    batch_day=day if first_release>now+timedelta(minutes=45) else day+timedelta(days=1)
    print("Día programado de los cinco Shorts:",batch_day,flush=True)
    for index,video in enumerate(files):
        slot=index+1
        meta_path=ROOT/"02_SHORTS_LISTOS"/"diarios"/f"METADATOS_{daycode}_{slot:02d}.json"
        if not meta_path.exists():
            raise SystemExit("No se publica sin metadatos: "+str(meta_path))
        meta=json.loads(meta_path.read_text(encoding="utf-8"))
        title=meta["title"];desc=meta["description"]
        when=datetime.combine(batch_day,time(*planned[index]),tzinfo=ZONE)
        # Prevenir dos publicaciones en el mismo horario si se ejecuta dos veces.
        target_day=when.strftime("%Y%m%d")
        marker=ROOT/"publicaciones"/(target_day+"_auto_"+str(slot)+".txt")
        if marker.exists():
            print("Ya subido/programado para",when.isoformat(),"omitiendo",video.name)
            continue
        print("Publicando slot",slot,"voz",meta["voz"],"tema",meta["tema"],
              "programado a",when.isoformat(),flush=True)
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
