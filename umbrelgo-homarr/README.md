# Homarr para UmbrelOS

Panel de control web para organizar accesos directos, aplicaciones, servicios y widgets en un único lugar.

## Versión incluida

- Homarr: `2.15.0`
- Imagen: `ghcr.io/homarr-labs/homarr:v2.14.0`
- Arquitectura prioritaria: AMD64
- Puerto interno: `7575`
- Puerto de acceso en UmbrelGo: `8634`, gestionado por el proxy de UmbrelOS.

## Instalación y primer acceso

Instala Homarr desde la tienda UmbrelGo. UmbrelOS abrirá la aplicación mediante su proxy integrado.

En el primer inicio, Homarr mostrará el asistente de configuración. Sigue sus pasos para crear el usuario administrador y preparar tu primer panel.

## Datos persistentes y cifrado

Toda la información de Homarr se guarda en:

- `${APP_DATA_DIR}/data`

La primera instalación genera una clave aleatoria de 32 bytes en:

- `${APP_DATA_DIR}/data/secret_encryption_key`

El archivo se conserva durante los reinicios y actualizaciones. No lo borres ni lo sustituyas: Homarr necesita la misma clave para descifrar los datos sensibles guardados en su base de datos. Inclúyelo en las copias de seguridad de la aplicación.

## Integración con Docker

Por seguridad, esta instalación no monta inicialmente `/var/run/docker.sock`. Homarr funciona como panel de accesos y widgets, pero no podrá descubrir ni consultar directamente los contenedores de Docker hasta que se habilite esa integración.

El socket de Docker concede al contenedor permisos muy elevados sobre el motor Docker del servidor. Si deseas activar las estadísticas y el descubrimiento de contenedores, debe añadirse expresamente el montaje siguiente al servicio `web` en `docker-compose.yml`:

```yaml
    volumes:
      - ${APP_DATA_DIR}/data:/appdata
      - /var/run/docker.sock:/var/run/docker.sock
```

Después habrá que recrear el contenedor. No se recomienda habilitarlo si solo necesitas accesos directos y widgets que no dependan de Docker.

## Actualización

La imagen está fijada a la versión `v2.14.0` para evitar cambios inesperados de versión. Antes de actualizar Homarr a otra versión principal, realiza una copia de seguridad completa de `${APP_DATA_DIR}/data`, incluida la clave de cifrado. Consulta las notas oficiales de Homarr para conocer posibles cambios de base de datos.

## Capturas

La galería está vacía hasta disponer de capturas reales de esta instalación en UmbrelOS. No se incluyen imágenes promocionales como si fueran capturas de la aplicación.
