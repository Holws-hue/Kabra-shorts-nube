#!/usr/bin/env python3
"""Plan editorial ejecutable: KABRA ONLINE, 21 Shorts virales del 07/12 al 13/12/2026.
3 diarios: relato masculino, acción femenina y diálogo Tomás+Elena.
Los MP4 usan únicamente gameplay real existente. No autopublica.
"""
from __future__ import annotations
import json,sys
from datetime import date,timedelta
from pathlib import Path

ROOT=Path(__file__).resolve().parent
START=date(2026,12,7)
HOURS=["12:00","14:00","19:00"]
# tema coincide con STYLES y rótulos visuales (0..9).
# Guiones breves de 25 s; para DIÁLOGO cada línea se graba con su voz correspondiente.
WEEK=[
  [
    [
      0,
      "El castillo no se gana mirando",
      "¿Cuánto vale una guild unida? En KABRA ONLINE, el Castle Siege se prepara con amigos, estrategias y un buen equipo. No importa si recién empezás o ya conocés MU: la próxima batalla merece que estés ahí. Armá tu grupo y entrá a mukabra punto com."
    ],
    [
      1,
      "Te desafío a un duelo en MU",
      "Pará de mirar clips y probá tu propio duelo. En KABRA ONLINE te esperan PvP, clases clásicas y rivales que te obligan a mejorar. Elegí tu personaje, practicá tu combo y contanos quién ganó. La próxima pelea empieza en mukabra punto com."
    ],
    [
      9,
      "Los pibes arman una guild",
      "HOMBRE: Che, ¿volvemos a MU y armamos una guild de una vez?\nMUJER: De una, pero esta vez quiero ganar el Castle Siege.\nHOMBRE: Bueno, primero leveleamos, juntamos equipo y practicamos juntos.\nMUJER: Trato hecho. Los espero en KABRA ONLINE, mukabra punto com."
    ]
  ],
  [
    [
      2,
      "EXP x1000, una nueva aventura",
      "¿Querés levelear sin perderte lo mejor del MU clásico? En KABRA ONLINE tenés experiencia por mil, resets y mapas para recorrer. Empezá con tu clase favorita, mejorá tus estadísticas y preparate para los desafíos grandes. La aventura sigue en mukabra punto com."
    ],
    [
      5,
      "Una joya puede cambiarlo todo",
      "Ese momento cuando mejorás un ítem y esperás el resultado... ¡pura tensión! En KABRA ONLINE las joyas y el equipo son parte de cada aventura. Buscá tus mejoras, armá un set y mostrá tu personaje. Nos encontramos en mukabra punto com."
    ],
    [
      2,
      "¿Qué clase elegirías hoy?",
      "HOMBRE: Si arrancamos de cero, yo voy con un Dark Knight.\nMUJER: Yo prefiero una Elf. ¡No todos jugamos igual!\nHOMBRE: Bueno, después probamos quién se defiende mejor en PvP.\nMUJER: Dale, elegí tu clase en KABRA ONLINE, mukabra punto com."
    ]
  ],
  [
    [
      3,
      "Tres eventos que no te podés perder",
      "Blood Castle, Devil Square y Chaos Castle: tres nombres que cualquier fan de MU reconoce al instante. En KABRA ONLINE podés prepararte para los eventos, subir niveles y compartir la aventura. ¿Cuál te gusta más? Vení a jugar en mukabra punto com."
    ],
    [
      8,
      "El Rey de MU busca rival",
      "¿Te animás a enfrentar al Rey de MU? En KABRA ONLINE la competencia no termina en el leveleo: también hay eventos para demostrar lo que sabés hacer. Prepará tu equipo, juntá a tu guild y entrá en acción desde mukabra punto com."
    ],
    [
      3,
      "Los amigos discuten qué evento jugar",
      "HOMBRE: Tenemos un rato libre. ¿Blood Castle o Devil Square?\nMUJER: Primero Blood Castle, después vemos si llegamos a otro evento.\nHOMBRE: Dale, pero llevá pociones, que la última vez terminamos corriendo.\nMUJER: Jajá, nos vemos en KABRA ONLINE, mukabra punto com."
    ]
  ],
  [
    [
      6,
      "Navidad llega a Lorencia el 10 de diciembre",
      "¡Atención, guerreros! El diez de diciembre llega la actualización navideña de KABRA ONLINE a Lorencia. Prepará tu personaje y acercate a descubrir las novedades de temporada. Si extrañás el MU con amigos y eventos especiales, nos vemos en mukabra punto com."
    ],
    [
      4,
      "Una Navidad distinta en MU",
      "¿Qué mejor plan que volver a Lorencia en Navidad? En KABRA ONLINE se prepara una actualización con ambiente festivo y sorpresas para explorar. Poné a punto tu equipo, avisale a tu guild y entrá en mukabra punto com. ¡Que empiece la aventura!"
    ],
    [
      6,
      "La guild se entera de la Navidad",
      "HOMBRE: Che, ¿viste que el diez de diciembre llega Navidad a Lorencia?\nMUJER: ¡Sí! Quiero entrar a ver qué trae la actualización.\nHOMBRE: Aviso al gremio así nos encontramos todos juntos en el mapa.\nMUJER: Perfecto. Jugamos KABRA ONLINE, mukabra punto com."
    ]
  ],
  [
    [
      7,
      "Cada reset cuenta una historia",
      "Un reset más, un objetivo nuevo. Así se vive MU Online: mejorás el personaje, cambiás tu estrategia y volvés a intentar ese desafío que parecía imposible. En KABRA ONLINE la aventura sigue con experiencia por mil. ¿Cuántos resets llevás? Entrá a mukabra punto com."
    ],
    [
      1,
      "El combo perfecto no sale solo",
      "Un buen duelo no es solamente tener un set fuerte. También cuenta cuándo atacás, cómo te movés y qué skill elegís. En KABRA ONLINE practicá con tu clase favorita y preparate para el PvP. ¿Te animás? Sumate en mukabra punto com."
    ],
    [
      7,
      "El reset que faltaba",
      "HOMBRE: Me falta poquito para otro reset. No cierro el juego todavía.\nMUJER: Vos siempre decís eso y terminamos jugando toda la noche.\nHOMBRE: Jajá, esta vez sí. Después vamos al PvP con la guild.\nMUJER: Dale, seguimos en KABRA ONLINE, mukabra punto com."
    ]
  ],
  [
    [
      9,
      "Jugar MU solo es otra cosa",
      "Cuando una guild se organiza, un mapa cualquiera puede convertirse en una gran aventura. En KABRA ONLINE podés conocer jugadores, armar grupos y prepararte para eventos y PvP. Etiquetá a ese amigo que siempre se suma a tu party. Entren en mukabra punto com."
    ],
    [
      5,
      "¿Le ponés la Seed a ese ítem?",
      "Las mejoras del equipo son una de las partes más entretenidas de MU. Buscar joyas, combinar opciones y decidir qué ítem potenciar puede llevarte horas. En KABRA ONLINE prepará tu set y probá tu estrategia. Descubrí más en mukabra punto com."
    ],
    [
      0,
      "Una estrategia para Castle Siege",
      "HOMBRE: El próximo Castle Siege no lo jugamos cada uno por su lado.\nMUJER: Tal cual, necesitamos organizarnos y entrar todos juntos.\nHOMBRE: Yo me encargo de juntar al gremio y preparar el equipo.\nMUJER: Entonces nos vemos en KABRA ONLINE, mukabra punto com."
    ]
  ],
  [
    [
      4,
      "Volvé a sentir el MU clásico",
      "Ese sonido del juego, el primer personaje, los amigos esperando en Lorencia... Hay aventuras que dan ganas de vivir otra vez. KABRA ONLINE tiene la esencia de MU Season seis, episodio tres, con experiencia por mil. Volvé a jugar desde mukabra punto com."
    ],
    [
      8,
      "¿Cuál fue tu mejor duelo?",
      "Hay peleas que se recuerdan más que cualquier drop. En KABRA ONLINE podés volver a competir, probar tu clase favorita y desafiar a otros jugadores. Contanos tu mejor momento de PvP y preparate para el próximo. Te esperamos en mukabra punto com."
    ],
    [
      9,
      "El domingo empieza otra historia",
      "HOMBRE: Bueno, ¿cerramos la semana o entramos un rato al MU?\nMUJER: Un rato... pero después seguro terminamos en algún evento.\nHOMBRE: Me parece perfecto. Invito a los pibes y armamos una party.\nMUJER: ¡De una! KABRA ONLINE, mukabra punto com."
    ]
  ]
]

def all_items():
    out=[]
    for day_idx,items in enumerate(WEEK):
        day=(START+timedelta(days=day_idx)).strftime("%Y%m%d")
        for slot,(topic,title,script) in enumerate(items,1):
            # Variante cambia escenas y marcos, pero mantiene rótulos del tema real.
            variant=210+day_idx*30+(slot-1)*10+topic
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
