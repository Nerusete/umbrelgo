# Kolektor para UmbrelOS

Kolektor es un gestor autoalojado de colecciones numismáticas. Permite catalogar monedas y billetes, guardar fotografías y consultar la colección desde el ordenador o el móvil. Esta adaptación añade el idioma español y prepara los servicios para UmbrelOS 2.0.

## Versión y acceso

- Aplicación: Kolektor, basada en el código oficial fijado al commit `9cef3481ba3607316f92718814149b59b565551c`.
- Adaptación UmbrelGo: `1.0.0-es1`.
- Arquitectura: AMD64 y ARM64 (imagen base multi-arquitectura; pendiente de verificar el paquete publicado).
- Puerto interno: `8000`.
- Puerto de acceso en UmbrelOS: `8636`, a través del proxy integrado.

## Funciones

- Catálogo de monedas, billetes, fichas, conjuntos y otros objetos.
- Fotografías de anverso y reverso, o cara y dorso para billetes.
- Recorte y enderezado automáticos, conservando el archivo original.
- Datos generales: país, entidad emisora, región, periodo, facial, moneda, año, serie, tema, cantidad y conservación.
- Datos de monedas: diámetro, peso, grosor, forma, canto, composición, metal, ley, ceca, marca de ceca y tirada.
- Datos de billetes: dimensiones, soporte, número Pick, número de serie, bloque, plancha, firmas, impresor, marca de agua e hilo de seguridad.
- Referencias de catálogo, adquisición, venta, ubicación y notas.
- Filtros, estadísticas y mapa mundial de países representados.
- Interfaz web adaptable e instalable como PWA.

## Primer inicio

1. Instala Kolektor desde la tienda UmbrelGo.
2. Abre la aplicación.
3. En el asistente inicial, selecciona español.
4. Elige **Proteger con contraseña** y crea una cuenta con correo y una contraseña de al menos 10 caracteres.
5. Completa el asistente y empieza a añadir tus monedas y billetes.

Se recomienda proteger la aplicación con contraseña. El modo sin inicio de sesión permite que cualquier persona que alcance la dirección pueda consultar y modificar la colección; no debe exponerse a Internet.

## Servicios Docker

- `app`: interfaz web y API.
- `db`: PostgreSQL 17, con comprobación de disponibilidad antes de iniciar la aplicación.
- `worker`: procesa las imágenes en segundo plano.
- `init_config`: crea las carpetas y genera contraseñas y clave de sesión aleatorias en el primer inicio.
- `app_proxy`: acceso integrado de UmbrelOS.

## Almacenamiento persistente

Los datos se guardan bajo `${APP_DATA_DIR}/data`:

- `postgres/`: base de datos.
- `media/`: fotografías originales y procesadas.
- `secrets/`: contraseña interna de PostgreSQL y clave de firma de sesiones.

No borres estas carpetas ni los archivos de `secrets/`. La aplicación necesita las mismas claves para acceder a la base de datos y validar las sesiones. Incluye todo el directorio `data` en las copias de seguridad.

## Idioma

La adaptación incorpora español en el asistente inicial y en la configuración del idioma, además de las cadenas principales de la interfaz. Las entradas descriptivas que el usuario escriba en sus fichas no se traducen.

## Limitaciones importantes

- Kolektor es un catálogo, no un servicio de tasación: no determina automáticamente el valor de mercado, la autenticidad ni el grado de conservación.
- Los números de catálogo (KM, Pick y otros) se registran manualmente; no se consulta una base de datos numismática externa.
- No incluye multiusuario: está diseñado para una colección personal.
- La galería de UmbrelGo permanece vacía hasta disponer de capturas reales de una instalación comprobada.

## Actualización y copias

Antes de actualizar, realiza una copia de seguridad completa de `${APP_DATA_DIR}/data`. La base de datos y las imágenes deben respaldarse juntas. Comprueba periódicamente que puedes restaurar la copia.

## Proyecto original y licencia

- Proyecto original: https://github.com/marinfrankovic/Kolektor
- Licencia original: MIT.
- Adaptación para UmbrelOS: https://github.com/Nerusete/umbrelgo

Kolektor es un proyecto independiente de su autor original. Esta adaptación no implica afiliación ni soporte oficial por parte del desarrollador original.
