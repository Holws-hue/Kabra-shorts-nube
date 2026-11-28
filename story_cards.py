#!/usr/bin/env python3
"""Rótulos cinematográficos por escena para los 150 Shorts de KABRA.
Son gráficos transparentes animados por FFmpeg encima de gameplay REAL.
"""
from __future__ import annotations
import math,random
from pathlib import Path
from PIL import Image,ImageDraw
from marcos_kabra import STYLES,font

W,H=720,1280
BEATS=[
 ["TU GUILD TE ESPERA","PREPARATE PARA LA GUERRA","EL CASTILLO ES EL OBJETIVO","LUCHA POR TU EQUIPO","MUKABRA.COM"],
 ["¿TE ANIMAS AL PVP?","ELIGE TU CLASE","MEJORA TU EQUIPO","COMPETI EN KABRA","MUKABRA.COM"],
 ["COMENZA DE CERO","EXPERIENCIA X1000","CRECE A TU RITMO","PREPARATE PARA EL PVP","MUKABRA.COM"],
 ["UN NUEVO DESAFIO","BUSCA A TU GREMIO","ENFRENTA A LOS JEFES","VIVI LOS EVENTOS","MUKABRA.COM"],
 ["¿VOLVERIAS A MU?","SEASON 6 EPISODIO 3","CREA TU PERSONAJE","VIVI LA AVENTURA","JUGA EN MUKABRA.COM"],
 ["LA AVENTURA CONTINUA","BUSCA RECOMPENSAS","FORTALECE TU EQUIPO","PREPARATE PARA COMPETIR","MUKABRA.COM"],
 ["EL MUNDO DE MU","LOS CLASICOS REGRESAN","EXPLORA Y PROGRESA","ENFRENTA DESAFIOS","MUKABRA.COM"],
 ["CADA RESET CUENTA","SEGUI PROGRESANDO","MEJORA TUS STATS","PREPARA TU PERSONAJE","MUKABRA.COM"],
 ["ES HORA DE PELEAR","MOMENTOS DE ADRENALINA","COMPETI CON TU GUILD","VIVI EL PVP","MUKABRA.COM"],
 ["UN MUNDO PARA COMPARTIR","INVITA A TUS AMIGOS","FORMA TU GUILD","JUGA EN COMUNIDAD","MUKABRA.COM"],
]
TOPICS=[
["REUNION","ESTRATEGIA","BATALLA","VICTORIA","SUMATE"],
["RETO","PREPARACION","COMBATE","RIVALES","SUMATE"],
["INICIO","PROGRESO","EVOLUCION","DESAFIO","SUMATE"],
["DESCUBRIMIENTO","PREPARACION","DESAFIO","EVENTO","SUMATE"],
["RECUERDOS","REGRESO","CREACION","AVENTURA","SUMATE"],
["BOTIN","EQUIPO","MEJORA","PVP","SUMATE"],
["NOSTALGIA","AVENTURA","EXPLORACION","BATALLA","SUMATE"],
["META","RESET","PROGRESO","NUEVO RETO","SUMATE"],
["TENSION","ACCION","ESTRATEGIA","COMBATE","SUMATE"],
["AMIGOS","GREMIO","COMPANEROS","AVENTURA","SUMATE"],
]
def color(code):
    s=code.lstrip("#")
    return tuple(int(s[i:i+2],16) for i in (0,2,4))
def txtfit(d,message,size,maxwidth=565):
    while size>19:
        f=font(size)
        b=d.textbbox((0,0),message,font=f,stroke_width=2)
        if b[2]-b[0] <= maxwidth:
            return f
        size-=2
    return font(size)
def crear_rotulo(path,variant,scene_index):
    variant=int(variant);scene_index=int(scene_index)
    idx=variant%len(BEATS)
    beat=BEATS[idx][scene_index%5]
    chapter=TOPICS[idx][scene_index%5]
    primary=color(STYLES[idx][2]);accent=color(STYLES[idx][3])
    img=Image.new("RGBA",(W,H),(0,0,0,0))
    d=ImageDraw.Draw(img,"RGBA")
    r=random.Random(variant*271+scene_index)
    y=[810,834,796,828][variant%4]
    # Caja semitransparente: conserva lectura del gameplay.
    d.rounded_rectangle((55,y,665,y+116),radius=18,fill=(8,5,17,210),outline=(*primary,238),width=3)
    d.rounded_rectangle((69,y+10,217,y+38),radius=8,fill=(*accent,225))
    d.text((143,y+24),chapter,font=txtfit(d,chapter,17,135),
           anchor="mm",fill=(251,247,249,255))
    d.line((90,y+48,630,y+48),fill=(*primary,145),width=2)
    d.text((360,y+82),beat,font=txtfit(d,beat,35),
           anchor="mm",fill=(255,250,243,255),stroke_width=2,stroke_fill=(4,3,8,255))
    # partículas pequeñas y numeración para sensación animada sin tapar el video.
    for _ in range(9):
        x=r.randint(70,649);yy=r.randint(y+8,y+108);rad=r.randint(1,3)
        d.ellipse((x-rad,yy-rad,x+rad,yy+rad),fill=(*primary,r.randint(70,140)))
    d.text((625,y+18),f"{scene_index+1}/5",font=font(15),
           anchor="mm",fill=(*primary,255))
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    img.save(path)
    return path

if __name__=="__main__":
    import sys
    if len(sys.argv)!=4:raise SystemExit("Uso: story_cards.py salida.png variante escena")
    crear_rotulo(sys.argv[1],sys.argv[2],sys.argv[3])
