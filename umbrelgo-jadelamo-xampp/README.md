# XAMPP para UmbrelOS

Entorno de desarrollo web con Apache 2.4, PHP 8.3, MariaDB y phpMyAdmin.

## Qué puedes hacer

- Alojar y probar páginas web y aplicaciones PHP.
- Administrar bases de datos MariaDB desde phpMyAdmin.
- Explorar la carpeta web y navegar por sus subcarpetas desde la página de inicio.
- Utilizar la carpeta htdocs de Umbrel para tus proyectos.

## Acceso

Abre **XAMPP** desde la pantalla principal de UmbrelOS. phpMyAdmin está disponible desde el acceso configurado para esta instalación.

## Archivos web

Los proyectos se sirven desde:

`/home/umbrel/umbrel/home/htdocs`

Crea o copia ahí tus carpetas y archivos PHP.

## Base de datos

La aplicación crea una base de datos inicial llamada `xampp` y un usuario `xampp`. La contraseña se gestiona mediante la variable segura `APP_PASSWORD` de Umbrel.

## Nota técnica

Esta aplicación ofrece un entorno compatible con el flujo de trabajo habitual de XAMPP, construido con contenedores separados de Apache/PHP, MariaDB y phpMyAdmin. No instala el paquete monolítico oficial de Apache Friends.

## Galería

Las capturas de la ficha de Umbrel se añadirán en `gallery/` cuando estén disponibles imágenes reales y verificadas de esta instalación.
