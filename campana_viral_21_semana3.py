#!/usr/bin/env python3
"""Plan editorial ejecutable: KABRA ONLINE, 21 Shorts adicionales del 14/12 al 20/12/2026.
3 diarios: relato masculino, acción femenina y diálogo Tomás+Elena.
Los MP4 usan únicamente gameplay real existente. No autopublica.
"""
from __future__ import annotations
import json,sys
from datetime import date,timedelta
from pathlib import Path

ROOT=Path(__file__).resolve().parent
START=date(2026,12,14)
HOURS=["12:00","14:00","19:00"]
# tema coincide con STYLES y rótulos visuales (0..9).
# Guiones breves de 25 s; para DIÁLOGO cada línea se graba con su voz correspondiente.
WEEK=[
  [
    [
      1,
      "¿Sos del team PvP?",
      "¿Te gusta pelear contra otros jugadores? En KABRA ONLINE cada duelo es una oportunidad para probar tu clase, mejorar tu equipo y aprender algo nuevo. Invitalo a ese amigo que siempre te desafiaba en MU. Empezá tu historia en mukabra punto com."
    ],
    [
      6,
      "Lorencia sigue llamando",
      "Hay mapas que no se olvidan. Lorencia es el comienzo de muchas aventuras, una ciudad llena de recuerdos para quienes crecimos jugando MU. Volvé a recorrer sus calles, armá tu personaje y conocé KABRA ONLINE. Encontranos en mukabra punto com."
    ],
    [
      9,
      "El amigo que siempre pierde el duelo",
      "HOMBRE: Che, ¿esta vez me vas a ganar un duelo o qué?\nMUJER: Primero dejame mejorar el equipo, no te apures.\nHOMBRE: Bueno, te espero en el PvP con la guild.\nMUJER: Dale, en KABRA ONLINE. Entrá a mukabra punto com."
    ]
  ],
  [
    [
      3,
      "El llamado de Blood Castle",
      "Cuando aparece un evento, la partida cambia. Blood Castle sigue siendo una de esas experiencias que querés jugar con tu equipo listo. En KABRA ONLINE podés prepararte, avanzar y reunir a tus compañeros. ¿Jugamos otra ronda? Visitá mukabra punto com."
    ],
    [
      5,
      "¿Qué harías con una Jewel Full?",
      "En MU siempre hay una mejora que te hace pensar dos veces antes de usar las joyas. El equipo importa, pero también la estrategia de cada clase. En KABRA ONLINE armá tu set ideal. Descubrí más en mukabra punto com."
    ],
    [
      2,
      "La carrera por los resets",
      "HOMBRE: ¿Cuántos resets hiciste desde que empezaste?\nMUJER: Menos que vos, pero estoy preparando un mejor set.\nHOMBRE: Ah, entonces la carrera no terminó todavía.\nMUJER: Obvio que no. Seguimos en KABRA ONLINE, mukabra punto com."
    ]
  ],
  [
    [
      8,
      "El duelo que todos quieren ver",
      "Dos personajes frente a frente, unos segundos de silencio y empieza la pelea. En KABRA ONLINE el PvP te invita a probar tácticas, habilidades y equipo. Decinos qué clase elegirías para ese combate. Sumate desde mukabra punto com."
    ],
    [
      7,
      "Una meta después de otra",
      "En MU, cuando llegás a una meta siempre aparece otra. Primero el leveleo, después el reset y más adelante nuevos desafíos. En KABRA ONLINE podés construir tu camino y competir con amigos. Arrancá hoy desde mukabra punto com."
    ],
    [
      9,
      "Una party cambia el día",
      "HOMBRE: Estaba por cerrar el juego y apareció una party.\nMUJER: Bueno, entonces nos quedamos un ratito más.\nHOMBRE: Pero solo hacemos un evento y listo, ¿eh?\nMUJER: Jajá, sí, claro. Jugamos KABRA ONLINE, mukabra punto com."
    ]
  ],
  [
    [
      0,
      "¿Puede tu guild conquistar el castillo?",
      "El Castle Siege se juega mucho antes de entrar al castillo. Reunir compañeros, practicar combates y preparar el equipo es parte del desafío. En KABRA ONLINE juntá a tu guild y fijá un objetivo. La batalla comienza en mukabra punto com."
    ],
    [
      3,
      "Un boss, mil decisiones",
      "¿Irías solo contra un jefe o llamarías a tu party? En KABRA ONLINE hay eventos, monstruos y aventuras para quienes prefieren explorar y competir acompañados. Elegí tu estrategia y mostrale el juego a tus amigos. Entrá en mukabra punto com."
    ],
    [
      0,
      "Se busca líder de guild",
      "HOMBRE: Necesitamos alguien que organice el gremio para la batalla.\nMUJER: Bueno, yo hago la estrategia y vos juntás al equipo.\nHOMBRE: Trato hecho. ¡Esta vez entramos preparados!\nMUJER: Nos vemos en KABRA ONLINE, mukabra punto com."
    ]
  ],
  [
    [
      4,
      "Tu personaje, tu historia",
      "A veces lo mejor de MU es empezar desde cero. Elegís una clase, recorrés mapas, aprendés habilidades y conocés jugadores. En KABRA ONLINE esa historia la escribís vos con cada aventura. Season seis, experiencia por mil. Entrá en mukabra punto com."
    ],
    [
      1,
      "La magia también pega fuerte",
      "En MU no todo se resuelve con una espada. Las habilidades mágicas, el movimiento y el momento de atacar también cuentan. En KABRA ONLINE probá las distintas clases y preparate para pelear. ¿Cuál es tu favorita? Descubrilo en mukabra punto com."
    ],
    [
      4,
      "Un mago y una elfa en equipo",
      "HOMBRE: Yo voy de mago y vos me ayudás con la elfa.\nMUJER: Dale, pero después quiero que juguemos eventos juntos.\nHOMBRE: Obvio, para eso armamos la party.\nMUJER: Entonces nos encontramos en KABRA ONLINE, mukabra punto com."
    ]
  ],
  [
    [
      5,
      "¿Cuánto aguanta tu set?",
      "Hay quienes buscan el mejor equipo, y otros que convierten cada combate en una oportunidad para aprender. En KABRA ONLINE podés farmear, mejorar objetos y participar de eventos. Elegí tu objetivo y preparate para la aventura en mukabra punto com."
    ],
    [
      6,
      "La nostalgia vuelve en segundos",
      "¿Escuchaste un sonido de MU y te acordaste de tus primeras partidas? Esos momentos con amigos dejan recuerdos que duran años. KABRA ONLINE te invita a crear nuevas historias en temporada seis, episodio tres. Volvé a jugar desde mukabra punto com."
    ],
    [
      7,
      "Hoy hacemos un reset más",
      "HOMBRE: Me dije que hacía un reset y me iba a dormir.\nMUJER: Jajá, esa frase la escuché mil veces.\nHOMBRE: Bueno, uno más y después hacemos el evento.\nMUJER: Dale, nos vemos en KABRA ONLINE, mukabra punto com."
    ]
  ],
  [
    [
      9,
      "La próxima aventura puede empezar hoy",
      "Un mundo para explorar, una party para armar y una guild con ganas de competir. Eso es parte de la magia de MU Online. En KABRA ONLINE podés disfrutar aventuras clásicas con experiencia por mil. Nos vemos en mukabra punto com."
    ],
    [
      8,
      "Desafiá a tu mejor amigo",
      "Todos tenemos ese amigo que dice que su personaje es invencible. ¿Y si lo desafiás de verdad? En KABRA ONLINE prepará tu set, elegí tu clase y vení a probar el PvP. ¿Quién ganaría? Entrá a mukabra punto com."
    ],
    [
      9,
      "El próximo lunes volvemos",
      "HOMBRE: ¿Sabés qué fue lo mejor de esta semana?\nMUJER: ¿Los eventos o las peleas con la guild?\nHOMBRE: Todo, pero sobre todo volver a jugar con los pibes.\nMUJER: Entonces seguimos mañana en KABRA ONLINE, mukabra punto com."
    ]
  ]
]

