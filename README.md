# KABRA ONLINE | Shorts, historias y publicidad

## Campaña vigente: 21 videos en 7 días

- Fechas: **29 de noviembre al 5 de diciembre de 2026**.
- Tres Shorts diarios: 13:00 relato masculino, 18:30 acción femenina y 22:00 diálogo Tomás + Elena (horarios previstos de publicación, Argentina).
- [Los 21 títulos y guiones completos](PLAN_21_SHORTS_20261129_20261205.md).
- Gameplay real de MU KABRA, diez marcos, capítulos y rótulos animados.
- [Producción de los 21 MP4](.github/workflows/kabra-render-21-completos.yml) en siete lotes; se guardan en GitHub Releases, una por día.
- [Generación programada de 3 diarios](.github/workflows/kabra-21-shorts-semana.yml), con protección contra duplicados.
- [Publicidad mensual](.github/workflows/kabra-publicidad-mensual.yml): ocho imágenes Feed, ocho Stories JPG y ocho Stories MP4 animadas con voz argentina.

## Publicaciones: qué está activado y qué no

- Facebook Mu Kabra Online: **13 publicaciones anteriores programadas** mediante vidIQ. Los 21 nuevos videos no están programados allí todavía.
- YouTube @mukabra: **falta autorizar OAuth de Google en GitHub** y habilitar la variable KABRA_AUTO_PUBLICAR=SI para programar los tres diarios. [Workflow separado de publicación](.github/workflows/kabra-publicar-21-oauth.yml).
- [Guía OAuth YouTube para 21 Shorts](ACTIVAR_YOUTUBE_21_SHORTS.md); la cadencia antigua de cinco diarios fue archivada y reemplazada por la de tres.

## Control de calidad

Las voces neurales Tomás y Elena son argentinas y se editan con distintos ritmos y tonos; los acentos regionales muy distintos no se pueden garantizar. Solo hay tres grabaciones fuente, por lo que la edición y los textos sí varían pero las imágenes del juego pueden repetirse. Para mejorar la autenticidad, subir nuevo gameplay a la Release Videos-kabra.

[Guía inicial](LEEME_PRIMERO.md).
