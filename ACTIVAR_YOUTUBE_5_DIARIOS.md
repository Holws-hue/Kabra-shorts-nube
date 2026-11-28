# GUÍA ANTERIOR — NO activar plan de 5 diarios

**La campaña de cinco diarios fue reemplazada por 21 videos en una semana, tres diarios.** Usá la [guía actualizada para 21 Shorts](ACTIVAR_YOUTUBE_21_SHORTS.md). El workflow de cinco diarios ya no se ejecuta en el calendario. Se conserva el texto de abajo únicamente como referencia histórica.

---

# Activar 5 Shorts diarios en YouTube @mukabra (sin PC)

La generación de cinco Shorts diarios ya corre en GitHub Actions. **No existe conexión OAuth propia con YouTube configurada** (verificado 28/11/2026). Hasta que autorices Google, solo se crean y almacenan los MP4 en GitHub; NO se suben automáticamente al canal.

## Primero: autorizar YouTube una única vez

1. Entrá en https://console.cloud.google.com/ y creá un proyecto nuevo, por ejemplo `KABRA Shorts`.
2. En https://console.cloud.google.com/apis/library/youtube.googleapis.com habilitá **YouTube Data API v3**.
3. En **Google Auth Platform**, configurá el consentimiento OAuth. Usá la cuenta de Google que administra el canal **@mukabra**. Si la aplicación queda en modo Testing, el refresh token puede expirar cada 7 días; es mejor preparar el estado apto para producción cumpliendo los requisitos de Google.
4. En **Credentials**, creá un **OAuth client ID** del tipo **Web application**, con **Authorized redirect URI**: `https://developers.google.com/oauthplayground`.
5. Entrá a https://developers.google.com/oauthplayground. En la rueda de configuración, activá **Use your own OAuth credentials** e introducí allí tu Client ID y Client Secret. NO los publiques ni los pegues en este chat.
6. Autorizá los dos permisos: `https://www.googleapis.com/auth/youtube.upload` y `https://www.googleapis.com/auth/youtube.readonly`. Elegí el canal @mukabra. Intercambiá el código de autorización por tokens y copiá el **Refresh token**.

## Después: conectar GitHub y activar la publicación

7. Entrá en https://github.com/Holws-hue/Kabra-shorts-nube/settings/secrets/actions y creá tres **Repository secrets** con estos nombres exactos:
   - `YOUTUBE_CLIENT_ID`
   - `YOUTUBE_CLIENT_SECRET`
   - `YOUTUBE_REFRESH_TOKEN`
8. Entrá en https://github.com/Holws-hue/Kabra-shorts-nube/settings/variables/actions y creá una **Repository variable** llamada `KABRA_AUTO_PUBLICAR`, con valor `SI`.
9. Abrí https://github.com/Holws-hue/Kabra-shorts-nube/actions/workflows/kabra-5-shorts-diarios.yml y ejecutá una prueba con **Run workflow**, antes de confiar en las publicaciones repetidas.

## Horarios (Argentina)

| Short | Voz | Publicación |
|---|---|---|
| 1 | Tomás (hombre) | 12:00 |
| 2 | Elena (mujer) | 15:30 |
| 3 | Tomás (hombre) | 18:30 |
| 4 | Elena (mujer) | 20:30 |
| 5 | Tomás (hombre) | 22:30 |

La generación se ejecuta normalmente a las **08:15 de Argentina**. Los cinco MP4 se preparan y YouTube los programa para los horarios indicados. Si el lote se prepara después del primer horario, se programa completo para el día siguiente. Los horarios son una hipótesis inicial a revisar en YouTube Studio > Analytics > Público, porque el canal todavía tiene muestras de actividad pequeñas.

Las publicaciones dependen de que OAuth y la API funcionen, de las cuotas y de las normas de YouTube. No se puede garantizar que YouTube acepte cinco Shorts diarios ni que todos aparezcan públicos antes de comprobarlo en el canal.

**Seguridad:** El repositorio aparece como público; quien tenga el enlace puede ver grabaciones subidas a Releases. Considerá pasarlo a privado si querés reservar tus videos originales. Las credenciales siempre van en GitHub Secrets, jamás en archivos.