def all_items():
    out=[]
    for day_idx,items in enumerate(WEEK):
        day=(START+timedelta(days=day_idx)).strftime("%Y%m%d")
        for slot,(topic,title,script) in enumerate(items,1):
            # Variante cambia escenas y marcos, pero mantiene rótulos del tema real.
            variant=420+day_idx*30+(slot-1)*10+topic
            voice="es-AR-TomasNeural" if slot==1 else "es-AR-ElenaNeural" if slot==2 else "es-AR-TomasNeural"
            kind=["relato","accion","dialogo"][slot-1]
            out.append({"date":day,"slot":slot,"time_ar":HOURS[slot-1],"topic":topic,
               "variant":variant,"title":title+" | KABRA ONLINE #Shorts",
               "script":script,"voice":voice,"format":kind,
               "voice_label":["Tomás - argentino cálido","Elena - argentina enérgica","Tomás + Elena - charla argentina"][slot-1],
               "platforms":["youtube","facebook"],"url":"https://mukabra.com"})
    return out
def validate(items):
    assert len(items)==21 and len(set((p["date"],p["slot"]) for p in items))==21
    assert len(set(p["title"] for p in items))==21
    assert len(set(p["script"] for p in items))==21
    for p in items:
        assert 27<=len(p["script"].split())<=85,(p["date"],p["slot"],len(p["script"].split()))
        assert p["variant"]%10==p["topic"]
        assert p["script"].lower().count("mukabra punto com")==1,(p["date"],p["slot"])
        if p["slot"]==3:
            assert p["script"].count("HOMBRE:")==2 and p["script"].count("MUJER:")==2
    return items
