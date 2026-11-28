#!/usr/bin/env python3
"""Genera 8 publicidades mensuales de KABRA con imagenes de gameplay REAL.
Formato Instagram/Facebook feed 1080x1350 + historia 1080x1920, copys y hashtags.
Sin APIs, sin publicar: genera archivos para revisar y compartir.
"""
from __future__ import annotations
import argparse, io, json, random, subprocess, sys
from datetime import datetime
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageEnhance
from marcos_kabra import STYLES, font, icono
from generar_metadatos import HASHTAGS

ROOT=Path(__file__).resolve().parent
W,H=1080,1350
TOPICS=[
    (0,"CASTLE SIEGE","¿TU GUILD ESTA LISTA?"),
    (1,"PVP Y GUILDS","LA BATALLA TE ESPERA"),
    (2,"EXP X1000","PROGRESA A TU RITMO"),
    (3,"EVENTOS Y BOSSES","NUEVOS DESAFIOS"),
    (4,"JUGA GRATIS","CREA TU PERSONAJE"),
    (5,"JOYAS Y RECOMPENSAS","PREPARA TU EQUIPO"),
    (6,"MU SEASON 6 EP3","VOLVE A LA AVENTURA"),
    (9,"SUMATE A KABRA","JUGA CON AMIGOS"),
]
TEMPLATES=[
    "¿Hace cuánto que no jugás MU Online?",
    "Hay una aventura esperándote en KABRA ONLINE.",
    "¿Jugás solo o con tu gremio?",
    "En MU Online, cada batalla tiene su historia.",
    "¿Listo para tu próximo desafío?",
    "A quienes aman MU Online: esto les puede interesar.",
    "Si te gustan los MMORPG, mirá KABRA ONLINE.",
    "Volvé a disfrutar del mundo de MU.",
]
ENDINGS=[
    "Entrá a https://mukabra.com y conocé el servidor.",
    "Sumate gratis desde https://mukabra.com.",
    "¿Qué clase elegís? Jugá en https://mukabra.com.",
    "Invitá a tu guild: https://mukabra.com.",
]
def command(args, raw=False):
    p=subprocess.run(args, stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if p.returncode:
        raise RuntimeError("Comando falló: "+" ".join(args[:3])+" "+p.stderr.decode("utf-8","replace")[-800:])
    return p.stdout if raw else p.stdout.decode("utf-8","replace")

def inspect(p):
    return float(command(["ffprobe","-v","error","-show_entries","format=duration","-of","default=noprint_wrappers=1:nokey=1",str(p)]).strip() or 0)

def screenshot(p, t):
    b=command(["ffmpeg","-nostdin","-hide_banner","-loglevel","error",
               "-ss",str(round(t,2)),"-i",str(p),"-frames:v","1",
               "-vf","scale=1280:-2","-f","image2pipe","-vcodec","mjpeg","pipe:1"],raw=True)
    if not b:raise ValueError("Captura vacia: "+p.name)
    return Image.open(io.BytesIO(b)).convert("RGB")

def center(d,txt,y,maxsize,color,maxwidth=990):
    fontsize=maxsize
    while fontsize>19:
        face=font(fontsize)
        bounds=d.textbbox((0,0),txt,font=face,stroke_width=3)
        if bounds[2]-bounds[0]<maxwidth:break
        fontsize-=2
    d.text((W//2,y),txt,font=face,anchor="mm",fill=color,stroke_width=3,stroke_fill=(7,7,17,255))

def poster(img,idx,month,dst,extra=None):
    sty,headline,subtitle=TOPICS[idx]
    primary=STYLES[sty][2].lstrip("#")
    pr=tuple(int(primary[i:i+2],16) for i in (0,2,4))
    frame=ImageOps.fit(img,(W,H),centering=(.5,.5)).filter(ImageFilter.GaussianBlur(25)).convert("RGBA")
    tint=Image.new("RGBA",(W,H),(7,4,17,185))
    frame=Image.alpha_composite(frame,tint)
    # Cuatro composiciones distintas con capturas reales; los modelos
    # no inventan mobs ni items inexistentes en KABRA.
    design=idx%4
    original=ImageEnhance.Color(img).enhance(1.15)
    if design==0:
        body=ImageOps.contain(original,(1020,690))
        frame.paste(body,((W-body.width)//2,315+(690-body.height)//2))
    elif design==1:
        body=ImageOps.fit(original,(1008,690),centering=(.5,.52))
        frame.paste(body,(36,310))
    elif design==2 and extra is not None:
        left=ImageOps.fit(original,(494,680),centering=(.43,.5))
        right=ImageOps.fit(ImageEnhance.Contrast(extra).enhance(1.09),
                           (494,680),centering=(.57,.5))
        frame.paste(left,(39,316))
        frame.paste(right,(547,316))
    elif design==3 and extra is not None:
        body=ImageOps.fit(original,(985,680),centering=(.43,.5))
        frame.paste(body,(49,316))
        inset=ImageOps.fit(extra,(345,245),centering=(.52,.5))
        frame.paste(inset,(686,745))
    else:
        body=ImageOps.contain(original,(1020,690))
        frame.paste(body,((W-body.width)//2,315+(690-body.height)//2))
    d=ImageDraw.Draw(frame,"RGBA")
    if design==2:
        d.line((539,320,539,993),fill=(*pr,255),width=8)
    if design==3:
        d.rounded_rectangle((681,740,1035,995),radius=12,
                            outline=(*pr,255),width=6)
    d.rounded_rectangle((22,24,W-22,245),radius=26,fill=(4,3,11,236),outline=(*pr,255),width=5)
    d.rounded_rectangle((20,275,W-20,1042),radius=22,outline=(*pr,245),width=8)
    # Viñeta para integrar el gameplay sin esconderlo.
    d.rounded_rectangle((28,1048,W-28,1324),radius=26,fill=(7,4,17,242),outline=(*pr,245),width=4)
    ic=icono()
    if ic is not None:
        crop=ImageOps.fit(ic,(140,140),method=Image.Resampling.LANCZOS)
        frame.paste(crop,(46,62))
        d.rounded_rectangle((42,58,190,208),radius=15,outline=(*pr,255),width=4)
    d.text((224,65),"KABRA",font=font(110),fill=(249,243,255,255),stroke_width=4,stroke_fill=(137,16,68,255))
    d.text((240,164),"O N L I N E",font=font(36),fill=(*pr,255))
    d.rectangle((55,1082,1025,1088),fill=(*pr,255))
    center(d,headline,1130,64,(255,246,253,255),962)
    center(d,subtitle,1194,35,(*pr,255),962)
    d.rounded_rectangle((110,1232,970,1306),radius=22,fill=(96,15,42,240),outline=(*pr,255),width=3)
    center(d,"MUKABRA.COM",1267,51,(255,242,209,255),800)
    frame.convert("RGB").save(dst,quality=91,optimize=True)
    return dst

def story(feed,dst):
    photo=Image.open(feed).convert("RGB")
    bg=ImageOps.fit(photo,(1080,1920)).filter(ImageFilter.GaussianBlur(48))
    cover=Image.new("RGBA",(1080,1920),(6,5,16,185))
    bg=Image.alpha_composite(bg.convert("RGBA"),cover).convert("RGB")
    bg.paste(photo,(0,285))
    d=ImageDraw.Draw(bg)
    d.text((540,165),"KABRA ONLINE",anchor="mm",font=font(64),
           fill=(255,236,211),stroke_width=3,stroke_fill=(0,0,0))
    d.text((540,1785),"JUGA GRATIS EN MUKABRA.COM",anchor="mm",font=font(38),
           fill=(255,243,207),stroke_width=2,stroke_fill=(0,0,0))
    bg.save(dst,quality=88,optimize=True)

def main():
    a=argparse.ArgumentParser()
    a.add_argument("--month",default=datetime.now().strftime("%Y%m"),help="AAAAMM")
    a.add_argument("--source",default=str(ROOT/"01_VIDEOS_DEL_JUEGO"))
    args=a.parse_args()
    if not args.month.isdigit() or len(args.month)!=6 or not 1<=int(args.month[4:])<=12:
        raise ValueError("Mes invalido. Usar AAAAMM.")
    sources=[]
    for p in sorted(Path(args.source).iterdir()):
        if p.suffix.lower() not in {".mp4",".mov",".mkv",".webm"}:continue
        try:
            duration=inspect(p)
            if duration>6:sources.append((p,duration))
        except Exception as e:print("Omitiendo",p.name,str(e)[:80])
    if not sources:raise RuntimeError("No hay clips reales visibles para extraer imagenes.")
    root=ROOT/"03_PUBLICIDAD_MENSUAL"/args.month
    root.mkdir(parents=True,exist_ok=True)
    results=[]
    rng=random.Random(int(args.month)*76543)
    for i,(topic,headline,subtitle) in enumerate(TOPICS):
        source,duration=sources[(i+int(args.month))%len(sources)]
        best=None
        for attempt in range(3):
            t=min(duration-1,max(1,duration*((.12+.19*i+.16*attempt)%0.83)))
            still=screenshot(source,t)
            small=still.resize((96,56)).convert("L")
            from PIL import ImageStat
            st=ImageStat.Stat(small)
            if st.mean[0]>13 or st.stddev[0]>11:
                best=still;break
        if best is None:
            raise RuntimeError("Sin imagen visible en "+source.name)
        stem=f"KABRA_{args.month}_{i+1:02d}"
        feed=root/(stem+"_FEED.jpg")
        portrait=root/(stem+"_STORY.jpg")
        extra=None
        if i%4 in (2,3) and len(sources)>1:
            other,other_duration=sources[(i+int(args.month)+1)%len(sources)]
            extra=screenshot(other,max(1,other_duration*(.25+.08*(i%3))))
        poster(best,i,args.month,feed,extra=extra)
        story(feed,portrait)
        must=["#MUOnline","#KabraOnline",["#CastleSiege","#PvP","#MUSeason6","#BossFight","#MMORPG","#GamingArgentina","#MUS6","#Guilds"][i]]
        tags=must+rng.sample([h for h in HASHTAGS if h not in must],3)
        rng.shuffle(tags)
        caption=(f"{rng.choice(TEMPLATES)}\n\n"
                 f"⚔️ {headline}. {subtitle.capitalize()}.\n"
                 "🎮 MU Online Season 6 Episodio 3 | EXP x1000 | PvP y gremios.\n"
                 f"{rng.choice(ENDINGS)}\n\n"+" ".join(tags))
        results.append({"id":i+1,"tema":headline,"imagen_feed":feed.name,"imagen_historia":portrait.name,
                        "texto":caption,"fuente_real":source.name,
                        "web":"https://mukabra.com"})
        (root/(stem+"_COPY.txt")).write_text(caption+"\n",encoding="utf-8")
        print(f"Publicidad {i+1}/8: {headline} desde {source.name}",flush=True)
    (root/"PLAN_MENSUAL.json").write_text(
        json.dumps({"mes":args.month,"origen":"Fotogramas de gameplay real de KABRA",
                    "publicado_en_redes":False,"nota":"Generar en GitHub Releases no publica en Facebook/Instagram. Conectar cuentas y aprobar plan antes de automatizar.",
                    "imagenes":results},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("LISTO:",root,"16 imagenes JPG + copys + plan",flush=True)

if __name__=="__main__":
    main()
