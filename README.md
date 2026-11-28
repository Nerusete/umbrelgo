# UmbrelGo

Tienda comunitaria de aplicaciones e instaladores personalizados para **umbrelOS**.

## Aplicaciones disponibles

- **JADELAMO WEBDEV**: Apache, PHP 8.3, MariaDB y phpMyAdmin.
- **JADELAMO XAMPP**: entorno local compatible con el flujo de trabajo XAMPP, con Apache, PHP 8.3, MariaDB y phpMyAdmin.
- **FileBrowser Quantum**: gestor web de archivos con acceso al almacenamiento de Umbrel.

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
- `icon.svg` o el icono indicado por el manifiesto.
- `README.md`: instrucciones específicas de la aplicación.

## Organización auxiliar

- `plantillas/`: documentación y modelos para nuevas aplicaciones.
- `recursos/`: recursos compartidos de la tienda, como iconos y gráficos.

## Importante

Las aplicaciones se añadirán y probarán individualmente. Que una aplicación aparezca en la tienda no significa que se haya verificado su instalación en un dispositivo Umbrel físico.
