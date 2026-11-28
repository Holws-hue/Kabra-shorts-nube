#!/usr/bin/env python3
"""KABRA SHORTS V2: clips visibles de todas las grabaciones + TTS neural español."""
from __future__ import annotations
import asyncio, io, json, math, os, re, shutil, subprocess, sys, tempfile
from datetime import datetime
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageStat, ImageChops

ROOT = Path(__file__).resolve().parent
VIDEOS = ROOT / "01_VIDEOS_DEL_JUEGO"
OUT = ROOT / "02_SHORTS_LISTOS"
W, H = 720, 1280
EXTS = {".mp4", ".mkv", ".mov", ".avi", ".webm", ".m4v"}
FFMPEG, FFPROBE = shutil.which("ffmpeg"), shutil.which("ffprobe")
TEXTOS = [
    "¿Buscás un Mu Online donde las batallas se sientan de verdad? En Kabra Online te esperan eventos, jefes y guerras entre gremios. Temporada seis, episodio tres, experiencia por mil. Prepará tu personaje y sumate hoy. Entrá en mukabra punto com.",
    "El castillo espera a su próximo dueño. En Kabra Online, cada combate cuenta. Reuní a tus amigos, mejorá tu equipo y dominá el PvP. Mu Online, temporada seis, experiencia por mil. Tu próxima aventura empieza en mukabra punto com.",
    "¿Te acordás de las mejores noches jugando Mu? Volvé a vivir esa emoción. Kabra Online tiene eventos, desafíos, gremios y batallas por el castillo. Una comunidad para jugar y competir. Entrá gratis en mukabra punto com.",
    "No mires la batalla desde afuera. Convertite en parte de Kabra Online. Entrená tu personaje, explorá los mapas y peleá junto a tu gremio. Temporada seis, episodio tres. ¿Estás listo? Te esperamos en mukabra punto com.",
    "Cada héroe empieza con un primer paso. En Kabra Online podés vivir tu propia historia: subir de nivel, enfrentar jefes y competir en PvP. Juntá a tus amigos y conocé el servidor. Encontranos en mukabra punto com.",
    "Si lo tuyo es el Mu clásico, mirá esto. Kabra Online combina leveleo, eventos, combates y Castle Siege. Entrás, armás tu personaje y empezás a competir. La aventura está esperándote en mukabra punto com.",
]

def run(args, binary=False):
    p = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode:
        raise RuntimeError("FFmpeg/error: " + "\n".join(p.stderr.decode("utf-8","replace").splitlines()[-14:]))
    return p.stdout if binary else p.stdout.decode("utf-8","replace")

def media_info(path):
    data=json.loads(run([FFPROBE,"-v","error","-show_entries",
        "format=duration:stream=codec_type,codec_name,width,height", "-of","json",str(path)]))
    duration=float(data.get("format",{}).get("duration") or 0)
    return duration,any(s.get("codec_type")=="video" for s in data.get("streams",[])),any(s.get("codec_type")=="audio" for s in data.get("streams",[]))

def frame(src, sec):
    b=run([FFMPEG,"-nostdin","-hide_banner","-loglevel","error",
        "-ss",str(max(0,sec)),"-i",str(src),"-vf","scale=200:-2",
        "-frames:v","1","-f","image2pipe","-vcodec","mjpeg","pipe:1"],binary=True)
    if not b: raise RuntimeError("No se pudo decodificar fotograma: "+str(src))
    return Image.open(io.BytesIO(b)).convert("RGB")

def quality(im):
    st=ImageStat.Stat(im.convert("L"))
    return st.mean[0],st.stddev[0],st.mean[0]+2*st.stddev[0]

def choices(src, duration, seconds, variant):
    """Elige ventanas visibles y con movimiento, no solo las mas luminosas."""
    if duration <= seconds + .15:
        return []
    maximum = max(0., duration - seconds - .18)
    count = min(44, max(7, int(maximum/2.8)))
    scores = []
    for i in range(count):
        start = maximum * (i+.25) / count
        try:
            im1=frame(src,start+.75)
            im2=frame(src,start+seconds*.75)
            mean,sd,quality_score=quality(im1)
            motion=ImageStat.Stat(ImageChops.difference(im1.convert("L"),im2.convert("L"))).mean[0]
            if mean>=13 or sd>=12:
                final_score = quality_score + min(motion,70)*1.6
                scores.append((round(final_score,2), round(start,2), round(mean,1), round(sd,1)))
        except Exception as e:
            print("Sin frame:",src.name,round(start,1),str(e)[:60],flush=True)
    # Variar tomas entre videos: conservamos 80% de las buenas, no solo las 5 mejores.
    scores.sort(reverse=True)
    top=scores[:max(6,math.ceil(len(scores)*.8))]
    if not top:
        return []
    shift=(variant*7)%len(top)
    return top[shift:]+top[:shift]


