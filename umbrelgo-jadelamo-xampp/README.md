# JADELAMO XAMPP para UmbrelOS

Entorno de desarrollo web con Apache, PHP 8.3, MariaDB 11.4 y phpMyAdmin.

## Acceso

- **Web / Apache:** abre JADELAMO XAMPP desde UmbrelOS.
- **phpMyAdmin:** http://IP-DE-TU-UMBREL:41062

## Archivos web

Los proyectos se sirven desde:

`/home/umbrel/umbrel/home/htdocs`

Crea o copia ahí tus carpetas y archivos PHP.

## Base de datos

La aplicación crea una base de datos inicial llamada `xampp` y un usuario `xampp`. La contraseña se gestiona mediante la variable segura `APP_PASSWORD` de Umbrel.

## Nota técnica

Esta aplicación ofrece un entorno compatible con el flujo de trabajo habitual de XAMPP, construido con contenedores separados de Apache/PHP, MariaDB y phpMyAdmin. No instala el paquete monolítico oficial de Apache Friends.
