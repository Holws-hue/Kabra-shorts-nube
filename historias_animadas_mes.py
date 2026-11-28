#!/usr/bin/env python3
"""Crea 8 historias animadas VERTICALES con voz neural obligatoria.
Usa fotos publicitarias del gameplay REAL y movimiento Ken Burns; no inventa clips.
"""
from __future__ import annotations
import argparse,asyncio,random,subprocess
from pathlib import Path
from PIL import Image
from datetime import datetime

ROOT=Path(__file__).resolve().parent
VOICE=("es-AR-TomasNeural","es-AR-ElenaNeural")
DIALOG=[
    "¿Tu guild está lista para el castillo? Reuní a tus amigos en Kabra Online. Jugá gratis en mukabra punto com.",
    "¿Sos fanático del pvp? Prepará tu personaje en Kabra Online. MU temporada seis te espera en mukabra punto com.",
    "Una nueva aventura empieza desde el primer nivel. Viví la experiencia por mil en Kabra Online. Entrá a mukabra punto com.",
    "En Kabra Online te esperan eventos y grandes desafíos. Invitá a tus amigos. Visitá mukabra punto com.",
    "¿Hace cuánto no jugás MU Online? Volvé a la aventura en Kabra. Empezá gratis en mukabra punto com.",
    "Cada recompensa te acerca a un nuevo desafío. Mejorá tu equipo en Kabra Online. Entrá en mukabra punto com.",
    "MU Season seis, episodio tres. Explorá mapas, conocé jugadores y seguí avanzando. Te esperamos en mukabra punto com.",
    "No hay aventura mejor que la compartida. Formá tu guild en Kabra Online. Sumate desde mukabra punto com.",
]
END=[
    "Compartilo con un amigo que jugaba MU.",
    "¿Qué clase elegirías para empezar?",
    "Una nueva historia te espera.",
    "Tu próxima aventura empieza hoy.",
]
def cmd(args):
    p=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    if p.returncode:
        raise RuntimeError("FFmpeg: "+"\n".join(p.stderr.splitlines()[-10:]))
    return p.stdout.strip()
def probe(path):
    import json
    o=json.loads(cmd(["ffprobe","-v","error","-show_entries",
       "format=duration:stream=codec_type","-of","json",str(path)]))
    duration=float(o.get("format",{}).get("duration") or 0)
    streams=[s.get("codec_type") for s in o.get("streams",[])]
    return duration,"video" in streams,"audio" in streams
async def speak(message,voice,out):
    import edge_tts
    await edge_tts.Communicate(message,voice=voice,rate="+12%").save(str(out))
def one(month,index,root):
    number=index+1
    stem=f"KABRA_{month}_{number:02d}"
    poster=root/(stem+"_STORY.jpg")
    if not poster.is_file():
        raise RuntimeError("No existe foto de historia: "+str(poster))
    rng=random.Random(int(month)*2129+index*11)
    text=DIALOG[index]+" "+rng.choice(END)
    # Narración de ambos géneros, alternada 4+4. Fallar si no hay voz.
    speech=root/(stem+"_VOZ.mp3")
    voice=VOICE[index%2]
    asyncio.run(speak(text,voice,speech))
    if not speech.exists() or speech.stat().st_size<6000:
        raise RuntimeError("Voz faltante; NO crear video mudo: "+stem)
    voice_duration,_,audio_ok=probe(speech)
    if not audio_ok:
        raise RuntimeError("Audio no válido: "+str(speech))
    length=max(10.0,voice_duration+0.75)
    if length>20:
        raise RuntimeError("Locucion demasiado larga para Story: "+str(length))
    dest=root/(stem+"_ANIMADA.mp4")
    # Zoom progresivo sobre la imagen con voz; mantiene full-vertical 720x1280.
    vf=("scale=800:1423,zoompan="
        "z='min(zoom+0.00053,1.075)':"
        "x='iw/2-(iw/zoom/2)':"
        "y='ih/2-(ih/zoom/2)':"
        "d=1:s=720x1280:fps=24,format=yuv420p")
    cmd(["ffmpeg","-nostdin","-hide_banner","-loglevel","error","-y",
         "-loop","1","-framerate","24","-i",str(poster),"-i",str(speech),
         "-vf",vf,"-af","apad","-t",f"{length:.2f}",
         "-c:v","libx264","-preset","veryfast","-crf","23",
         "-r","24","-pix_fmt","yuv420p",
         "-c:a","aac","-b:a","160k","-movflags","+faststart",str(dest)])
    duration,video_ok,audio_ok=probe(dest)
    if not video_ok or not audio_ok or duration<8:
        dest.unlink(missing_ok=True)
        raise RuntimeError("Historia no validada: "+str(dest))
    (root/(stem+"_DIALOGO.txt")).write_text(text+"\n",encoding="utf-8")
    print("STORY ANIMADA OK",dest.name,"voz",voice,"duracion",round(duration,1),flush=True)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--month",default=datetime.now().strftime("%Y%m"))
    args=ap.parse_args()
    root=ROOT/"03_PUBLICIDAD_MENSUAL"/args.month
    for index in range(8):
        one(args.month,index,root)
    assert len(list(root.glob("*_ANIMADA.mp4")))==8
    print("OCHO HISTORIAS CON ANIMACION Y VOZ CORRECTAS",flush=True)

if __name__=="__main__":
    main()