def cached_choices(src, duration, seconds, variant):
    """Cachea analisis de imagen por archivo para reutilizarlo en los 5 Shorts."""
    cache_path=VIDEOS/".kabra_analisis.json"
    key=f"{src.name}|{src.stat().st_size}|{duration:.2f}|{seconds}"
    try:
        cache=json.loads(cache_path.read_text(encoding="utf-8")) if cache_path.exists() else {}
    except Exception:
        cache={}
    base=cache.get(key)
    if not base:
        base=choices(src,duration,seconds,0)
        cache[key]=base
        try:
            cache_path.write_text(json.dumps(cache,ensure_ascii=False),encoding="utf-8")
        except Exception:
            pass
    if not base:
        return []
    shift=(variant*7)%len(base)
    return base[shift:]+base[:shift]

def font(size):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
              "C:/Windows/Fonts/arialbd.ttf"]:
        if Path(p).exists(): return ImageFont.truetype(p,size)
    return ImageFont.load_default()

def center(d, msg, y, size, fill):
    while size>18:
        f=font(size)
        box=d.textbbox((0,0),msg,font=f,stroke_width=2)
        if box[2]-box[0]<650: break
        size-=2
    d.text((W/2,y),msg,anchor="mm",font=f,fill=fill,stroke_width=2,stroke_fill=(0,0,0,255))

def overlay(path,scene,web):
    img=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(img,"RGBA")
    gold=(244,197,72,255);white=(250,250,251,255)
    d.rounded_rectangle((28,44,692,215),radius=22,fill=(3,4,8,224),outline=gold,width=3)
    d.rounded_rectangle((65,58,655,98),radius=9,fill=(171,21,39,252))
    center(d,"KABRA ONLINE",78,27,white)
    center(d,scene["titulo"],152,54,gold)
    d.rounded_rectangle((29,897,690,989),radius=16,fill=(5,5,11,226),outline=(201,35,46,255),width=3)
    center(d,scene["subtitulo"],942,34,white)
    d.rounded_rectangle((45,1005,677,1090),radius=17,fill=(160,20,34,238),outline=gold,width=3)
    center(d,web,1046,55,gold)
    center(d,"MU S6 EP3 • JUGÁ GRATIS",1132,27,white)
    img.save(path)

def render(src,start,seconds,audio,over,dest,position=0,caption=None):
    """Gameplay real con marco, rotulos de historia y animacion de entrada/salida."""
    vertical=["(H-h)/2-55","(H-h)/2","(H-h)/2+55"][position%3]
    move=(position%4)
    xexpr=f"(W-w)/2+{4+move*2}*sin(t*0.55)"
    vf=("[0:v]split=2[b0][f0];"
        "[b0]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,boxblur=18:2,eq=brightness=-0.08[bg];"
        "[f0]scale=696:840:force_original_aspect_ratio=decrease,format=yuva420p[fg];"
        f"[bg][fg]overlay={xexpr}:{vertical}:format=auto[base];")
    if caption:
        vf+=("[base][1:v]overlay=0:0:format=auto[full];"
             "[2:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,"
             f"fade=t=out:st={max(0,seconds-0.5)}:d=0.45:alpha=1[cap];"
             "[full][cap]overlay=0:0:format=auto,format=yuv420p[v]")
    else:
        vf+="[base][1:v]overlay=0:0:format=auto,format=yuv420p[v]"
    args=[FFMPEG,"-nostdin","-hide_banner","-loglevel","error","-y",
          "-ss",str(start),"-i",str(src),"-loop","1","-i",str(over)]
    if caption:
        args+=["-loop","1","-i",str(caption)]
    if not audio:
        args+=["-f","lavfi","-i","anullsrc=r=44100:cl=stereo"]
    source_audio=f"{3 if caption else 2}:a:0" if not audio else "0:a:0"
    args+=["-filter_complex",vf,"-map","[v]","-map",source_audio,
           "-t",str(seconds),"-r","30","-c:v","libx264","-preset","veryfast","-crf","21",
           "-pix_fmt","yuv420p","-c:a","aac","-ar","44100","-ac","2","-b:a","128k",
           "-movflags","+faststart",str(dest)]
    run(args)

