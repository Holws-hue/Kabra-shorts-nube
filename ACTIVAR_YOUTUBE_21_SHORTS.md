# Activar 3 Shorts diarios de KABRA ONLINE en YouTube (21 videos, una semana)

**Campaña:** del 29 de noviembre al 5 de diciembre de 2026, tres Shorts por día. Los 21 videos pueden estar generados en GitHub Releases **sin estar publicados** en YouTube. La conexión de YouTube a vidIQ **no** equivale a un token OAuth para GitHub Actions.

## Autorizar YouTube oficialmente

1. Entrá a https://console.cloud.google.com/ y creá un proyecto de Google Cloud.
2. Habilitá **YouTube Data API v3**: https://console.cloud.google.com/apis/library/youtube.googleapis.com.
3. Configurá la pantalla de consentimiento OAuth en Google Auth Platform. Usá la cuenta que administra **YouTube @mukabra**.
4. Creá credenciales **OAuth Client ID → Web application** y agregá este redirect URI autorizado: https://developers.google.com/oauthplayground.
5. Abrí https://developers.google.com/oauthplayground y, en ajustes, activá **Use your own OAuth credentials**. Introducí tu Client ID y Client Secret solo en Google, **no en chats ni archivos públicos**.
6. Autorizá los scopes https://www.googleapis.com/auth/youtube.upload y https://www.googleapis.com/auth/youtube.readonly. Intercambiá el código por tokens y guardá el **refresh token**. Un proyecto OAuth en Testing puede dar refresh tokens con vencimiento corto, según los permisos y el estado de la app.

## Activar GitHub Actions

7. En https://github.com/Holws-hue/Kabra-shorts-nube/settings/secrets/actions creá tres Repository secrets con sus valores correspondientes: **YOUTUBE_CLIENT_ID**, **YOUTUBE_CLIENT_SECRET** y **YOUTUBE_REFRESH_TOKEN**.
8. En https://github.com/Holws-hue/Kabra-shorts-nube/settings/variables/actions creá una variable **KABRA_AUTO_PUBLICAR** con valor **SI**.
9. La producción de 21 MP4 se puede revisar en [los lotes generados](https://github.com/Holws-hue/Kabra-shorts-nube/releases). El workflow [KABRA - publicar 3 Shorts diarios con OAuth oficial](.github/workflows/kabra-publicar-21-oauth.yml) se ejecuta a las **11:00 Argentina** y descarga los tres videos de la fecha desde GitHub. Si los secretos, las cuotas o los videos no están disponibles, no debe afirmar que publicó nada.
10. Confirmá las subidas y horas en **YouTube Studio**, porque el éxito de GitHub Actions no garantiza por sí solo el estado público del video.

## Horarios previstos (Argentina)

| Video diario | Formato | Publicación |
|---|---|---|
| 1 | Tomás, relato | 13:00 |
| 2 | Elena, acción | 18:30 |
| 3 | Diálogo Tomás + Elena | 22:00 |

Estos horarios son una hipótesis inicial; revisá luego tus datos reales de YouTube Studio. La campaña dura solo siete días y este flujo no debe publicar material del plan anterior de 150 Shorts.

## Facebook, privacidad y límites

La Página de Facebook **Mu Kabra Online** ya tiene 13 publicaciones anteriores programadas. Los 21 MP4 nuevos no se suman a esa planificación hasta crear y aprobar los nuevos borradores de Facebook. No se pueden usar tokens OAuth de Google para publicar en Facebook. Los clips originales se guardan en Releases del repositorio y podrían ser públicos según la privacidad configurada.

Cambiar voz, acento, marco y hashtags no convierte las mismas escenas en 21 gameplays originales. El motor usa el material existente, por eso conviene incorporar nuevas grabaciones para mejorar variedad y evitar contenido repetitivo.
