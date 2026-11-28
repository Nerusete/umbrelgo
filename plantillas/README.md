# Plantillas de UmbrelGo

Aquí guardaremos los modelos para crear nuevas aplicaciones compatibles con umbrelOS.

## Requisitos de cada ficha

Cada nueva aplicación debe incluir en `umbrel-app.yml`:

- Nombre oficial, sin prefijos como JADELAMO.
- Tagline breve y descripción completa en español.
- Icono oficial de la aplicación.
- Desarrollador y enlaces oficiales.
- Versión, puerto, dependencias y notas de versión.
- Campo `gallery` con entre 2 y 4 capturas reales cuando estén disponibles. Mientras no existan capturas verificadas, usar `gallery: []`.

## Galería de imágenes

- Crear una carpeta `gallery/` dentro de la carpeta de la aplicación.
- Usar capturas reales de la versión o interfaz que se instala.
- Preferir PNG/JPG de 1440 × 900, nítidas y sin información privada.
- Declarar los nombres de archivo en `gallery` del manifiesto.
- No utilizar imágenes generadas o promocionales de otra edición como si fueran capturas de la aplicación empaquetada.

Consulta `GUIA-FICHAS.md` para el procedimiento completo.