def narration(text,path,voice):
    # Historias conversadas: HOMBRE y MUJER hablan realmente con voces distintas.
    turnos=[re.fullmatch(r"(HOMBRE|MUJER):\s*(.+)",line.strip())
            for line in text.splitlines() if line.strip()]
    if len(turnos)>=2 and all(t is not None for t in turnos):
        try:
            import edge_tts
            with tempfile.TemporaryDirectory(prefix="kabra_duo_") as sub:
                d=Path(sub);audios=[]
                async def synth():
                    for i,t in enumerate(turnos):
                        personaje,frase=t.groups()
                        voz="es-AR-TomasNeural" if personaje=="HOMBRE" else "es-AR-ElenaNeural"
                        file=d/f"voz_{i:02d}.mp3"
                        await edge_tts.Communicate(text=frase,voice=voz,rate=os.environ.get("KABRA_VOZ_RITMO","+10%"),pitch=("-2Hz" if personaje=="HOMBRE" else "+2Hz")).save(str(file))
                        if not file.is_file() or file.stat().st_size<2000:
                            raise RuntimeError("Falta un turno de voz")
                        audios.append(file)
                asyncio.run(synth())
                playlist=d/"turnos.txt"
                playlist.write_text("".join("file '"+p.as_posix()+"'\n" for p in audios),encoding="utf-8")
                run([FFMPEG,"-nostdin","-hide_banner","-loglevel","error","-y",
                     "-f","concat","-safe","0","-i",str(playlist),
                     "-c:a","libmp3lame","-q:a","4","-ar","44100",str(path)])
            if not path.exists() or path.stat().st_size<6000:
                raise RuntimeError("Diálogo sin audio")
            print("Voces neurales alternadas: Tomas y Elena",flush=True)
            return "dialogo edge-tts Tomas/Elena"
        except Exception as exc:
            raise RuntimeError("No se pudo grabar diálogo hombre/mujer: "+str(exc))
    errors=[]
    try:
        import edge_tts
        async def go():
            await edge_tts.Communicate(text=text,voice=voice,rate=os.environ.get("KABRA_VOZ_RITMO","+9%"),pitch=os.environ.get("KABRA_VOZ_TONO","+0Hz")).save(str(path))
        asyncio.run(go())
        if path.stat().st_size>6000:
            print("Voz neural:",voice,flush=True)
            return "edge-tts "+voice
        raise RuntimeError("archivo de voz demasiado corto")
    except Exception as e: errors.append("Edge TTS: "+repr(e))
    try:
        from gtts import gTTS
        gTTS(text=text,lang="es",tld="com.ar").save(str(path))
        if path.stat().st_size>6000:
            print("Voz alternativa:",flush=True)
            return "gTTS alternativa"
        raise RuntimeError("audio corto")
    except Exception as e: errors.append("gTTS: "+repr(e))
    raise RuntimeError("Sin voz valida. Para evitar Shorts mudos se cancela: "+"; ".join(errors))

