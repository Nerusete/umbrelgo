# UmbrelGo

Tienda comunitaria de aplicaciones e instaladores personalizados para **umbrelOS**.

## Aplicaciones disponibles

- **XAMPP**: entorno local de desarrollo web con Apache, PHP 8.3, MariaDB y phpMyAdmin.
- **FileBrowser Quantum**: gestor web de archivos con acceso al almacenamiento de Umbrel.
- **Homarr**: panel de control web para organizar accesos directos, aplicaciones, servicios y widgets.
- **Sun-Panel**: página de inicio personalizable para reunir accesos directos, aplicaciones, servidores y servicios.
- **Navidrome**: servidor personal de música en streaming, compatible con clientes Subsonic y OpenSubsonic.
- **Ampache**: servidor multimedia web para catalogar y reproducir música y vídeo desde el navegador y clientes compatibles.
- **Kolektor**: catálogo personal de monedas y billetes con fotografías, fichas numismáticas, estadísticas y mapa de países.
- **OpenNumismat**: visor web para consultar desde el navegador colecciones creadas con el programa de escritorio OpenNumismat.
- **MikoPBX**: centralita telefónica IP basada en Asterisk para gestionar extensiones, llamadas, colas y menús de voz.
- **FreePBX**: plataforma de centralita IP basada en Asterisk, empaquetada con una imagen Docker comunitaria y MariaDB.
- **Appwrite**: plataforma backend autoalojada con autenticación, bases de datos, almacenamiento, funciones, mensajería y tiempo real. Requiere completar el asistente oficial tras instalarla.

## Estándar de presentación de aplicaciones

Todas las aplicaciones de UmbrelGo deben tener una ficha cuidada en la tienda:

- **Nombre visible:** únicamente el nombre oficial del producto; nunca añadir prefijos como JADELAMO.
- **Desarrollador:** indicar el creador o mantenedor real. JADELAMO solo se usará cuando corresponda.
- **Icono:** utilizar el logotipo oficial de la aplicación, preferiblemente desde una fuente oficial y estable.
- **Tagline:** resumen breve y claro de lo que hace la aplicación.
- **Descripción:** explicar en español su utilidad, funciones principales y particularidades de la versión empaquetada para Umbrel.
- **Galería:** preparar entre 2 y 4 capturas reales de la aplicación. Preferencia por imágenes PNG/JPG de 1440 × 900 o proporción similar, legibles y sin datos privados.
- **Autenticidad:** no presentar imágenes promocionales de otra interfaz, maquetas ni imágenes generadas como capturas reales. Si todavía no hay capturas verificadas, usar `gallery: []` hasta obtenerlas.
- **Capturas:** guardar los archivos en la carpeta `gallery/` de cada aplicación y declararlos en el campo `gallery` del manifiesto.

## Criterios técnicos

- Aplicaciones compatibles con umbrelOS 2.0.
- Priorizar AMD64 cuando la aplicación y sus imágenes Docker lo permitan.
- Mantener estable el identificador técnico `id`; no cambiarlo para modificar el nombre visible.
- Documentar puertos, almacenamiento, credenciales, dependencias y particularidades.
- Revisar los manifiestos y archivos Docker Compose antes de publicar.
- No afirmar que una aplicación está probada en Umbrel físico si no se ha realizado esa prueba.

## Añadir la tienda a UmbrelOS

En UmbrelOS, abre **App Store / Community App Stores** y añade:

```
https://github.com/Nerusete/umbrelgo
```

## Estructura

Cada aplicación se aloja en una carpeta en la raíz del repositorio. El nombre de la carpeta debe coincidir con el campo `id` de su archivo `umbrel-app.yml`, y ese identificador debe comenzar por `umbrelgo-`.

Cada aplicación normalmente incluye:

- `umbrel-app.yml`: nombre, descripción, galería e información de la aplicación.
- `docker-compose.yml`: servicios y configuración de Docker.
- Icono oficial o URL del icono.
- `gallery/`: capturas reales de la aplicación, cuando estén disponibles.
- `README.md`: instrucciones específicas de la aplicación.

## Organización auxiliar

- `plantillas/`: modelos y normas para crear nuevas aplicaciones.
- `recursos/`: recursos compartidos de la tienda.

## Importante

Las aplicaciones se añadirán y revisarán individualmente. Que una aplicación aparezca en la tienda no significa que se haya verificado su instalación en un dispositivo Umbrel físico.
