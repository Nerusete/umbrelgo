# JADELAMO WEBDEV

Servidor local de desarrollo para umbrelOS con Apache, PHP 8.3, MariaDB y phpMyAdmin.

## Qué instala

- Apache y PHP 8.3, accesibles desde el icono de la aplicación en Umbrel.
- La carpeta de proyectos existente de Umbrel: `/home/umbrel/umbrel/home/htdocs`, montada dentro del servidor en `/app`.
- MariaDB 11.4, con almacenamiento persistente en los datos de la aplicación.
- phpMyAdmin en el puerto `41065`.

## Acceso a phpMyAdmin

Abre en tu navegador:

`http://IP-DE-TU-UMBREL:41065`

Usuario administrador: `root`.

La contraseña es la contraseña generada para JADELAMO WEBDEV. Puedes consultarla en Umbrel, en los detalles o ajustes de credenciales de la aplicación.

## Conexión desde tus proyectos PHP

Usa estos datos de conexión desde otro contenedor o desde el servicio web de esta aplicación:

- Servidor: `db`
- Base de datos inicial: `webdev`
- Usuario: `webdev`
- Contraseña: la contraseña generada para JADELAMO WEBDEV (la misma que aparece en sus credenciales).

Ejemplo con PDO:

```php
$pdo = new PDO(
    'mysql:host=db;dbname=webdev;charset=utf8mb4',
    'webdev',
    'CONTRASEÑA_DE_JADELAMO_WEBDEV'
);
```

Sustituye el texto de contraseña por el valor mostrado en Umbrel.

## Importante

- La aplicación sirve los archivos que ya tengas en `htdocs`; no borra ni mueve esos proyectos.
- El puerto `41065` debe estar libre en Umbrel.
- No expongas phpMyAdmin directamente a Internet. Está pensado para uso en tu red local.
- Esta aplicación se publica como versión inicial; debe probarse en un Umbrel físico antes de considerarla verificada.
