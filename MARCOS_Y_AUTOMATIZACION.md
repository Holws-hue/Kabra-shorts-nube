# KABRA SHORTS V3 — Marcos oficiales, voz argentina y 5 videos diarios

## Marcos para videos (NO son banners sueltos)

- `marcos_kabra.py`: genera **10 marcos verticales 720x1280**, con cabecera que muestra el **icono real de KABRA**, bordes laterales y pie con `MUKABRA.COM`.
- La **zona central es transparente** para ver el gameplay. El video se renderiza con `crear_short_v2.py`, con `KABRA_USAR_MARCOS=1`.
- Los diez marcos rotan según la variable `KABRA_VARIANT`. Hay Castle Siege, PvP, EXP x1000, eventos y más.
- `assets/icono_kabra_b64.txt` contiene un recorte comprimido del emblema que el propietario compartió en una captura. Es parte del propio proyecto.
- `mensajes.json` conserva 12 guiones originales como respaldo. `guiones_kabra.py` combina introducciones, textos promocionales por tema y llamados a la acción para preparar cinco mensajes nuevos cada día; no necesita una API de texto de pago.
- Voces alternadas automáticamente: `es-AR-TomasNeural` (masculina) en los Shorts 1, 3 y 5; `es-AR-ElenaNeural` (femenina) en los Shorts 2 y 4. Edge TTS requiere conexión al servicio externo. Si no se genera voz, el Short falla en vez de publicarse mudo.
- Se inspeccionan fotogramas antes de producir el MP4 para evitar escenas negras. El resultado se codifica H.264 + AAC.

## Producción de dos videos nuevos

La acción [**KABRA V3 — generar dos Shorts con marcos y voz**](https://github.com/Holws-hue/Kabra-shorts-nube/actions/workflows/kabra-generar-v3.yml) produce dos variaciones y, si termina con éxito, guarda los MP4 en [**GitHub Release de KABRA V3**](https://github.com/Holws-hue/Kabra-shorts-nube/releases/tag/kabra-marcos-v3).

## 5 videos diarios automáticos

La acción [**KABRA — 5 Shorts diarios con marcos y voz**](https://github.com/Holws-hue/Kabra-shorts-nube/actions/workflows/kabra-5-shorts-diarios.yml) está programada para **08:15 de Argentina** todos los días.

- Descarga las **3 grabaciones nuevas** de la Release `Videos-kabra` (no usa los dos MP4 viejos, porque fueron reemplazados), normalmente una sola vez por lote.
- Genera cinco videos con distinta selección de escenas con movimiento, posiciones visuales (arriba/centro/abajo), marco y locución **hombre/mujer/hombre/mujer/hombre**.
- Guarda 5 MP4 y sus **metadatos/guiones** en el artifact `KABRA-5-SHORTS-CON-VOZ` y en una Release diaria.
- Si no se puede generar un video visible o narrado, la acción falla y NO publica contenidos incompletos.
- Registra la fecha para no producir duplicados del mismo día.

### Publicación en YouTube, todavía NO habilitada (comprobado 28/11/2026)

**Importante: crear automáticamente cinco videos NO significa que se suban automáticamente a YouTube.** vidIQ en su plan actual solo permite tres subidas diarias; para cinco necesitamos un proyecto propio de **YouTube Data API v3**.

Conectar OAuth y activar la subida requiere:
1. [Google Cloud Console](https://console.cloud.google.com/) → habilitar **YouTube Data API v3**.
2. Crear un cliente OAuth para el canal `@mukabra` (scopes `youtube.upload` y `youtube.readonly`). Asegurarse de cumplir las verificaciones y políticas de YouTube; algunos proyectos no auditados solo pueden subir videos privados. Tokens OAuth externos en modo Testing pueden vencer a los 7 días.
3. Guardar en **Settings → Secrets and variables → Actions → Secrets** de este repositorio privado los secretos `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_REFRESH_TOKEN`. NO subirlos a archivos ni enviarlos por chat.
4. En **Settings → Secrets and variables → Actions → Variables**, crear `KABRA_AUTO_PUBLICAR` con valor `SI`. Sin esta variable el sistema genera los MP4 pero NO publica en YouTube.
5. Una vez que OAuth esté autorizado y se active `KABRA_AUTO_PUBLICAR=SI`, `publicar_lote_5.py` programa **12:00, 15:30, 18:30, 20:30 y 22:30 (Argentina)**, alternando voces. Los horarios son una prueba inicial, no hay datos estadísticamente robustos de audiencia en este canal. Los datos limitados de vidIQ sugirieron más actividad muestreada los martes entre 15 y 18 h. Verificá en YouTube Studio → Analytics → Público → Cuándo tus espectadores están en YouTube. La publicación real depende de que la API/credenciales funcionen; si no, se generan solo los MP4.
6. **Este repositorio figura como público**: hacelo privado si no querés que otros vean los videos de origen, los marcos y las versiones generadas. Nunca guardar credenciales en archivos.

**Advertencia editorial:** ahora hay tres grabaciones nuevas. Publicar cinco versiones todos los días de solo tres archivos puede generar material demasiado parecido. Conviene subir grabaciones nuevas regularmente. La automatización no puede garantizar cinco ideas editorialmente únicas sin más gameplay.

## Para ver el primer lote

[Ejecutar manualmente / ver Actions](https://github.com/Holws-hue/Kabra-shorts-nube/actions/workflows/kabra-5-shorts-diarios.yml). Revisá cada MP4 antes de permitir la publicación automática.
