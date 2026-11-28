#!/usr/bin/env python3
"""Crea mensajes promocionales nuevos, variados y sin costo de API/LLM.
Uso: python guiones_kabra.py AAAAMMDD SLOT VARIANT
"""
from __future__ import annotations
import random,sys
from marcos_kabra import STYLES

HOOKS=[
"¿Extrañás las mejores batallas de Mu Online?",
"Hay una aventura que todavía no viviste.",
"¿Estás listo para volver al mundo de Mu?",
"Si te gusta competir, prestá atención.",
"Lo mejor de un MMORPG se vive en equipo.",
"Cada personaje puede convertirse en una leyenda.",
"¿Buscás un servidor para jugar con amigos?",
"En Kabra, la próxima batalla puede ser tuya.",
"¿Hace cuánto que no jugás Mu Online?",
"El próximo gran desafío ya te está esperando.",
"Una nueva historia empieza con tu personaje.",
"Cuando suena la batalla, los guerreros responden.",
]
THEMES=[
 ["El Castle Siege en Kabra Online es la prueba de los gremios. Prepará tu equipo, reuní a tus aliados y luchá por el castillo.",
  "Armá tu guild para el Castle Siege de Kabra Online. Cada estrategia cuenta, y la competencia es parte de la aventura."],
 ["En Kabra Online hay duelos y combates entre gremios. Mejorá tu equipo, entrená tu personaje y enfrentá a tus rivales.",
  "El PvP es una de las grandes emociones de Mu Online. Invitá a tus amigos, formá un gremio y demostrá tu habilidad."],
 ["Con experiencia por mil, en Kabra Online podés avanzar y preparar tu personaje para nuevos desafíos. Lo importante es disfrutar cada progreso.",
  "La experiencia por mil de Kabra Online te invita a crecer, equiparte y competir. Empezá tu aventura a tu propio ritmo."],
 ["Los eventos y los bosses son parte del mundo de Kabra Online. Reuní a tus compañeros y salí en busca del siguiente desafío.",
  "¿Te gustan los jefes y los eventos? Entrá a Kabra Online, juntá a tu equipo y descubrí qué aventuras te esperan."],
 ["Kabra Online es un servidor de Mu Season seis episodio tres. Creá tu personaje, conocé la comunidad y empezá a jugar gratis.",
  "Si tenés ganas de volver a Mu Online, Kabra te espera. Armá tu personaje y disfrutá los mapas, eventos y combates."],
 ["Cada mejora de equipo puede cambiar una batalla. En Kabra Online las joyas y las recompensas te ayudan a preparar tu personaje.",
  "Conseguí nuevas recompensas y fortalecé tu equipo. En Kabra Online siempre hay un motivo para seguir progresando."],
 ["Mu Season seis episodio tres vuelve a cobrar vida en Kabra Online. Un mundo de aventura, personajes, gremios y combates te espera.",
  "Volvé al mundo de Mu con Kabra Online, temporada seis episodio tres. Explorá, progresá y compartí batallas con otros jugadores."],
 ["Los resets son parte del camino de un verdadero guerrero. En Kabra Online podés progresar, mejorar tus estadísticas y prepararte para competir.",
  "Cada reset es una nueva meta. Jugá Kabra Online, hacé crecer tu personaje y enfrentá los desafíos del mundo de Mu."],
 ["La batalla puede empezar en cualquier momento. En Kabra Online hay PvP y aventuras para quienes disfrutan la competencia.",
  "En Kabra Online se vive la emoción de los combates y las estrategias. Elegí tu clase, entrená y enfrentá a tus rivales."],
 ["La comunidad es la mejor parte de un MMORPG. En Kabra Online podés conocer jugadores, formar un gremio y compartir aventuras.",
  "No juegues solo si no querés. Sumate a los gremios y descubrí amigos para recorrer el mundo de Kabra Online."],
]
CLOSINGS=[
"Jugá gratis y conocé el servidor en mukabra punto com.",
"Tu próxima aventura empieza hoy en mukabra punto com.",
"Entrá a mukabra punto com y sumate a la batalla.",
"Encontranos en mukabra punto com. Nos vemos adentro.",
"Invitá a tus amigos y conocé Kabra en mukabra punto com.",
]
def mensaje(day,slot,variant):
    rng=random.Random(int(day)*374761393+int(slot)*668265263+int(variant)*17)
    i=int(variant)%len(STYLES)
    texto=f"{rng.choice(HOOKS)} {rng.choice(THEMES[i])} {rng.choice(CLOSINGS)}"
    if not 28<=len(texto.split())<=75:
        raise ValueError("Longitud de mensaje fuera de rango: "+str(len(texto.split())))
    return texto

if __name__=="__main__":
    if len(sys.argv)!=4:raise SystemExit("Uso: guiones_kabra.py AAAAMMDD SLOT VARIANT")
    print(mensaje(*sys.argv[1:]))
