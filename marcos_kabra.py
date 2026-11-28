#!/usr/bin/env python3
"""10 marcos KABRA 720x1280, centro transparente, icono original del usuario.
Importar crear_marco(path, variant) desde crear_short_v2.py."""
from __future__ import annotations
import base64, io, math, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT=Path(__file__).resolve().parent
W,H=720,1280
TOP,BOTTOM=310,972
STYLES=[
 ("CASTLE SIEGE","CONQUISTA EL CASTILLO","#E8AF46","#8F1BE0"),
 ("PVP Y GUILDS","PREPARATE PARA EL COMBATE","#FF5F69","#A524C8"),
 ("EXP X1000","SUBI DE NIVEL","#FFD76B","#EC5B29"),
 ("EVENTOS Y BOSSES","DESAFIOS Y RECOMPENSAS","#C894FF","#6639DC"),
 ("JUGA GRATIS","TU AVENTURA COMIENZA","#F7C965","#D71B56"),
 ("JOYAS Y PREMIOS","CONSEGUI TU EQUIPO","#8BE2F5","#7A2BEF"),
 ("SEASON 6 EP3","MU ONLINE CLASICO","#DFD3FF","#8322BC"),
 ("RESETS Y PROGRESO","CRECE EN KABRA","#F6AE59","#DF5429"),
 ("LA BATALLA TE ESPERA","COMBATI POR LA GLORIA","#F57880","#9522B2"),
 ("SUMATE A KABRA","JUGA CON TU GREMIO","#FBD268","#BA2CE1")]
def rgb(h): return tuple(int(h.strip("#")[i:i+2],16) for i in (0,2,4))
def font(size):
    for path in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                 "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
                 "C:/Windows/Fonts/arialbd.ttf"]:
        if Path(path).exists(): return ImageFont.truetype(path,size)
    return ImageFont.load_default()
def center(d, text, y, size, fill, maxwidth=650, stroke=2):
    while size>15:
        f=font(size)
        box=d.textbbox((0,0),text,font=f,stroke_width=stroke)
        if box[2]-box[0]<=maxwidth: break
        size-=1
    d.text((W/2,y),text,anchor="mm",font=f,fill=fill,stroke_width=stroke,stroke_fill=(7,4,15,255))
def icono():
    p=ROOT/"assets"/"icono_kabra_b64.txt"
    if p.exists():
        try: return Image.open(io.BytesIO(base64.b64decode(p.read_text().strip()))).convert("RGB")
        except Exception as e: print("Icono no disponible:",e)
    return None
def crear_marco(dest, variant=0):
    idx=int(variant)%len(STYLES)
    name,slogan,color,secondary=STYLES[idx]
    accent=rgb(color);purple=rgb(secondary)
    im=Image.new("RGBA",(W,H),(0,0,0,0));pix=im.load()
    # Encabezado y pie opacos. Medio totalmente transparente.
    for y in list(range(0,TOP))+list(range(BOTTOM,H)):
        ratio=y/TOP if y<TOP else (H-y)/(H-BOTTOM)
        for x in range(W):
            wave=.5+.5*math.sin(x/W*math.pi*2+idx*.8+y*.009)
            bright=int(5+12*wave+14*ratio)
            pix[x,y]=(int(bright*.65+purple[0]*.08),min(80,bright//2+5),
                      min(75,int(bright+purple[2]*.13)),255)
    d=ImageDraw.Draw(im,"RGBA")
    rand=random.Random(1155+idx)
    for i in range(52):
        x=rand.randrange(10,W-10)
        y=rand.choice([rand.randrange(6,285),rand.randrange(995,1275)])
        r=rand.choice([1,1,2,3]);a=rand.randrange(60,170)
        d.ellipse((x-r,y-r,x+r,y+r),fill=(*accent,a))
    d.polygon([(0,0),(115,0),(0,250)],fill=(*purple,95))
    d.polygon([(W,0),(W-150,0),(W,240)],fill=(*purple,80))
    d.polygon([(0,H),(130,H),(0,1030)],fill=(*purple,90))
    d.polygon([(W,H),(W-130,H),(W,1030)],fill=(*purple,100))
    d.rectangle((0,TOP,20,BOTTOM),fill=(9,5,18,248))
    d.rectangle((W-20,TOP,W,BOTTOM),fill=(9,5,18,248))
    for x in (20,W-24):
        d.rectangle((x,TOP,x+4,BOTTOM),fill=(*accent,235))
    for y in (TOP,BOTTOM-4):
        d.rectangle((20,y,W-20,y+4),fill=(*accent,242))
    for x in (26,W-57):
        for y in (TOP+8,BOTTOM-37):
            d.polygon([(x,y+10),(x+12,y),(x+25,y+10),(x+12,y+25)],
                      outline=(*purple,220),width=2)
    d.rounded_rectangle((20,20,W-20,TOP-22),radius=24,
                        fill=(9,5,19,225),outline=(*accent,230),width=3)
    d.rectangle((28,20,W-28,29),fill=(*purple,200))
    icon=icono()
    if icon is not None:
        icon=ImageOps.fit(icon,(178,130),method=Image.Resampling.LANCZOS)
        im.paste(icon,(45,49))
        d.rounded_rectangle((41,45,226,183),radius=20,outline=(*accent,250),width=4)
    else:
        d.ellipse((55,56,205,180),fill=(*purple,180),outline=(*accent,230),width=4)
    d.text((250,69),"KABRA",font=font(75),fill=(247,240,255,255),
           stroke_width=4,stroke_fill=(125,12,48,255))
    d.text((266,148),"O N L I N E",font=font(29),fill=(*accent,255))
    d.line((48,207,672,207),fill=(*accent,185),width=2)
    center(d,name,243,40,(*accent,255),620)
    center(d,"MU SEASON 6  |  EPISODIO 3",282,21,(242,227,240,255),620,1)
    d.rounded_rectangle((20,995,700,1257),radius=23,
                        fill=(8,5,18,240),outline=(*accent,235),width=3)
    d.rectangle((43,1010,677,1016),fill=(*purple,205))
    center(d,slogan,1065,39,(255,248,250,255),620)
    d.rounded_rectangle((54,1110,666,1196),radius=16,
                        fill=(*purple,160),outline=(*accent,255),width=3)
    center(d,"MUKABRA.COM",1151,55,(*accent,255),600,3)
    center(d,"JUGA GRATIS    •    EXP X1000",1222,23,(250,234,248,255),635)
    im.save(dest)
    return Path(dest)
if __name__=="__main__":
    out=ROOT/"marcos";out.mkdir(exist_ok=True)
    for idx in range(10):
        dest=out/f"MARCO_{idx+1:02d}.png"
        crear_marco(dest,idx)
        print(dest)
