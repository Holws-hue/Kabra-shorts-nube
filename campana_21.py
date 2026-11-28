#!/usr/bin/env python3
"""Plan editorial ejecutable: KABRA ONLINE, 21 Shorts del 29/11 al 05/12/2026.
3 diarios: relato masculino, acción femenina y diálogo Tomás+Elena.
Los MP4 usan únicamente gameplay real existente. No autopublica.
"""
from __future__ import annotations
import json,sys
from datetime import date,timedelta
from pathlib import Path

ROOT=Path(__file__).resolve().parent
START=date(2026,11,29)
HOURS=["13:00","18:30","22:00"]
# tema coincide con STYLES y rótulos visuales (0..9).
# Guiones breves de 25 s; para DIÁLOGO cada línea se graba con su voz correspondiente.
WEEK=[
 [
 (6,"MU clásico: una aventura que vale la pena volver a vivir","Hace años entrábamos al MU con nuestros amigos y pasaban las horas sin darnos cuenta. ¿Te acordás? En KABRA ONLINE podés empezar una nueva aventura con tu personaje. Temporada seis, episodio tres, experiencia por mil. Te esperamos en mukabra punto com."),
 (1,"¿Te animás al PvP de KABRA ONLINE?","¿Sos de los que nunca esquivan un duelo? En KABRA ONLINE el PvP y los gremios son parte de la aventura. Elegí tu clase, prepará tu equipo y sumate a la competencia. Descubrí el servidor en mukabra punto com."),
 (4,"Dos amigos quieren volver al MU: ¿dónde empiezan?","HOMBRE: Che, ¿te acordás cuando jugábamos MU hasta tarde?\nMUJER: ¡Obvio! Podemos volver en KABRA ONLINE, temporada seis.\nHOMBRE: ¿Y se puede arrancar de cero con amigos?\nMUJER: Sí, y la experiencia es por mil. Entrá a mukabra punto com.")
 ],
 [
 (2,"EXP x1000: tu personaje empieza una nueva historia","La primera vez que creás un personaje de MU, todo es una aventura. En KABRA ONLINE tenés experiencia por mil para avanzar, mejorar tu equipo y hacer resets. Jugá a tu ritmo y preparate para nuevos desafíos. Entrá en mukabra punto com."),
 (3,"Eventos y jefes: prepará tu equipo en KABRA","¿Un nuevo desafío en MU? Mejor que te encuentre preparado. Reuní a tu gremio, explorá y disfrutá de los eventos y bosses de KABRA ONLINE. Hay mucho para descubrir en temporada seis, episodio tres. Conocé el servidor en mukabra punto com."),
 (9,"Diálogo: ¿jugar MU solo o con una guild?","HOMBRE: ¿Vos jugás MU en solitario o con amigos?\nMUJER: Con una guild siempre aparecen nuevas aventuras.\nHOMBRE: ¿Y dónde podemos reunirnos?\nMUJER: En KABRA ONLINE. Armemos el equipo y entremos a mukabra punto com.")
 ],
 [
 (0,"Castle Siege: ¿tu gremio está preparado?","Imaginá a tu guild reunida para la próxima batalla por el castillo. Cada compañero tiene un objetivo, cada decisión importa. En KABRA ONLINE podés prepararte para Castle Siege y competir con tus amigos. Visitá mukabra punto com y empezá tu aventura."),
 (9,"Una guild, muchas aventuras en MU Online","¿Te acordás de ese compañero que siempre te salvaba en MU? Los gremios son una gran parte de los MMORPG. En KABRA ONLINE podés conocer jugadores, formar tu equipo y compartir desafíos. ¿A quién invitarías? Nos vemos en mukabra punto com."),
 (1,"Hombre y mujer debaten: ¿qué clase usar en PvP?","HOMBRE: Si volvemos a MU, ¿qué clase elegís para pelear?\nMUJER: Depende del estilo. ¡Primero quiero preparar el equipo!\nHOMBRE: Yo quiero probar el PvP con la guild.\nMUJER: Entonces vamos a KABRA ONLINE, en mukabra punto com.")
 ],
 [
 (4,"Creá tu personaje y comenzá en KABRA ONLINE","Un gran personaje empieza con una decisión pequeña: elegir su clase. Después llegan los mapas, los niveles y las aventuras. En KABRA ONLINE te espera MU temporada seis, episodio tres, con experiencia por mil. Empezá gratis desde mukabra punto com."),
 (5,"Joyas y mejoras: preparate para competir","En MU Online, mejorar tu equipo puede cambiar una batalla. En KABRA ONLINE, las joyas y las recompensas forman parte del progreso. Elegí qué mejorar, entrená tu personaje y preparate para competir. ¿Qué objeto potenciarías primero? Entrá en mukabra punto com."),
 (2,"La pregunta del día: ¿levelear o pelear?","HOMBRE: Che, ¿vos qué preferís, subir niveles o ir al PvP?\nMUJER: Primero levelear, después competir con un buen equipo.\nHOMBRE: ¿Y dónde arrancamos?\nMUJER: En KABRA ONLINE, con experiencia por mil. Mukabra punto com.")
 ],
 [
 (7,"Cada reset es una meta nueva en KABRA","En MU Online, cada reset marca un nuevo objetivo. Entrená, progresá, mejorá tus estadísticas y preparate para competir. En KABRA ONLINE podés continuar haciendo crecer a tu personaje. Temporada seis, episodio tres. Descubrí más en mukabra punto com."),
 (8,"¿PvP o estrategia? Lo que hace divertido a MU","La adrenalina de un duelo no se olvida. ¿Vas directo al combate o preferís preparar tu estrategia? En KABRA ONLINE hay PvP, gremios y desafíos para quienes aman competir. Elegí tu clase y conocé el servidor en mukabra punto com."),
 (0,"Dos voces, un objetivo: formar una guild","HOMBRE: ¿Y si juntamos a los pibes para una guild?\nMUJER: Dale, pero primero preparemos el equipo.\nHOMBRE: Después podemos apuntar al Castle Siege.\nMUJER: Me encanta. Arranquemos en KABRA ONLINE. Mukabra punto com.")
 ],
 [
 (6,"Nostalgia MU: esa aventura que nunca se olvida","Si alguna vez te quedaste jugando MU hasta la madrugada, seguro recordás la emoción de mejorar el personaje y volver a entrar. KABRA ONLINE te invita a comenzar otra historia en temporada seis. Sumate con tus amigos desde mukabra punto com."),
 (3,"Eventos y aventuras: reuní a tus compañeros","¿Qué es más emocionante que explorar MU con amigos? Prepararse juntos para eventos y nuevos desafíos. En KABRA ONLINE podés disfrutar de bosses, gremios y aventuras en temporada seis, episodio tres. Conocé el mundo de KABRA en mukabra punto com."),
 (6,"Diálogo nostálgico: ¿te acordás de MU?","HOMBRE: Hace un montón no entramos a MU, ¿te acordás?\nMUJER: ¡Cómo olvidarlo! Armábamos equipo y se nos pasaba el tiempo.\nHOMBRE: ¿Volvemos a jugar este finde?\nMUJER: Sí, en KABRA ONLINE. Entrá a mukabra punto com.")
 ],
 [
 (4,"Tu próxima aventura empieza hoy en KABRA","A veces lo mejor de un juego es empezar una historia desde cero. Elegís tu clase, descubrís mapas, conocés gente y mejorás tu personaje. En KABRA ONLINE te espera MU temporada seis, episodio tres. Jugá gratis en mukabra punto com."),
 (9,"Lo mejor de KABRA: amigos, eventos y PvP","Un mundo para explorar, amigos para conocer y objetivos para conquistar. Eso es parte de lo que hace especial a MU Online. En KABRA podés jugar, formar una guild y prepararte para eventos y PvP. Conocé el servidor en mukabra punto com."),
 (9,"Final de semana: dos voces invitan a jugar","HOMBRE: Che, ¿y si esta noche volvemos a jugar MU?\nMUJER: ¡De una! Quiero una nueva aventura con la guild.\nHOMBRE: ¿Invitamos a nuestros amigos?\nMUJER: Sí. Nos vemos en KABRA ONLINE, mukabra punto com.")
 ]
]
def all_items():
    out=[]
    for day_idx,items in enumerate(WEEK):
        day=(START+timedelta(days=day_idx)).strftime("%Y%m%d")
        for slot,(topic,title,script) in enumerate(items,1):
            # Variante cambia escenas y marcos, pero mantiene rótulos del tema real.
            variant=day_idx*30+(slot-1)*10+topic
            voice="es-AR-TomasNeural" if slot==1 else "es-AR-ElenaNeural" if slot==2 else "es-AR-TomasNeural"
            kind=["relato","accion","dialogo"][slot-1]
            out.append({"date":day,"slot":slot,"time_ar":HOURS[slot-1],"topic":topic,
               "variant":variant,"title":title+" | MU KABRA #Shorts",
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