def pick(day,slot):
    try:
        v=next(p for p in validate(all_items()) if p["date"]==str(day) and p["slot"]==int(slot))
    except StopIteration:
        raise SystemExit("Fuera de los 21 Shorts de campaña: "+str((day,slot)))
    return v
def apply_meta(day,slot):
    p=pick(day,slot)
    file=ROOT/"02_SHORTS_LISTOS"/"diarios"/f"METADATOS_{day}_{int(slot):02d}.json"
    d=json.loads(file.read_text(encoding="utf-8"))
    d["title"]=p["title"][:95]
    d["guion"]=p["script"]
    d["formato"]=p["format"]
    d["genero_voz"]="hombre y mujer" if int(slot)==3 else "hombre" if int(slot)==1 else "mujer"
    d["voz"]=p["voice_label"]
    d["hora_prevista_argentina"]=p["time_ar"]
    d["descripcion_precisa"]="Video promocional con montaje de grabaciones reales de KABRA ONLINE y narración original."
    d["description"]=(f"{p['title']}\n\n{d['descripcion_precisa']}\n"
        f"🎮 MU Online Season 6 Episodio 3 | EXP x1000 | PvP, gremios y eventos.\n"
        f"🌐 https://mukabra.com\n\n"+" ".join(d["hashtags"]))
    d["facebook_caption"]=d["description"]
    d["instagram_caption"]=d["description"]
    file.write_text(json.dumps(d,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("METADATOS PERSONALIZADOS:",p["title"],p["time_ar"])
if __name__=="__main__":
    items=validate(all_items())
    if len(sys.argv)==1 or sys.argv[1]=="list":
        print(json.dumps(items,ensure_ascii=False,indent=2))
    elif sys.argv[1]=="validate":
        print("PLAN VALIDADO: 21 videos, 7 dias, 3 diarios, guiones y titulos distintos.")
    elif len(sys.argv)==4 and sys.argv[1]=="apply-meta":
        apply_meta(sys.argv[2],sys.argv[3])
    elif len(sys.argv)==4:
        field,day,slot=sys.argv[1:]
        x=pick(day,slot)
        val=x[field]
        print(val if not isinstance(val,(list,dict)) else json.dumps(val,ensure_ascii=False))
    else:
        raise SystemExit("Uso: campana_21.py list | validate | guion/field AAAAMMDD SLOT | apply-meta AAAAMMDD SLOT")
