# FileBrowser Quantum para UmbrelOS

Gestor de archivos web basado en FileBrowser Quantum 0.7.8-beta.

## Acceso

Abre **FileBrowser Quantum** desde el panel de UmbrelOS. El acceso al servicio
se realiza a través del proxy de Umbrel.

## Almacenamiento

La raíz de Umbrel se monta dentro del contenedor como `/storage`. La
configuración inicial habilita esa fuente para los usuarios y no crea
directorios personales automáticamente.

La base de datos y la configuración se guardan en los datos persistentes de
esta aplicación:

- `${APP_DATA_DIR}/data/database`
- `${APP_DATA_DIR}/data/config/config.yaml`

El servicio auxiliar `init_config` crea el archivo de configuración en la
primera instalación antes de iniciar FileBrowser. Si ya existe, no lo
sobrescribe.

## Imagen

`ghcr.io/gtsteffaniak/filebrowser:0.7.8-beta`

Esta versión se mantiene alineada con la instalación previa de FileBrowser
Quantum utilizada en este Umbrel. No se debe instalar simultáneamente otra
copia con el mismo identificador de aplicación.
