"""Inspecciona frames y streams; muestra origen de cualquier pantalla negra."""
from __future__ import annotations
import json, subprocess, io, traceback
from pathlib import Path
from PIL import Image, ImageStat
ROOT=Path(__file__).resolve().parent
TARGET=ROOT/".prueba"/"analisis"/"reporte.md"
def run(cmd):
    p=subprocess.run(cmd,capture_output=True,text=True)
    return p.returncode,p.stdout,p.stderr
def check(path):
    result=["\n### "+str(path.relative_to(ROOT))]
    status,info,err=run(["ffprobe","-v","error","-show_format","-show_streams","-of","json",str(path)])
    if status: return result+["**Error FFprobe**: "+err[-400:]]
    data=json.loads(info)
    duration=float(data["format"].get("duration",0))
    result.extend([f"- Peso: {path.stat().st_size/1024/1024:.1f} MiB",f"- Duracion: {duration:.1f} segundos"])
    for st in data.get("streams",[]):
        result.append(f"- Stream: {st.get('codec_type')} {st.get('codec_name')} {st.get('width','')}x{st.get('height','')} fps={st.get('avg_frame_rate','')}")
    v=[s for s in data.get("streams",[]) if s.get("codec_type")=="video"]
    if not v: return result+["- ERROR: NO VIDEO"]
    levels=[]
    for pct in [0.03,0.15,0.3,0.5,0.7,0.9]:
        t=max(0, min(max(0,duration-1),duration*pct))
        command=["ffmpeg","-nostdin","-v","error","-ss",str(t),"-i",str(path),"-frames:v","1",
                  "-vf","scale=180:100","-f","image2pipe","-vcodec","png","pipe:1"]
        proc=subprocess.run(command,capture_output=True)
        try:
            img=Image.open(io.BytesIO(proc.stdout)).convert("L")
            stat=ImageStat.Stat(img);mean=stat.mean[0];sd=stat.stddev[0]
            levels.append((round(t,1),round(mean,1),round(sd,1)))
        except Exception as e:
            levels.append((round(t,1),"ERROR",str(e)[:70]))
    result.append(f"- Muestras de brillo y contraste por segundo: {levels}")
    if levels and all(isinstance(b,(int,float)) and b<13 for _,b,_ in levels):
        result.append("- ALERTA: VIDEO OSCURO/NEGRO EN TODAS LAS MUESTRAS.")
    return result
lines=["# Diagnostico KABRA de videos cargados y Short anterior",""]
resources=ROOT/".prueba"/"analisis"/"recursos.txt"
if resources.exists():lines.extend(["## Assets que subiste", resources.read_text()])
for folder in ["originales","salida"]:
    lines.append("## "+folder)
    vids=list((ROOT/folder).glob("*.mp4"))
    lines.append(f"- Total de MP4: {len(vids)}")
    for v in vids:
        try: lines.extend(check(v))
        except Exception as e: lines.append("ERROR "+repr(e)+" "+traceback.format_exc()[-200:])
TARGET.parent.mkdir(parents=True,exist_ok=True)
TARGET.write_text("\n".join(lines)+"\n",encoding="utf-8")
print(TARGET.read_text())
