#!/usr/bin/env python3
"""Guarda titulo/descripcion personalizados para cada Short KABRA."""
from __future__ import annotations
import json, sys
from pathlib import Path
from marcos_kabra import STYLES
ROOT=Path(__file__).resolve().parent
if len(sys.argv)!=5: raise SystemExit("Uso: generar_metadatos.py DIA SLOT VARIANT VOZ")
dia,slot,variant,voice=sys.argv[1:]
indice=int(variant)%len(STYLES)
tema,frase,*_=STYLES[indice]
txt=(ROOT/"02_SHORTS_LISTOS"/"mensaje_del_video.txt").read_text(encoding="utf-8").strip()
genero="hombre" if "Tomas" in voice else ("mujer" if "Elena" in voice else "otra")
title=f"KABRA ONLINE | {tema.title()} ⚔️ MU Season 6 #Shorts"
desc=(f"{frase} en KABRA ONLINE.\n\n"
      f"Gameplay REAL de MU Season 6 Episodio 3 con narración en español.\n"
      f"EXP x1000 • PvP • gremios • eventos y recompensas.\n\n"
      f"¡Jugá gratis! https://mukabra.com\n\n"
      f"#MUOnline #KabraOnline #MUSeason6 #MMORPG #Shorts")
obj={"title":title[:99],"description":desc,"tema":tema,
     "frase":frase,"guion":txt,"voz":voice,"genero_voz":genero,
     "frame":f"MARCO_{indice+1:02d}","variante":int(variant),"slot":int(slot)}
target=ROOT/"02_SHORTS_LISTOS"/"diarios"/f"METADATOS_{dia}_{slot}.json"
target.parent.mkdir(parents=True,exist_ok=True)
target.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(f"METADATOS: {target.name}, voz {genero}, marco {indice+1}")
