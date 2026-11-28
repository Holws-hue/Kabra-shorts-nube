# Conectar Facebook e Instagram a KABRA ONLINE

**Estado actual:** solo está conectado el canal de YouTube @mukabra. El repositorio genera Shorts diarios y 8 fotos + 8 historias cada mes, pero **no publica en Facebook o Instagram** hasta que conectes y apruebes sus cuentas.

## Preparar las cuentas desde el celular

1. Necesitás una **Página de Facebook de KABRA ONLINE**, no usar automáticamente tu perfil personal. Si no tenés una, creala desde Facebook.
2. En Instagram, usa una **cuenta profesional** de la marca para conectar herramientas de publicación y estadísticas. Conectá la cuenta de Instagram a la Página de Facebook de KABRA.
3. Abrí **Meta Business Suite**: https://business.facebook.com/ e iniciá sesión en la cuenta que administra la Página. En **Configuración > Cuentas** incorporá la Página y la cuenta de Instagram. Los nombres de menús pueden variar según el dispositivo y permisos.
4. En **Planificador** podés programar publicaciones con fotos, Stories y Reels en ambas redes. Meta Business Suite permite ver estadísticas de actividad y probar diferentes horarios, sin tener que enviar mensajes repetidos a grupos.

## Publicar desde ChatGPT / vidIQ

Cuando quieras conectarlas aquí, escribí **"Conectemos mi Facebook y mi Instagram de KABRA"**.
Puedo mostrarte la autorización OAuth de **Instagram** y **Facebook Pages** desde vidIQ, una por una; vos tenés que iniciar sesión y aprobar los permisos. No pegues contraseñas en el chat. Conectar no publica nada; después podemos preparar publicaciones y aprobar borradores individuales.

La conexión de Facebook o Instagram a vidIQ **no instala automáticamente tokens en GitHub**. Para un sistema completamente autónomo de publicación externa necesitamos un flujo de automatización soportado por las APIs oficiales de Meta, o programar un calendario en Meta Business Suite.

## Paquete mensual de publicidades

El primer día de cada mes, GitHub ejecuta `.github/workflows/kabra-publicidad-mensual.yml` y guarda en una Release:
- 8 imágenes FEED (1080 × 1350)
- 8 imágenes STORY (1080 × 1920)
- 8 textos con el nombre del servidor, la web **https://mukabra.com**, llamadas a la acción y hashtags temáticos
- `PLAN_MENSUAL.json`, con los textos para programar

Se generan **nuevas composiciones de fotogramas de las grabaciones reales** que estén en la Release `Videos-kabra`; NO son escenas originales inventadas por IA, y no pueden mostrar eventos aún no grabados. Para renovar de verdad el material, subí nuevos gameplay con regularidad.

## Frecuencia sugerida para las redes de Meta

A partir de las nuevas publicidades, empezar con **2 publicaciones y 2 historias por semana por red**, y luego decidir con las estadísticas de cada cuenta. No enviar cinco publicaciones casi iguales por día a Facebook, Instagram y YouTube simultáneamente.

Para YouTube hay una automatización independiente de cinco Shorts diarios, pero la publicación aún necesita OAuth y permisos de la API de YouTube.

## Calidad y seguridad

- Alterná PvP, Castle Siege, bosses, eventos, creación de personajes y guías; no solo cambies el título del mismo video.
- Usá imágenes originales de KABRA, buena imagen, voz con volumen claro y metadatos fieles al contenido.
- No repitas la misma publicación, comentario o enlace indiscriminadamente en grupos; no compres visitas.
- La rotación de títulos/hashtags NO garantiza evitar límites ni restricciones. Respetá las normas de cada red.
- Siempre incluir `https://mukabra.com` en las descripciones de las publicaciones.
- Los vídeos originales están en un repositorio GitHub que figuraba como público; cambiarlo a privado protege los archivos si no querés compartirlos.

## Enlaces

- [Meta Business Suite](https://business.facebook.com/)
- [Campañas mensuales KABRA](https://github.com/Holws-hue/Kabra-shorts-nube/actions/workflows/kabra-publicidad-mensual.yml)
- [Guía para activar YouTube](ACTIVAR_YOUTUBE_5_DIARIOS.md)
