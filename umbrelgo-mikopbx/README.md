# MikoPBX para UmbrelOS

Centralita telefónica IP basada en Asterisk, con administración desde el navegador.

## Versión y componentes

- MikoPBX: `2026.9.5`
- Imagen oficial: `ghcr.io/mikopbx/mikopbx:2026.9.5`
- Arquitectura objetivo de UMBRELGO: AMD64
- Puerto web interno: `80/tcp`, servido mediante el proxy de UmbrelOS
- Puerto de acceso en la tienda: `8639`
- SIP interno: `5060/udp` y `5060/tcp`; publicado en el host como `5062`
- SIP-TLS interno: `5061`; publicado como `5063`
- RTP de audio: `10000-10800/udp`

La versión está fijada para evitar actualizaciones inesperadas. El proyecto oficial publica imágenes Docker en GitHub Container Registry y Docker Hub.

## Instalación y primer acceso

1. Instala MikoPBX desde la tienda UmbrelGo.
2. Abre la aplicación desde Umbrel.
3. En una instalación nueva, las credenciales iniciales documentadas por el proyecto son:
   - Usuario: `admin`
   - Contraseña: `admin`
4. Cambia la contraseña inmediatamente después del primer acceso.

No reutilices la contraseña inicial ni publiques el panel de administración directamente en Internet.

## Almacenamiento persistente

Los datos se guardan dentro del directorio de datos de la aplicación:

- `${APP_DATA_DIR}/cf` → configuración del sistema.
- `${APP_DATA_DIR}/storage` → grabaciones, audios y demás datos de MikoPBX.

No borres estas carpetas al actualizar o reinstalar. Haz una copia de seguridad antes de actualizar la imagen.

## Red y telefonía: importante

MikoPBX no es una aplicación web convencional. Para realizar llamadas, los teléfonos IP y clientes SIP deben poder alcanzar la centralita por los puertos de telefonía:

| Uso | Puerto publicado en Umbrel | Protocolo |
|---|---:|---|
| Panel web | 8639 (proxy Umbrel) | HTTPS desde Umbrel |
| SIP | 5062 | UDP y TCP |
| SIP-TLS | 5063 | TCP y UDP |
| Audio RTP | 10000-10800 | UDP |

La imagen recibe SIP en el puerto interno 5060, aunque el host lo publica como 5062. La variable `EXTERNAL_SIP_PORT=5062` informa a MikoPBX de ese cambio.

Para llamadas desde fuera de la red local tendrás que configurar el reenvío de los puertos SIP y RTP en el router hacia la dirección IP local de Umbrel. También tendrás que configurar correctamente NAT/dirección externa en MikoPBX y comprobar los requisitos de tu operador SIP. No abras puertos que no vayas a utilizar.

**Seguridad:** el modo de red bridge de Docker tiene limitaciones para el cortafuegos integrado de MikoPBX. En esta adaptación se desactivan el cortafuegos y Fail2Ban internos para evitar dar una falsa sensación de protección. Protege el panel web mediante Umbrel, mantén el sistema actualizado y limita en el router/firewall el acceso a los puertos de telefonía. No expongas el panel de administración a Internet.

## Comprobaciones y limitaciones

- El paquete está preparado siguiendo la documentación oficial de Docker Compose de MikoPBX.
- No se ha probado todavía en un dispositivo Umbrel físico.
- Antes de usarlo con llamadas reales, comprueba el acceso web, el registro de un teléfono SIP, el audio en ambos sentidos y la configuración NAT.
- La compatibilidad efectiva de la imagen con la instalación concreta de Umbrel debe confirmarse durante la prueba.

## Documentación oficial

- Sitio web: https://www.mikopbx.com/
- Código y versiones: https://github.com/mikopbx/Core
- Guía Docker Compose: https://docs.mikopbx.com/mikopbx/english/setup/docker/running-mikopbx-using-docker-compose
