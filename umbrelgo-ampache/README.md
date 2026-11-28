# Ampache para UmbrelOS

Ampache es un servidor multimedia web para catalogar y reproducir música y vídeo desde el navegador y desde clientes compatibles. Esta instalación utiliza la imagen Docker oficial, que incluye Apache, PHP y MariaDB en el mismo contenedor.

## Versión y acceso

- Ampache: `8.4.0`
- Imagen: `ampache/ampache:8.4.0`
- Arquitectura: la imagen oficial publica variantes para AMD64 y ARM.
- Puerto interno: `80`
- Puerto de acceso en UmbrelGo: `8635`, gestionado por el proxy de UmbrelOS.

## Primer inicio

1. Instala Ampache desde la tienda UmbrelGo y abre la aplicación.
2. En la pantalla inicial, pulsa **Start Configuration** y continúa con el asistente.
3. En la configuración de la base de datos, utiliza el usuario administrativo `admin`.
4. La contraseña administrativa de MariaDB se genera automáticamente. Para consultarla, abre los registros del contenedor `umbrelgo-ampache_web_1` desde la herramienta de gestión de contenedores de Umbrel y busca la línea de conexión MySQL que muestra el arranque. La contraseña aparece después de `-p`.
5. En el asistente, marca la opción para crear el usuario de base de datos de Ampache y establece una contraseña para ese usuario.
6. Genera el archivo de configuración, crea tu usuario administrador de Ampache y completa el paso de actualización de la base de datos.
7. Inicia sesión con el usuario y la contraseña de Ampache que acabas de crear.

Las credenciales de MariaDB y las de acceso a Ampache son distintas. No confundas la contraseña de la base de datos con la de tu usuario administrador web.

## Añadir tu música

La carpeta multimedia persistente de esta instalación es:

```
${APP_DATA_DIR}/data/media
```

En Ampache, crea un catálogo de tipo música y utiliza **`/media`** como ruta dentro del contenedor. Puedes copiar música a la carpeta persistente indicada antes de crear o escanear el catálogo.

La biblioteca se monta en modo de solo lectura (`/media:ro`) para proteger los archivos originales. Las funciones que necesiten modificar o subir archivos directamente a esa carpeta no estarán disponibles con esta configuración.

Se ha activado `DISABLE_INOTIFYWAIT_CLEAN=1` para evitar que Ampache limpie automáticamente el catálogo si la carpeta multimedia no está disponible temporalmente.

## Almacenamiento persistente

Todos los datos de Ampache se guardan bajo `${APP_DATA_DIR}/data`:

- `config/`: configuración de Ampache.
- `mysql/`: base de datos MariaDB.
- `log/`: registros.
- `backup/`: copias de seguridad de la base de datos.
- `media/`: biblioteca musical y multimedia.

No elimines estas carpetas si quieres conservar la configuración, los usuarios, los catálogos y la base de datos.

## Seguridad y copias de seguridad

- Cambia/elige contraseñas robustas durante el asistente de instalación.
- No publiques el servicio directamente en Internet sin configurar antes HTTPS y medidas de seguridad adecuadas.
- Realiza copias de seguridad de toda la carpeta `data`. La copia SQL que Ampache genera no sustituye a la copia de configuración ni a la de los archivos multimedia.
- La biblioteca multimedia se mantiene en solo lectura para reducir el riesgo de modificaciones accidentales.

## Capturas

La galería permanece vacía hasta disponer de capturas reales de esta instalación en UmbrelOS. No se utilizan imágenes promocionales como si fueran capturas de la aplicación.
