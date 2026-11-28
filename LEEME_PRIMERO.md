# KABRA SHORTS NUBE — guía para el celular

Tu canal: **YouTube @mukabra**. Los videos son montajes de **gameplay real**: este sistema no juega MU ni graba por sí mismo.

## ESTADO: MODO PRUEBA, NADA SE PUBLICA AUTOMATICAMENTE

El repositorio ya incluye:
- `crear_short.py`: transforma grabaciones en un Short vertical 720x1280, 20 segundos, con títulos rojo/negro/dorado y el enlace MUKABRA.COM.
- `config.json`: palabras y duración del Short.
- `.github/workflows/kabra-shorts.yml`: ejecución manual desde GitHub, inicialmente **sin horario diario**.
- `subir_youtube.py`: subida mediante autorización OAuth propia, independiente de vidIQ.

## Paso 1 — Subir un video real desde el celular

1. Abrí `01_VIDEOS_DEL_JUEGO` en GitHub.
2. Tocá **Add file → Upload files**. Si no aparece en la app, abrí GitHub desde el navegador en modo escritorio.
3. Subí por lo menos **un MP4** con juego real de KABRA, de **10 a 60 segundos**, idealmente PvP, un evento o Castle Siege. Ideal: menos de 25 MB si lo subís desde la web de GitHub.
4. Tocá **Commit changes**. No borres `COLOCA_AQUI_TUS_CLIPS.txt`.

**Importante:** si no agregás un video, la ejecución falla con el mensaje «Falta subir grabaciones reales». No hay datos de prueba fingiendo gameplay.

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