def main():
    if not FFMPEG or not FFPROBE: raise RuntimeError("Faltan ffmpeg y ffprobe")
    cfg=json.loads((ROOT/"config.json").read_text(encoding="utf-8"))
    scenes=cfg["escenas"]; seconds=int(cfg.get("segundos_por_escena",5))
    if not 3<=seconds<=12: raise ValueError("Escenas entre 3 y 12 segundos")
    variant=int(os.environ.get("KABRA_VARIANT","0"))
    voice=os.environ.get("KABRA_VOZ","es-AR-TomasNeural")
    OUT.mkdir(exist_ok=True); VIDEOS.mkdir(exist_ok=True)
    sources=[]
    for p in sorted(VIDEOS.iterdir()):
        if not p.is_file() or p.suffix.lower() not in EXTS: continue
        try:
            dur,has_video,has_audio=media_info(p)
            if not has_video or dur<seconds+1:
                print("Video descartado: sin imagen o muy corto:",p.name,flush=True);continue
            options=cached_choices(p,dur,seconds,variant)
            if options:
                print("Video valido:",p.name,round(dur,1),"s, opciones:",len(options),flush=True)
                sources.append({"path":p,"audio":has_audio,"choices":options})
            else: print("Video descartado por negro:",p.name,flush=True)
        except Exception as e: print("Video descartado por error:",p.name,str(e)[:130],flush=True)
    if not sources: raise RuntimeError("Los videos subidos no tienen escenas visibles, NO se creara un Short negro")
    print("Fuentes con imagen visible:",len(sources),flush=True)
    filename=OUT/("KABRA_SHORT_VOZ_"+datetime.now().strftime("%Y%m%d_%H%M%S")+".mp4")
    catalog=TEXTOS
    user_catalog=ROOT/"mensajes.json"
    if user_catalog.is_file():
        data=json.loads(user_catalog.read_text(encoding="utf-8"))
        candidate=data.get("mensajes",[])
        if isinstance(candidate,list) and candidate and all(isinstance(t,str) and 15<len(t)<1000 for t in candidate):
            catalog=candidate
    text=os.environ.get("KABRA_GUION_AUTO") or catalog[variant%len(catalog)]
    if len(text.split())<25 or len(text.split())>85:
        raise RuntimeError("Guion demasiado corto/largo para Short de 25 segundos")
    (OUT/"mensaje_del_video.txt").write_text(text+"\n",encoding="utf-8")
    with tempfile.TemporaryDirectory(prefix="kabra_v2_") as d:
        tmp=Path(d); speech=tmp/"voz.mp3"
        engine=narration(text,speech,voice)
        duration_voice,_,_=media_info(speech)
        total=len(scenes)*seconds
        if duration_voice>total-.4:
            # Ajuste moderado de tempo para locuciones femeninas/masculinas mas largas.
            tempo=duration_voice/(total-.65)
            if tempo>1.42:
                raise RuntimeError(f"Locucion demasiado larga: {duration_voice:.1f}s para {total}s")
            sped=tmp/"voz_ajustada.mp3"
            run([FFMPEG,"-nostdin","-hide_banner","-loglevel","error","-y",
                 "-i",str(speech),"-af",f"atempo={tempo:.3f}","-c:a","libmp3lame","-q:a","3",str(sped)])
            speech=sped
            print("Voz ajustada moderadamente (x",round(tempo,3),")",flush=True)
        pieces=[]
        for i,sc in enumerate(scenes):
            source=sources[(2*i+variant)%len(sources)] if len(sources)%2==1 else sources[(i+variant)%len(sources)]
            quality_score,start,bright,contrast=source["choices"][(i//len(sources))%len(source["choices"])]
            ov=tmp/f"overlay_{i}.png";part=tmp/f"clip_{i}.mp4"
            if os.environ.get("KABRA_USAR_MARCOS","1") == "1":
                from marcos_kabra import crear_marco
                crear_marco(ov,variant)
            else:
                overlay(ov,sc,cfg.get("web","MUKABRA.COM"))
            print(f"Escena {i+1}: {source['path'].name} en {start}s; brillo {bright} contraste {contrast}",flush=True)
            from story_cards import crear_rotulo
            cap=tmp/f"rotulo_{i}.png"
            crear_rotulo(cap,variant,i)
            render(source["path"],start,seconds,source["audio"],ov,part,position=i+variant,caption=cap)
            img=frame(part,seconds/2)
            cropped=img.crop((25,int(img.height*.25),img.width-25,int(img.height*.75)))
            mean,sd,_=quality(cropped)
            if mean<9 and sd<7: raise RuntimeError(f"Se detecto pantalla negra en escena {i+1}, cancelado")
            pieces.append(part)
        playlist=tmp/"concat.txt"
        playlist.write_text("".join("file '"+p.as_posix()+"'\n" for p in pieces),encoding="utf-8")
        joined=tmp/"unido.mp4"
        # Re-codificar todo: evita fallos de timestamps del concat con -c copy.
        run([FFMPEG,"-nostdin","-hide_banner","-loglevel","error","-y",
            "-f","concat","-safe","0","-i",str(playlist),"-fflags","+genpts",
            "-c:v","libx264","-preset","veryfast","-crf","21","-pix_fmt","yuv420p",
            "-c:a","aac","-ar","44100","-ac","2","-b:a","128k",str(joined)])
        # Juego 14% de volumen + voz 160%; limiter para evitar clipping.
        run([FFMPEG,"-nostdin","-hide_banner","-loglevel","error","-y",
            "-i",str(joined),"-i",str(speech),"-filter_complex",
            "[0:a]volume=0.14[game];[1:a]volume=1.6,aresample=44100[voz];"
            "[game][voz]amix=inputs=2:duration=first:dropout_transition=0,alimiter=limit=0.95[a]",
            "-map","0:v:0","-map","[a]","-c:v","copy","-c:a","aac","-ar","44100",
            "-b:a","160k","-movflags","+faststart",str(filename)])
    dur,has_video,has_audio=media_info(filename)
    if not has_video or not has_audio or not total-1<=dur<=total+2:
        filename.unlink(missing_ok=True)
        raise RuntimeError("No se verifico correctamente video/audio/duracion final")
    images=[]
    for i in range(len(scenes)):
        img=frame(filename,seconds*(i+.5))
        mean,sd,_=quality(img.crop((25,int(img.height*.25),img.width-25,int(img.height*.75))))
        if mean<9 and sd<7:
            filename.unlink(missing_ok=True)
            raise RuntimeError("Short final negro en escena "+str(i+1))
        images.append(img)
    sheet=Image.new("RGB",(200*len(images),400),(8,8,12))
    for i,img in enumerate(images):
        sheet.paste(img.resize((200,356)),(i*200,0))
        ImageDraw.Draw(sheet).text((i*200+7,365),f"Escena {i+1}",font=font(19),fill=(245,195,75))
    sheet.save(OUT/"previsualizacion.jpg",quality=88)
    print("SHORT CORRECTO",filename,"voz",engine,"duracion",round(dur,2),flush=True)
    return 0

if __name__=="__main__":
    try: sys.exit(main())
    except Exception as exc:
        print("ERROR KABRA V2:",str(exc),file=sys.stderr)
        sys.exit(1)
