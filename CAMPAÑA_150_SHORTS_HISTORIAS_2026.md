# ARCHIVADO — plan anterior de 150 Shorts

**Esta campaña fue reemplazada por petición del propietario el 28/11/2026.**

Plan vigente: **21 Shorts en una semana, 3 por día, del 29/11 al 05/12/2026**, con 21 guiones, 21 títulos, siete diálogos de dos voces y horas previstas 13:00, 18:30 y 22:00 Argentina.

- [PLAN DE 21 VIDEOS con 21 guiones y horarios](PLAN_21_SHORTS_20261129_20261205.md)
- [GENERACION SEMANAL](.github/workflows/kabra-21-shorts-semana.yml)
- [PRODUCCION ANTICIPADA DE 21 VIDEOS](.github/workflows/kabra-render-21-completos.yml)
- [SUBIDA A YOUTUBE SOLO CON OAUTH OFICIAL](.github/workflows/kabra-publicar-21-oauth.yml)

**Las 13 publicaciones de Facebook previamente aprobadas siguen programadas; no se confunden con estos 21 MP4.** La publicación de los 21 nuevos Shorts en YouTube todavía depende de Google OAuth; grabar nuevos gameplays mejora la variedad visual.

---

## Documentación histórica (ya no activa)

# KABRA ONLINE — 150 Shorts en 30 días, historias y publicidad animada

## Fechas y cadencia
- Campaña: **29/11/2026 → 28/12/2026**, 30 días exactos, 5 Shorts diarios = **150 archivos MP4**.
- Producción automática: GitHub Actions [5 Shorts diarios](https://github.com/Holws-hue/Kabra-shorts-nube/actions/workflows/kabra-5-shorts-diarios.yml), todos los días a las **08:15 (Argentina)**.
- Si el propietario autoriza OAuth oficial de YouTube y activa `KABRA_AUTO_PUBLICAR=SI`, se intentan programar 5 Shorts diarios a las **12:00, 15:30, 18:30, 20:30 y 22:30 Argentina**. Sin OAuth, solo quedan creados en GitHub Releases. YouTube puede limitar uploads o dejar videos privados.
- **Facebook:** los 13 posteos aprobados previamente para la campaña de diciembre ya fueron programados en vidIQ. Este flujo GitHub *no* añade cinco publicaciones nuevas diarias a Facebook, ya que la conexión de la Página con vidIQ no equivale a tener API OAuth de Meta en GitHub.

## Videos diferentes
1. **Nuevos guiones y relatos:** `guiones_kabra.py` combina al menos 20 aperturas, 10 temas con 3 cuerpos narrativos, cierres y estilos: recuerdo, reto, conversación, relato de una nueva aventura.
2. **Voz neural siempre:** cuatro videos al día alternan **Tomás (masculina)** y **Elena (femenina)**. El **quinto es un diálogo entre los dos** con audios de voz realmente separados, no una voz imitando a dos personas. Si la voz falla, no se crea un Short mudo.
3. **Cinco capítulos de historia:** `story_cards.py` muestra en pantalla objetivos específicos según Castle Siege, PvP, EXP, bosses, clases, joyas, progresión y gremios. Los rótulos tienen efectos suaves de aparición/desaparición y el plano cambia de posición.
4. **Diez marcos personalizados:** `marcos_kabra.py` usa el emblema de KABRA, bordes distintos, títulos y `MUKABRA.COM`.
5. **Títulos, descripciones y hashtags:** `generar_metadatos.py` crea versiones relacionadas con MU Online, evita hashtags irrelevantes y agrega siempre `https://mukabra.com`.
6. **Gameplay real:** las tomas se seleccionan de los MP4 que el propietario suba a la Release `Videos-kabra`; el programa descarta pantallas negras o clips que no se puedan decodificar.

## Fotos e historias animadas
- Primer día del mes a las **07:25 Argentina**, [workflow de publicidad mensual](https://github.com/Holws-hue/Kabra-shorts-nube/actions/workflows/kabra-publicidad-mensual.yml).
- **8 nuevas fotos Feed (1080×1350)**, con hasta 4 composiciones visuales distintas y capturas reales.
- **8 historias JPG (1080×1920)** para Meta.
- **8 historias MP4 animadas**, con movimiento Ken Burns y **voz neural argentina siempre**: cuatro con Tomás y cuatro con Elena. Si falla TTS, se detiene el proceso en vez de dejar un video mudo.
- Archivos descargables en Release `kabra-publicidad-AAAAMM`. Las historias no se autopublican en Facebook/Instagram sin autorización específica de sus cuentas y un sistema de publicación compatible.

## Limitación de originalidad y necesidad de nuevas grabaciones
En este momento solo hay **3 grabaciones fuente** de aproximadamente un minuto cada una. Es matemáticamente imposible obtener 150 videos con escenas de gameplay totalmente diferentes sin incorporar grabaciones nuevas. Lo que varía automáticamente es la **edición**, el **guion**, el **marco**, la **voz** y la **selección de tomas**. Para mejorar la originalidad y prevenir contenido repetitivo, agregá grabaciones nuevas de 2 a 4 minutos varias veces por semana: duelos, mapas, Castle Siege, eventos, bosses, comercio y personajes nuevos. No afirmar que una imagen muestra un boss si es solo una ilustración de campaña.

## Seguridad y publicación
- **Facebook:** 13 publicaciones de noviembre-diciembre están efectivamente programadas en vidIQ; las 150 nuevas NO.
- **YouTube:** los 5 Shorts aprobados de la campaña anterior están pendientes por límite diario de vidIQ; hay una tarea de reintento. Los **150 nuevos videos aún no están publicados ni programados en YouTube**. La conexión propia OAuth de Google sigue faltando.
- Conectar Google OAuth: [ACTIVAR_YOUTUBE_5_DIARIOS.md](ACTIVAR_YOUTUBE_5_DIARIOS.md). Guardar secretos solo en GitHub Actions, nunca en repositorios ni mensajes.
- Rotar títulos y hashtags **no garantiza** protección contra restricciones ni moderación de spam; hay que priorizar contenido auténtico, escenas renovadas y publicación razonable.

## Prueba de animaciones
[Ver prueba de un Short con historia y voces + Story animada](https://github.com/Holws-hue/Kabra-shorts-nube/actions/workflows/kabra-demo-historias.yml).
