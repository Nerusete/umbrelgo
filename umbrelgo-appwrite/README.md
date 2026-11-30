# Appwrite para UmbrelOS

Adaptación de Appwrite **2.7.2** para UmbrelOS 2.0 y arquitectura AMD64.

Appwrite reúne servicios backend para aplicaciones web y móviles:

- **Autenticación:** registro, inicio de sesión, sesiones y proveedores OAuth.
- **Bases de datos:** bases de datos, tablas, documentos, consultas e índices.
- **Almacenamiento:** archivos, permisos y vistas previas.
- **Funciones:** ejecución de código en contenedores aislados.
- **Tiempo real:** suscripciones a cambios y eventos.
- **Mensajería:** correo electrónico, SMS y notificaciones push.
- **Sites:** alojamiento de aplicaciones y sitios web.

## Requisitos

La documentación oficial indica como mínimo:

- 2 núcleos de CPU.
- 4 GB de memoria RAM.
- 2 GB de memoria swap.
- Docker y Docker Compose v2.

Appwrite despliega numerosos contenedores y puede consumir bastantes recursos. En equipos con poca memoria puede tardar en iniciar o funcionar con lentitud.

## Primera instalación

La primera instalación se realiza con el asistente oficial. No basta con instalar la ficha desde la tienda: hay que completar estos pasos.

1. Instala Appwrite desde la tienda de aplicaciones de Umbrel.
2. Entra por SSH en tu Umbrel o abre un terminal.
3. Ejecuta este comando para consultar el registro del instalador y localizar la dirección o clave temporal que muestra:

   ```bash
   sudo docker logs umbrelgo-appwrite-installer
   ```

4. Desde un equipo conectado a la misma red local, abre:

   ```
   http://192.168.1.162:20080
   ```

5. Introduce la clave temporal que aparece en el registro del instalador, si el asistente la solicita.
6. En el asistente configura:
   - **Hostname:** `192.168.1.162`
   - **HTTPS:** desactivado para el acceso local inicial.
   - **Database:** PostgreSQL.
   - **HTTP port:** `20081`
   - **HTTPS port:** `20443`
   - **Workers:** Combined, si aparece la selección de topología.
7. Crea la cuenta administradora con tu propio correo y una contraseña segura.
8. Revisa los datos y pulsa **Install**.

Los puertos 20081 y 20443 evitan ocupar los puertos 80 y 443 que puede utilizar Umbrel. La integración con el proxy de Umbrel se realiza a través de la red interna `umbrel_main_network`.

Cuando finalice el asistente, el instalador dejará de ser necesario. La consola de Appwrite quedará disponible desde el acceso de la aplicación en Umbrel, normalmente en:

```
http://192.168.1.162:8641
```

El puerto 20080 se utiliza únicamente durante la instalación inicial. No lo publiques en Internet ni configures un reenvío de ese puerto en el router. Está limitado a la dirección LAN indicada en el archivo Compose.

> Si la dirección IP de tu Umbrel cambia, tendrás que actualizar la dirección de acceso y la línea de publicación del puerto 20080 en `docker-compose.yml` antes de reinstalar el asistente.

## Funciones y acceso a Docker

Para que Appwrite pueda ejecutar funciones, su instalador necesita acceso a:

```
/var/run/docker.sock
```

El instalador oficial utiliza ese acceso para crear los servicios de Appwrite y sus contenedores de ejecución. El socket Docker concede privilegios muy elevados sobre el servidor: úsalo únicamente con una instalación de Appwrite de confianza y protege la cuenta administradora.

La ejecución de funciones está incluida en la instalación oficial. Para publicar funciones o sitios con dominios propios será necesario configurar también los dominios DNS correspondientes; la dirección IP local por sí sola no proporciona subdominios públicos.

## Persistencia y datos

- Configuración y archivos generados por el asistente: `${APP_DATA_DIR}/data/appwrite`.
- Bases de datos y ficheros de Appwrite: volúmenes Docker persistentes creados por la instalación oficial.
- Funciones y entornos de ejecución: volúmenes Docker administrados por Appwrite.

No elimines los volúmenes Docker si quieres conservar proyectos, usuarios, bases de datos o archivos.

## Puertos

| Puerto | Uso |
|---|---|
| 8641 | Acceso a Appwrite mediante el proxy de Umbrel |
| 20080 | Asistente de instalación inicial, solo en la LAN |
| 20081 | Puerto HTTP propio de Appwrite |
| 20443 | Puerto HTTPS propio de Appwrite |

Los puertos 20081 y 20443 se configuran en el asistente. La aplicación utiliza el proxy interno de Umbrel para el acceso habitual.

## Actualizaciones

La versión de Appwrite queda fijada a 2.7.2. Antes de actualizar, realiza una copia de seguridad de las bases de datos y de los volúmenes persistentes y sigue el procedimiento oficial de migración.

Documentación oficial: https://appwrite.io/docs/advanced/self-hosting/installation

## Estado de verificación

Los archivos de esta adaptación se han preparado para UmbrelOS 2.0. No se ha ejecutado una instalación real en un dispositivo Umbrel, por lo que la integración debe considerarse pendiente de prueba física.
