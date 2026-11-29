# Sun-Panel para UmbrelOS

Panel de inicio personalizable para reunir accesos directos, aplicaciones y servicios de tu servidor o NAS.

## Versión incluida

- Sun-Panel: `2.0.2` (versión estable)
- Imagen oficial: `hslr/sun-panel:2.0.2`
- Arquitectura: AMD64 y ARM (imagen multi-arquitectura)
- Puerto interno: `3002`
- Puerto de acceso en UmbrelGo: `8638`, gestionado por el proxy de UmbrelOS.

La versión 2.0.2 se publicó el 26 de noviembre de 2026. Incluye la nueva interfaz V2, traducción al español, widgets y microaplicaciones, personalización de la página de inicio y funciones de importación/exportación.

## Instalación y primer acceso

Instala Sun-Panel desde la tienda UmbrelGo. UmbrelOS abrirá la aplicación mediante su proxy integrado.

Credenciales iniciales oficiales:

- Usuario: `admin@sun.cc`
- Contraseña: `12345678`

**Seguridad:** cambia la contraseña inmediatamente después del primer acceso y no reutilices esa contraseña en otros servicios.

## Datos persistentes

La configuración se conserva en:

- `${APP_DATA_DIR}/conf` (montada en `/app/conf` dentro del contenedor).

No borres esta carpeta al actualizar: contiene la configuración y los datos de Sun-Panel.

## Integración con Docker

Por seguridad, esta adaptación no monta inicialmente `/var/run/docker.sock`. Sun-Panel funcionará como panel de navegación, pero las funciones que necesitan consultar o administrar contenedores Docker no estarán disponibles.

El socket de Docker concede al contenedor un acceso muy elevado al servidor. Si necesitas esa integración, debe añadirse expresamente al servicio `app` en `docker-compose.yml`:

```yaml
    volumes:
      - ${APP_DATA_DIR}/conf:/app/conf
      - /var/run/docker.sock:/var/run/docker.sock
```

Después habrá que recrear el contenedor. Activa esta integración solo si conoces y aceptas sus implicaciones de seguridad.

## Actualización y migración

La imagen está fijada a `2.0.2` para evitar cambios inesperados. Antes de actualizar, realiza una copia de seguridad de `${APP_DATA_DIR}/conf`.

Si vienes de una instalación antigua de Sun-Panel (v1.3.0 o anterior), consulta obligatoriamente las instrucciones oficiales de migración antes de reutilizar sus datos. Esta ficha de UmbrelGo crea una instalación independiente y no modifica ni elimina instalaciones anteriores.

## Documentación oficial

- [Documentación de Sun-Panel](https://doc.sun-panel.top/)
- [Registro de cambios de versiones estables](https://doc.sun-panel.top/zh_cn/update/update_log.html)
- [Imagen oficial en Docker Hub](https://hub.docker.com/r/hslr/sun-panel)
- [Repositorio oficial](https://github.com/hslr-s/sun-panel)

## Capturas

No se incluyen capturas hasta disponer de imágenes verificadas de esta versión V2 en funcionamiento. No se utilizan imágenes antiguas como si fueran capturas de la versión actual.
