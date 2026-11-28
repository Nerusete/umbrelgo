# OpenNumismat para UmbrelOS

OpenNumismat Web es el visor web oficial de las colecciones creadas con OpenNumismat. Permite consultar la colección desde un navegador de ordenador, móvil o tableta.

**Importante:** este componente web es un visor, no el programa completo de catalogación. No permite crear ni editar monedas o billetes. Para introducir y modificar piezas se utiliza OpenNumismat de escritorio (Windows, macOS o Linux); después se copia el archivo de colección al servidor Umbrel para consultarlo desde cualquier navegador.

## Versión y acceso

- Aplicación: OpenNumismat Web.
- Versión del visor: 0.9.0.
- Imagen oficial: `ghcr.io/opennumismat/opennumismatweb:latest`.
- Arquitectura: la imagen oficial se utiliza directamente; la disponibilidad AMD64 depende de la publicación upstream.
- Puerto interno: `8000`.
- Puerto de acceso en UmbrelOS: `8637`, a través del proxy integrado.
- Idioma: incluye español en el proyecto oficial.

## Funciones

- Consulta de colecciones OpenNumismat desde navegador.
- Visualización de monedas, datos numismáticos y fotografías.
- Filtros, búsqueda y resúmenes.
- Acceso desde ordenador, móvil y tableta.
- Acceso al servidor protegido mediante una clave API generada automáticamente.

## Primer inicio y clave de acceso

1. Instala OpenNumismat desde la tienda UmbrelGo.
2. Abre la aplicación desde Umbrel.
3. En la configuración del servidor de la aplicación, introduce la clave API.
4. La clave se encuentra en el servidor en:

   `/home/umbrel/umbrel/app-data/umbrelgo-opennumismat/data/secrets/api_key`

   Puedes consultarla desde la terminal de Umbrel con:

   ```bash
   sudo cat /home/umbrel/umbrel/app-data/umbrelgo-opennumismat/data/secrets/api_key
   ```

5. Guarda la configuración del servidor en la aplicación web.

La clave se genera automáticamente durante el primer inicio y se conserva entre reinicios. No la compartas ni publiques capturas donde aparezca.

## Cómo cargar una colección

1. Instala OpenNumismat de escritorio desde su web oficial: https://opennumismat.github.io/
2. Crea o abre tu colección en el ordenador.
3. Cierra OpenNumismat y copia el archivo de base de datos `.db` a esta carpeta de Umbrel:

   `/home/umbrel/umbrel/app-data/umbrelgo-opennumismat/data/collections/`

4. Puedes copiarlo con FileBrowser Quantum o mediante una carpeta compartida.
5. Actualiza la página de OpenNumismat Web y selecciona el archivo.

El servidor monta las colecciones en **solo lectura** para evitar que el visor modifique o dañe los archivos originales. Cuando actualices la colección desde el programa de escritorio, vuelve a copiar el archivo actualizado al servidor.

## Servicios Docker

- `app`: visor web oficial y API.
- `init_config`: crea las carpetas y genera una clave API aleatoria en el primer inicio.
- `app_proxy`: acceso integrado de UmbrelOS.

## Almacenamiento persistente

Los datos se guardan bajo `${APP_DATA_DIR}/data`:

- `collections/`: archivos de colección `.db` de OpenNumismat.
- `secrets/api_key`: clave privada de acceso a la API.

No elimines la carpeta `secrets` ni el archivo `api_key`; la aplicación necesita la misma clave para autorizar el acceso.

## Limitaciones

- Es un visor web: la edición y catalogación se realizan con el programa de escritorio.
- La colección se sirve en modo de solo lectura.
- No se incluyen bases de datos de ejemplo ni colecciones inventadas.
- La galería de la tienda utiliza capturas oficiales del proyecto original, no capturas de una instalación probada en Umbrel.
- La instalación en un dispositivo Umbrel físico todavía debe comprobarse.

## Proyecto original y licencia

- Web oficial: https://opennumismat.github.io/
- Visor web: https://github.com/OpenNumismat/OpenNumismatWeb
- Licencia: GNU GPL-3.0.

Esta adaptación no implica afiliación ni soporte oficial por parte del desarrollador original.
