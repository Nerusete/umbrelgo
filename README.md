# UmbrelGo

Tienda comunitaria de aplicaciones e instaladores personalizados para **umbrelOS**.

## Aplicaciones disponibles

- **WEBDEV**: Apache, PHP 8.3, MariaDB y phpMyAdmin.
- **XAMPP**: entorno local compatible con el flujo de trabajo XAMPP, con Apache, PHP 8.3, MariaDB y phpMyAdmin.
- **FileBrowser Quantum**: gestor web de archivos con acceso al almacenamiento de Umbrel.

## Criterios para nuevas aplicaciones

- El campo `name` del manifiesto `umbrel-app.yml` debe mostrar únicamente el nombre del producto o aplicación. No se añadirán prefijos de marca, tienda o desarrollador (por ejemplo, JADELAMO).
- El campo `developer` identifica al creador o mantenedor y puede contener JADELAMO cuando corresponda.
- Siempre que exista, se utilizará el icono original de la aplicación o marca. No se crearán iconos genéricos o personalizados que sustituyan al logotipo original.
- Se mantendrá el identificador técnico `id` estable, aunque cambie el nombre visible de la aplicación.

## Añadir la tienda a UmbrelOS

En UmbrelOS, abre la sección **App Store / Community App Stores** y añade esta dirección:

```
https://github.com/Nerusete/umbrelgo
```

## Estructura

Cada aplicación se aloja en una carpeta en la raíz del repositorio. El nombre de la carpeta debe coincidir con el campo `id` de su archivo `umbrel-app.yml`, y ese identificador debe comenzar por `umbrelgo-`.

Cada aplicación normalmente incluye:

- `umbrel-app.yml`: nombre, descripción, versión e información de la aplicación.
- `docker-compose.yml`: servicios y configuración de Docker.
- `icon.svg` o el icono original indicado por el manifiesto.
- `README.md`: instrucciones específicas de la aplicación.

## Organización auxiliar

- `plantillas/`: documentación y modelos para nuevas aplicaciones.
- `recursos/`: recursos compartidos de la tienda, como iconos y gráficos.

## Importante

Las aplicaciones se añadirán y probarán individualmente. Que una aplicación aparezca en la tienda no significa que se haya verificado su instalación en un dispositivo Umbrel físico.
