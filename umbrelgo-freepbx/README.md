# FreePBX para UmbrelOS

Centralita telefónica IP basada en Asterisk, administrada desde el navegador.

## Versión y componentes

- FreePBX: 17 (imagen comunitaria)
- Imagen: `blacksunsolutions/freepbx:latest`
- Base de datos: MariaDB 10.11
- Arquitectura objetivo: AMD64; comprobar la arquitectura publicada por la imagen antes de instalar
- Panel web: puerto interno `80/tcp`, servido mediante el proxy de UmbrelOS
- Puerto de acceso en UmbrelGo: `8640`
- SIP: `5060/udp` y `5060/tcp`
- IAX2: `4569/udp`
- RTP: `20001-21000/udp`

## Aviso sobre la imagen

Sangoma publica el instalador oficial de FreePBX 17 para Debian 12 y una ISO, pero no ofrece una imagen Docker oficial soportada. Esta aplicación utiliza la imagen comunitaria `blacksunsolutions/freepbx`. El mantenedor publica un ejemplo de Docker Compose, pero no proporciona una garantía de compatibilidad con UmbrelOS ni una política de actualización suficientemente detallada.

La etiqueta `latest` puede cambiar. Antes de usar esta centralita en producción, conviene fijar una etiqueta o digest comprobado y validar la restauración de los datos.

## Primer acceso

1. Instala FreePBX desde UmbrelGo.
2. Abre la aplicación desde Umbrel.
3. Completa el asistente inicial de FreePBX si aparece.
4. Crea una cuenta de administrador y una contraseña única.
5. No expongas el panel de administración directamente a Internet.

Las contraseñas de la base de datos incluidas inicialmente en el Compose son valores provisionales de esta adaptación. Antes de un uso real, sustitúyelas por contraseñas robustas y coherentes en los dos servicios. No son las credenciales de acceso al panel web.

## Almacenamiento persistente

La base de datos se guarda en `${APP_DATA_DIR}/mariadb` y las grabaciones en `${APP_DATA_DIR}/recordings`. Los directorios de sistema de Asterisk y FreePBX (`/var/lib/asterisk`, `/etc/asterisk`, `/usr/lib64/asterisk`, `/var/log/asterisk` y `/var/www/html`) utilizan volúmenes Docker persistentes declarados en Compose.

No elimines estos datos ni los volúmenes al actualizar o reinstalar.

## Red y configuración de telefonía

Esta adaptación publica SIP en el puerto 5060 y RTP en el rango 20001-21000/UDP para evitar solaparlo con el rango RTP publicado por la instalación MikoPBX de UmbrelGo.

Después del primer arranque, entra en los ajustes SIP de Asterisk/FreePBX y configura el rango RTP como:

- Inicio: `20001`
- Fin: `21000`

Comprueba que Asterisk escucha en ese mismo rango. Si la imagen no permite cambiarlo desde la interfaz, no des por funcional el audio hasta ajustar su configuración y verificarlo.

Para recibir llamadas desde Internet tendrás que configurar el reenvío de SIP y RTP en el router hacia la IP local de Umbrel, además de configurar correctamente la dirección externa/NAT y las reglas del operador SIP. No abras puertos innecesarios. Usa contraseñas fuertes para todas las extensiones y desactiva las llamadas SIP anónimas.

## Seguridad y limitaciones

- Imagen Docker de terceros, no oficial de Sangoma.
- La configuración de red, NAT, RTP y seguridad debe revisarse antes de conectar teléfonos reales.
- No se ha probado todavía en un dispositivo Umbrel físico.
- No se debe considerar lista para producción hasta verificar acceso web, registro SIP, audio bidireccional, llamadas entrantes/salientes y persistencia tras reiniciar.
- La base de datos y la aplicación deben arrancar correctamente; si el asistente inicial no aparece o el panel no responde, consulta los registros de ambos contenedores antes de continuar.

## Fuentes

- FreePBX oficial: https://www.freepbx.org/
- Instalación oficial FreePBX 17: https://www.freepbx.org/downloads/
- Imagen comunitaria y ejemplo Compose: https://hub.docker.com/r/blacksunsolutions/freepbx
- Proyecto de la imagen: https://github.com/scorpionukr/Docker-FreePBX
