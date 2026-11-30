# Navidrome para UmbrelOS

Servidor personal de música para organizar y reproducir una colección musical desde el navegador y aplicaciones compatibles.

## Versión incluida

- Navidrome: `0.65.0`
- Imagen Docker: `deluan/navidrome:0.64.2`
- Arquitectura: AMD64 (imagen oficial multi-arquitectura)
- Puerto interno: `4533`
- Puerto de acceso de UmbrelGo: `8635`, gestionado por el proxy de UmbrelOS.

## Biblioteca musical

Esta adaptación utiliza la carpeta musical que ya está presente en el disco externo de 2 TB:

- Ruta en Umbrel: `${UMBREL_ROOT}/external/2T/Contenidos/Musica`
- Ruta dentro del contenedor: `/music`

La biblioteca se monta en modo de solo lectura (`:ro`). Navidrome podrá leer e indexar las canciones, pero no modificar ni borrar los archivos originales.

**Importante:** el disco externo debe estar conectado y montado en Umbrel antes de iniciar la aplicación. Si la carpeta no existe o el nombre de alguna carpeta cambia, habrá que adaptar el volumen en `docker-compose.yml`.

## Datos y permisos

La base de datos, caché y demás datos persistentes se guardan en:

- `${APP_DATA_DIR}/data`

El contenedor ejecuta Navidrome con el usuario y grupo `1000:1000`. Un servicio de inicialización prepara el directorio de datos con esos permisos. La cuenta debe tener permiso de lectura sobre la biblioteca musical.

No se modifica la propiedad ni los permisos de los archivos del disco externo.

## Primer inicio

1. Instala Navidrome desde la tienda UmbrelGo.
2. Espera a que termine el primer arranque y el escaneo de la biblioteca.
3. Abre Navidrome desde el icono de la aplicación en Umbrel.
4. En el primer acceso, crea el usuario administrador y su contraseña.
5. Comprueba que aparecen tus artistas, álbumes y canciones.

El primer escaneo puede tardar dependiendo del tamaño de la colección.

## Compatibilidad con clientes

Navidrome es compatible con clientes musicales que utilizan los protocolos Subsonic y OpenSubsonic. Cada cliente puede requerir la dirección del servidor, el nombre de usuario y la contraseña que hayas creado.

## Seguridad y convivencia con otras instalaciones

- Esta aplicación tiene el identificador independiente `umbrelgo-navidrome`.
- Utiliza su propio directorio de datos.
- El acceso web se realiza a través del proxy de UmbrelOS en el puerto de aplicación `8635`; el servicio escucha internamente en `4533`.
- No publica directamente el puerto 4533 en el host.
- No utiliza ni altera los datos de otra instalación de Navidrome.

Si ya tienes otra instancia de Navidrome, ambas pueden leer la misma biblioteca musical, pero tendrán bases de datos, usuarios y ajustes independientes. No instales esta versión encima de la existente ni borres los datos de la instalación anterior.

## Actualización

La imagen está fijada a la versión `0.64.2`. Antes de actualizar a una versión posterior, consulta las notas oficiales de Navidrome y realiza una copia de seguridad de `${APP_DATA_DIR}/data`.

## Capturas

La galería permanece vacía hasta disponer de capturas reales de esta adaptación funcionando en UmbrelOS.
