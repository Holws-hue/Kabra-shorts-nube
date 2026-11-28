#!/usr/bin/env python3
"""150 guiones temáticos para MU KABRA: relatos, preguntas, retos y conversaciones.
No inventa hechos del gameplay: invita a jugar y describe sistemas conocidos.
"""
from __future__ import annotations
import argparse, random
from marcos_kabra import STYLES

HOOKS=[
"¿Extrañás las batallas de MU Online?",
"Hay una aventura que todavía no viviste.",
"¿Estás listo para volver al mundo de MU?",
"Si te gusta competir, prestá atención.",
"Lo mejor de un MMORPG se vive en equipo.",
"Cada personaje puede convertirse en una leyenda.",
"¿Buscás un servidor para jugar con amigos?",
"En KABRA, la próxima batalla puede ser tuya.",
"¿Hace cuánto que no jugás MU Online?",
"El próximo gran desafío ya te está esperando.",
"Una nueva historia empieza con tu personaje.",
"Cuando empieza la batalla, cada decisión importa.",
"¿Qué harías si hoy volvieras al MU clásico?",
"Imaginá reunir de nuevo a tu viejo gremio.",
"¿Sos del equipo del PvP o de los eventos?",
"Hay un mundo entero para volver a recorrer.",
"Si tu personaje hablara, ¿qué aventura contaría?",
"¿Qué hace inolvidable a un buen MU Online?",
"Algunas aventuras se viven mejor acompañado.",
"¿Y si tu próxima gran batalla empieza hoy?",
]
BODY=[
[
"Prepará tu estrategia para el Castle Siege de KABRA ONLINE. Reuní a tu guild, mejorá tu equipo y competí por el castillo.",
"El castillo no se conquista mirando. En KABRA ONLINE, la organización de tu gremio y el trabajo en equipo son parte del desafío.",
"Imaginá que tus amigos vuelven a conectarse para una batalla por el castillo. En KABRA ONLINE podés crear una guild y prepararte.",
],
[
"El PvP de KABRA ONLINE invita a practicar duelos, elegir tu clase y superarte. Prepará tu personaje y sumate a la competencia.",
"¿Qué clase usarías para un duelo? Descubrí el PvP y las batallas de gremios en KABRA ONLINE, MU Season 6 Episodio 3.",
"Los combates se viven distinto cuando hay amigos y rivales. Mejorá tu equipo y probá el PvP de KABRA ONLINE.",
],
[
"Con experiencia por mil en KABRA ONLINE podés crecer, hacer resets y fortalecer tu personaje para desafíos mayores.",
"Cada nivel te acerca a tu próxima meta. En KABRA ONLINE te esperan EXP x1000, eventos, progresión y PvP.",
"Elegí una clase, empezá desde cero y preparate para mejorar. KABRA ONLINE combina el progreso de MU clásico con EXP x1000.",
],
[
"Reuní a tus amigos para disfrutar de los eventos y jefes de KABRA ONLINE. La aventura se vive mejor en equipo.",
"¿Te animás a explorar y enfrentar nuevos desafíos? En KABRA ONLINE podés participar en eventos y encontrar bosses.",
"Imaginá una noche de eventos con tu guild. Entrá a KABRA ONLINE, prepará tu equipo y descubrí los retos del servidor.",
],
[
"KABRA ONLINE es MU Season 6 Episodio 3. Elegí tu personaje, conocé la comunidad y empezá a jugar gratis.",
"Volvé al mundo de MU, esta vez en KABRA ONLINE. Podés empezar una nueva aventura y conocer jugadores.",
"Si extrañás MU Online, KABRA te invita a crear un personaje, recorrer los mapas y volver a disfrutar del juego.",
],
[
"En KABRA ONLINE las joyas y las recompensas ayudan a preparar tu equipo. Mejorá tu personaje para seguir compitiendo.",
"Cada mejora de equipo cuenta. En KABRA ONLINE podés conseguir recompensas y prepararte para el próximo desafío.",
"Si te gusta progresar, conocé el equipo y las mejoras de KABRA ONLINE. Hay mucho por explorar antes de cada batalla.",
],
[
"Volvé a MU Season 6 Episodio 3 con KABRA ONLINE. Explorá, progresá y competí mientras conocés nuevos aliados.",
"Hay historias que empiezan con una clase, un mapa y un objetivo. Descubrí KABRA ONLINE y escribí tu propia aventura.",
"El encanto del MU clásico sigue vivo. KABRA ONLINE te invita a disfrutar de gremios, eventos y combates.",
],
[
"Los resets forman parte de la evolución de tu personaje. En KABRA ONLINE podés progresar y prepararte para nuevos retos.",
"El progreso no termina en el primer reset. Fortalecé tu personaje y seguí avanzando en KABRA ONLINE.",
"Cada aventura te deja un objetivo nuevo. Entrená, evolucioná y conocé el sistema de resets de KABRA ONLINE.",
],
[
"Es hora de prepararse para las batallas. En KABRA ONLINE podés disfrutar del PvP y jugar con tu gremio.",
"¿Estás listo para competir? Elegí tu clase y empezá una nueva aventura en KABRA ONLINE, MU Season 6.",
"Los grandes enfrentamientos comienzan con preparación. Reuní amigos y practicá el PvP en KABRA ONLINE.",
],
[
"Una guild es mucho más que un nombre. Reuní a tus amigos, recorré los mapas y disfrutá KABRA ONLINE.",
"¿Con quién volverías a jugar MU? Entrá a KABRA ONLINE, conocé jugadores y preparate para nuevas aventuras.",
"Algunas de las mejores historias de MU pasan entre amigos. Sumate a la comunidad de KABRA ONLINE.",
]]
CLOSE=[
"Entrá gratis en mukabra punto com.",
"Tu próxima aventura empieza en mukabra punto com.",
"Compartilo con tus amigos y encontranos en mukabra punto com.",
"Sumate a KABRA ONLINE desde mukabra punto com.",
"Te esperamos en mukabra punto com.",
"¿Te animás? Entrá a mukabra punto com.",
]
QUESTIONS=[
"¿Volverías al MU para conquistar el castillo?",
"¿Qué clase elegirías para un buen duelo?",
"¿Te gustaría empezar con EXP por mil?",
"¿Jugarías un evento con tus amigos?",
"¿Hace cuánto que no creás un personaje de MU?",
"¿Te gusta mejorar tu equipo con joyas?",
"¿Extrañás la temporada seis de MU Online?",
"¿Cuántos resets intentarías conseguir?",
"¿Te animás a competir en PvP?",
"¿Cuál de tus amigos volvería a jugar MU?",
]
ANSWERS=[
"En KABRA ONLINE podés reunir una guild y prepararte para Castle Siege.",
"KABRA ONLINE tiene combates entre jugadores y gremios para poner a prueba tu personaje.",
"En KABRA ONLINE la experiencia es por mil y podés progresar con tus amigos.",
"KABRA ONLINE ofrece eventos y desafíos para disfrutar en grupo.",
"KABRA ONLINE es MU Season seis Episodio tres y podés empezar gratis.",
"En KABRA ONLINE podés conseguir recompensas y mejorar tu equipo.",
"El mundo clásico de MU se vive en KABRA ONLINE, Season seis Episodio tres.",
"En KABRA ONLINE los resets forman parte de la evolución de tu personaje.",
"En KABRA ONLINE podés elegir tu clase, practicar y competir.",
"KABRA ONLINE te invita a formar una guild y compartir aventuras.",
]
def mensaje(day,slot,variant,dialogo=False):
    rng=random.Random(int(day)*374761393+int(slot)*668265263+int(variant)*17)
    idx=int(variant)%len(STYLES)
    if dialogo:
        q=QUESTIONS[idx]
        a=ANSWERS[idx]
        return (f"HOMBRE: {q}\n"
                f"MUJER: {a}\n"
                f"HOMBRE: ¿Y si quiero volver a jugar con mis amigos?\n"
                f"MUJER: Invitá a tu guild y sumate a KABRA ONLINE. Entrá gratis en mukabra punto com.")
    style=(int(day)+int(slot))%4
    hook=rng.choice(HOOKS)
    body=rng.choice(BODY[idx])
    close=rng.choice(CLOSE)
    if style==0:
        script=f"{hook} {body} {close}"
    elif style==1:
        script=f"Imaginá que hoy volvés a jugar MU Online. {body} {close}"
    elif style==2:
        script=f"{hook} ¿Qué clase elegirías? {body} {close}"
    else:
        script=f"Todo empieza con una decisión. {body} {hook} {close}"
    if not 28<=len(script.split())<=85:
        raise ValueError("Guion fuera de rango: "+str(len(script.split())))
    return script

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("day")
    ap.add_argument("slot")
    ap.add_argument("variant")
    ap.add_argument("--dialogo",action="store_true")
    args=ap.parse_args()
    print(mensaje(args.day,args.slot,args.variant,args.dialogo))

if __name__=="__main__":main()
