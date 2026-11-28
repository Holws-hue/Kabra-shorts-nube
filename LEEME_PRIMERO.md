# NUEVO: Shorts V2 con voz argentina y control de imagen

Ya se detectaron DOS grabaciones reales en la Release Videos-kabra:
- km_20261111_1080p_60f_20261111_210814.mp4 (26 segundos)
- km_20261119_1080p_60f_20261119_202412.mp4 (64 segundos)

El generador actual es crear_short_v2.py. Recorre todas las grabaciones, elige escenas visibles, alterna las fuentes, descarta pantalla negra, exporta H.264 de 720x1280 a 30 fps y comprueba imagen y audio antes de entregar el MP4.

Voz y mensajes:
- Voz predeterminada: es-AR-TomasNeural (Argentina, masculina)
- Otras opciones: es-AR-ElenaNeural (Argentina) y es-MX-JorgeNeural (México)
- La librería edge-tts ofrece una voz neural SIN créditos de vidIQ, pero utiliza un servicio externo no oficial y su disponibilidad no está garantizada.
- Si falla, se prueba gTTS. Si tampoco funciona, CANCELA el Short para evitar publicarlo mudo.
- Los guiones originales están en mensajes.json. Se alternan según KABRA_VARIANT (por fecha).
- El audio original del juego queda al 14% debajo de la narración.
- No se agrega música con copyright ni se usa el gameplay de otros canales.

**Primero VER y ESCUCHAR el Short antes de publicar**:
1. Acceder a https://github.com/Holws-hue/Kabra-shorts-nube/actions/workflows/kabra-voz-v2.yml
2. Abrir la última ejecución exitosa.
3. Descargar el artifact KABRA-V2-VOZ-VIDEO-Y-VISTA-PREVIA
4. Revisar MP4, previsualizacion.jpg y mensaje_del_video.txt.

El flujo principal manual en https://github.com/Holws-hue/Kabra-shorts-nube/actions/workflows/kabra-shorts.yml usa también crear_short_v2.py. Dejar publicar en false durante las pruebas.

**La publicación en YouTube es una acción separada.** No se sube nada en la prueba V2. Para que GitHub publique solo, se necesitan credenciales de la API de YouTube en Secrets y revisión inicial.

---

# KABRA SHORTS NUBE — guía para el celular

Tu canal: **YouTube @mukabra**. Los videos son montajes de **gameplay real**: este sistema no juega MU ni graba por sí mismo.

## ESTADO: MODO PRUEBA, NADA SE PUBLICA AUTOMATICAMENTE

El repositorio ya incluye:
- `crear_short.py`: transforma grabaciones en un Short vertical 720x1280, 20 segundos, con títulos rojo/negro/dorado y el enlace MUKABRA.COM.
- `config.json`: palabras y duración del Short.
- `.github/workflows/kabra-shorts.yml`: ejecución manual desde GitHub, inicialmente **sin horario diario**.
- `subir_youtube.py`: subida mediante autorización OAuth propia, independiente de vidIQ.

## Paso 1 — Subir videos grandes desde el celular (hasta 2 GiB por archivo)

La subida normal del repositorio tiene limite de 25 MiB. **Para grabaciones mas grandes usamos los adjuntos de una GitHub Release**. En un repositorio privado, los videos permanecen accesibles solo con acceso al repositorio.

1. Abri https://github.com/Holws-hue/Kabra-shorts-nube/releases/new desde el navegador del celular.
2. En **Choose a tag** escribi exactamente **videos-kabra** y selecciona **Create new tag: videos-kabra on publish** (selecciona main si lo pide).
3. Escribi **Grabaciones de KABRA** como titulo de release.
4. En **Attach binaries by dropping them here or selecting them**, selecciona tus archivos **.mp4**. Cada archivo debe pesar menos de **2 GiB**. Para primeras pruebas recomendamos entre 50 y 500 MB.
5. Toca **Publish release**; mantené el navegador abierto hasta que la carga termine.
6. Los videos se descargan automaticamente al ejecutar GitHub Actions y se recortan; **no hace falta subirlos a la carpeta del repositorio**.
7. Si necesitas sumar videos mas adelante, entra a **Releases → Grabaciones de KABRA → Edit release** y agrega otros MP4 con nombres distintos.

