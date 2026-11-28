#!/usr/bin/env python3
"""Metadatos de MU KABRA: titulos, textos y hashtags variados pero pertinentes."""
from __future__ import annotations
import json, random, sys
from pathlib import Path
from marcos_kabra import STYLES

ROOT = Path(__file__).resolve().parent
TITLES = [
    "⚔️ {tema} en KABRA ONLINE | MU S6 #Shorts",
    "🔥 Volvé a MU Online: {tema} | KABRA #Shorts",
    "🏰 KABRA ONLINE: {tema} | Tu aventura empieza hoy",
    "¿Te gusta MU Online? Mirá {tema} en KABRA",
    "MU Online Season 6 ⚡ {tema} | KABRA",
    "🎮 {tema} | MU Online KABRA ONLINE",
    "¿Listo para competir? {tema} en KABRA",
    "¡Mirá esto! {tema} | MU S6 Episodio 3",
]
INTRO = [
    "¿Volverías a jugar MU Online con tus amigos?",
    "Una nueva aventura en MU Online empieza en KABRA.",
    "¿Qué clase elegirías para enfrentar este desafío?",
    "En el mundo de MU cada combate tiene su historia.",
    "El próximo desafío puede ser tuyo.",
    "Descubrí el mundo de KABRA ONLINE.",
    "Probá una nueva aventura en MU Season 6.",
    "La emoción del MU clásico sigue viva.",
]
CTA = [
    "Creá tu personaje y empezá a jugar gratis.",
    "Sumate a la comunidad y conocé el servidor.",
    "Invitá a tu guild y preparate para competir.",
    "Entrá hoy y comenzá tu propia historia.",
    "Compartilo con ese amigo que jugaba MU con vos.",
]
HASHTAGS = [
    "#MUS6", "#MUSeason6", "#MUOnlineArgentina", "#MuOnlineLatino",
    "#MMORPG", "#GamingArgentina", "#GamingLatam", "#PvP",
    "#CastleSiege", "#Guilds", "#GamersLatam", "#Videojuegos",
    "#RolePlayingGames", "#MUClassic", "#MUOnlineSeason6",
]
THEME_HASHTAG = {
    0:"#CastleSiege",1:"#PvP",2:"#EXP1000",3:"#BossFight",4:"#JugaGratis",
    5:"#MUJewels",6:"#MUS6",7:"#Resets",8:"#PvP",9:"#Guilds"
}

def generar(dia,slot,variant,voice,script):
    rng = random.Random(int(dia)*1000003+int(slot)*4703+int(variant)*9739)
    idx=int(variant)%len(STYLES)
    tema,slogan,*_=STYLES[idx]
    title=rng.choice(TITLES).format(tema=tema.title())[:99]
    base=["#MUOnline","#KabraOnline",THEME_HASHTAG[idx]]
    tags=base+rng.sample([h for h in HASHTAGS if h not in base],k=3)
    # Solo hashtags realmente relacionados con el video; no agregar tendencias ajenas a MU.
    rng.shuffle(tags)
    lead=rng.choice(INTRO);call=rng.choice(CTA)
    text=(f"{lead}\n\n"
          f"⚔️ {slogan.capitalize()} en KABRA ONLINE.\n"
          f"🎮 MU Online Season 6 Episodio 3 · EXP x1000.\n"
          f"✨ PvP, gremios, progresión y eventos.\n\n"
          f"{call}\n"
          f"🌐 https://mukabra.com\n\n"
          +" ".join(tags))
    return {
        "title":title,"description":text,"hashtags":tags,
        "facebook_caption":text,"instagram_caption":text,
        "tema":tema,"frase":slogan,"guion":script,"voz":voice,
        "genero_voz":"hombre" if "Tomas" in voice else ("mujer" if "Elena" in voice else "otra"),
        "frame":f"MARCO_{idx+1:02d}","variante":int(variant),"slot":int(slot),
        "web":"https://mukabra.com",
        "observacion":"Metadatos rotativos con tematica MU Online; la variedad textual no evita sanciones si el contenido es repetitivo."
    }

if __name__=="__main__":
    if len(sys.argv)!=5:
        raise SystemExit("Uso: generar_metadatos.py AAAAMMDD SLOT VARIANT VOZ")
    dia,slot,variant,voice=sys.argv[1:]
    script=(ROOT/"02_SHORTS_LISTOS"/"mensaje_del_video.txt").read_text(encoding="utf-8").strip()
    obj=generar(dia,slot,variant,voice,script)
    dst=ROOT/"02_SHORTS_LISTOS"/"diarios"/f"METADATOS_{dia}_{slot}.json"
    dst.parent.mkdir(parents=True,exist_ok=True)
    dst.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("METADATOS:",dst,"VOZ:",obj["genero_voz"],"TEMA:",obj["tema"],"TITULO:",obj["title"])