Enlace directo para crear: https://github.com/Holws-hue/Kabra-shorts-nube/releases/new

**Alternativa para clips cortos de hasta 25 MiB:** agregalos directamente en la carpeta `01_VIDEOS_DEL_JUEGO` mediante **Add file → Upload files → Commit changes**.

Los videos deben contener gameplay real de KABRA y durar al menos 5 segundos. No uses musica de terceros sin licencia. Aunque GitHub Releases admite videos grandes, GitHub Actions depende de minutos y espacio temporario disponibles; un video de varias horas puede requerir recortarlo antes.

## Paso 2 — Probar SIN publicar

1. Entrá a la pestaña **Actions** del repositorio.
2. Seleccioná **KABRA Shorts - crear en la nube**.
3. Tocá **Run workflow**, elegí `main` y dejá `publicar = false`.
4. Esperá que finalice; abrí la ejecución y descargá **Artifacts → KABRA_SHORT_FECHA**.
5. Revisá el video MP4 generado. **No se publica en YouTube** en este modo.

Si GitHub muestra que Actions están desactivadas, habilitalas en **Settings → Actions → General**.

## Paso 3 — Preparar YouTube (solo después de probar el MP4)

La autorización de YouTube que ya diste a vidIQ **no se puede reutilizar** para este bot.

1. Abrí **https://console.cloud.google.com** y creá o elegí un proyecto. Habilitá **YouTube Data API v3**.
2. Configurá **Google Auth Platform** (pantalla de consentimiento OAuth). Si configurás OAuth como **External / Testing**, un token de actualización puede expirar a los 7 días: para automatización persistente revisá el estado de publicación y las exigencias de Google.
3. Creá una credencial OAuth de tipo **Web application** con **Authorized redirect URI** `https://developers.google.com/oauthplayground`.
4. Abrí **https://developers.google.com/oauthplayground**. En el engranaje elegí **Use your own OAuth credentials** y agregá Client ID y Client Secret *solo en Google*, nunca en el repositorio.
5. Solicitá **ambos scopes**: `https://www.googleapis.com/auth/youtube.upload` y `https://www.googleapis.com/auth/youtube.readonly`. Autorizá la cuenta que administra el canal **@mukabra**. Cambiá el código por tokens y obtené el **Refresh token**.
6. En GitHub, abrí **Settings → Secrets and variables → Actions → New repository secret**. Creá exactamente `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET` y `YOUTUBE_REFRESH_TOKEN`. Pegá los valores **solo allí**, nunca en el chat ni en archivos de GitHub.
7. Cuando todo esté probado, ejecutá Actions con `publicar = true` **solo si querés publicar el Short inmediatamente**. El script verifica el ID del canal @mukabra antes de subir.
8. Algunas aplicaciones/proyectos de YouTube API sin verificar quedan limitadas a subidas **privadas**, aunque se solicite público. Es una restricción de Google, no del programa.

## Paso 4 — Activar publicaciones diarias

**Todavía NO está activado**, para evitar publicaciones no deseadas. Una vez que veamos un MP4 real y comprobemos el OAuth, agregaremos al YAML:

```yaml
  schedule:
    - cron: '17 22 * * *'  # Todos los dias, 19:17 Argentina
```

GitHub Actions puede retrasar una ejecución programada. Los minutos gratuitos del plan privado y la cuota de subida de YouTube tienen límites; revisalos antes de escalar.

Los videos se guardan como **Artifacts** por 7 días. El sistema registra el ID de cada video en `publicaciones/AAAA-MM-DD.txt` para reducir duplicados. No agrega nuevas grabaciones de MU por sí mismo: subí material nuevo cuando quieras escenas nuevas.

No uses música protegida por derechos de autor: el Short usa el audio de tus clips y, opcionalmente, un archivo propio `musica.mp3` en la raíz.

## Links

- Repositorio: https://github.com/Holws-hue/Kabra-shorts-nube
- Carpeta para videos: https://github.com/Holws-hue/Kabra-shorts-nube/tree/main/01_VIDEOS_DEL_JUEGO
- Ejecuciones: https://github.com/Holws-hue/Kabra-shorts-nube/actions
