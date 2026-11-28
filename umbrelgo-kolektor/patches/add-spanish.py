#!/usr/bin/env python3
"""Añade español a la interfaz de Kolektor sin alterar sus modelos de datos."""
from pathlib import Path
import json
import sys

root = Path(sys.argv[1])
translations = {
  "nav.collection":"Colección","nav.map":"Mapa","nav.stats":"Estadísticas","nav.settings":"Ajustes","nav.logout":"Cerrar sesión",
  "action.save":"Guardar","action.saving":"Guardando…","action.cancel":"Cancelar","action.delete":"Eliminar","action.add":"Añadir","action.addItem":"Añadir pieza","action.back":"Volver","action.retry":"Reintentar","action.confirmDelete":"¿Eliminar definitivamente?","action.continue":"Continuar",
  "common.loading":"Cargando…","common.none":"Ninguno","common.yes":"Sí","common.no":"No","common.all":"Todos","common.unknown":"Desconocido","common.error":"Se ha producido un error","common.offline":"Sin conexión. Los cambios están en cola.",
  "setup.title":"Bienvenido a Kolektor","setup.intro":"Elige cómo quieres acceder a la aplicación. Puedes cambiarlo más adelante en Ajustes.","setup.password.title":"Proteger con contraseña","setup.password.hint":"Recomendado si se puede acceder a la aplicación desde fuera de tu red doméstica.","setup.open.title":"Sin inicio de sesión","setup.open.hint":"Cualquier persona que pueda acceder a esta dirección podrá ver y modificar la colección. Úsalo solo en una red local de confianza.","setup.email":"Correo electrónico","setup.password":"Contraseña","setup.passwordRule":"Al menos 10 caracteres.","setup.language":"Idioma de la interfaz","setup.submit":"Empezar a catalogar","setup.openWarning":"Sin inicio de sesión, cualquier persona de tu red podrá modificar la colección. ¿Continuar?",
  "login.title":"Iniciar sesión","login.email":"Correo electrónico","login.password":"Contraseña","login.submit":"Entrar","login.failed":"Correo electrónico o contraseña incorrectos","login.throttled":"Demasiados intentos. Espera unos minutos.",
  "collection.title":"Colección","collection.empty":"Todavía no hay piezas. Añade la primera.","collection.search":"Buscar","collection.results":"{count} piezas","collection.filters":"Filtros","collection.clearFilters":"Borrar filtros",
  "item.kind":"Tipo","item.kind.coin":"Moneda","item.kind.banknote":"Billete","item.kind.token":"Ficha","item.kind.set":"Conjunto","item.kind.other":"Otro",
  "item.status":"Estado","item.status.owned":"En colección","item.status.wish":"Deseado","item.status.ordered":"Encargado","item.status.duplicate":"Duplicado","item.status.for_sale":"En venta","item.status.sold":"Vendido","item.status.missing":"Extraviado",
  "item.section":"Datos de la pieza","item.title":"Nombre","item.country":"País","item.noCountry":"Sin país","country.search":"Escribe para buscar","item.mapCountry":"País en el mapa","item.issuer":"Entidad emisora","item.region":"Región","item.period":"Periodo","item.ruler":"Monarca o gobernante","item.denomination":"Valor facial","item.currency":"Unidad monetaria","item.year":"Año","item.yearText":"Año tal como aparece","item.series":"Serie","item.subject":"Motivo","item.quantity":"Cantidad","item.grade":"Conservación","item.gradeScale":"Escala de conservación","item.grader":"Empresa certificadora","item.certNumber":"Número de certificado","item.rarity":"Rareza","item.condition":"Notas sobre el estado","item.storage":"Ubicación","item.slot":"Compartimento","item.barcode":"Código de barras","item.notes":"Notas","item.features":"Características","item.tags":"Etiquetas","item.completeness":"Completitud",
  "coin.section":"Datos de la moneda","coin.diameter":"Diámetro (mm)","coin.weight":"Peso (g)","coin.thickness":"Grosor (mm)","coin.shape":"Forma","coin.edge":"Canto","coin.edgeLettering":"Leyenda del canto","coin.dieAxis":"Orientación de cuños","coin.composition":"Composición","coin.material":"Metal","coin.fineness":"Ley","coin.mint":"Ceca","coin.mintmark":"Marca de ceca","coin.mintage":"Tirada","coin.quality":"Calidad de acuñación",
  "note.section":"Datos del billete","note.width":"Ancho (mm)","note.height":"Alto (mm)","note.substrate":"Soporte","note.pick":"Número Pick","note.serial":"Número de serie","note.serialPrefix":"Prefijo de serie","note.serialSuffix":"Sufijo de serie","note.block":"Bloque","note.plate":"Plancha","note.replacement":"Billete de reemplazo","note.signatures":"Combinación de firmas","note.signatories":"Firmantes","note.printer":"Imprenta","note.watermark":"Marca de agua","note.thread":"Hilo de seguridad","note.overprint":"Sobrecarga","note.seriesYear":"Año de serie",
  "money.acquisition":"Adquisición","money.disposal":"Venta","money.date":"Fecha","money.price":"Precio","money.commission":"Comisión","money.currency":"Moneda","money.counterparty":"Interlocutor","money.place":"Lugar","money.info":"Notas",
  "catalog.section":"Referencias de catálogo","catalog.name":"Catálogo","catalog.number":"Número",
  "images.section":"Fotografías","images.add":"Añadir fotografía","images.role":"Cara","images.role.obverse":"Anverso","images.role.reverse":"Reverso","images.role.face":"Anverso","images.role.back":"Reverso","images.role.edge":"Canto","images.role.watermark":"Marca de agua","images.role.detail":"Detalle","images.role.certificate":"Certificado","images.role.other":"Otra","images.pending":"Procesando…","images.failed":"Error al procesar","images.retake":"Volver a fotografiar","images.addPhoto":"Añadir fotografía","images.original":"Original","images.uploading":"Subiendo…","images.blurry":"La fotografía parece borrosa. ¿Quieres utilizarla de todos modos?","images.queued":"En cola. Se subirá cuando vuelva la conexión.","images.fromFile":"Desde este dispositivo","images.fromUrl":"Desde un enlace","images.urlPlaceholder":"https://ejemplo.com/moneda.jpg","images.addLink":"Obtener","images.linkFailed":"No se ha podido utilizar ese enlace","images.previous":"Fotografía anterior","images.next":"Fotografía siguiente","images.close":"Cerrar","images.zoomIn":"Ampliar","images.zoomOut":"Reducir","images.zoomReset":"Ajustar a la pantalla",
  "new.stepPhotos":"Fotografías","new.stepDetails":"Datos","new.photosHint":"Cada pieza comienza con dos fotografías. Colócala sobre un fondo liso y ocupa el encuadre.","new.detailsHint":"Solo los datos esenciales. Puedes completar el resto más adelante.","new.needBothPhotos":"Añade las dos fotografías para continuar.","new.missingFields":"Se necesitan el nombre, el país, la moneda y el valor facial.","new.camera":"Hacer una fotografía","new.choose":"Elegir fotografía","new.replace":"Sustituir","new.next":"Siguiente","new.create":"Añadir a la colección","new.creating":"Añadiendo…","new.uploadFailed":"La pieza se ha guardado, pero no se ha podido subir una fotografía. Añádela de nuevo más abajo.","new.yearOptional":"Año (opcional)",
  "map.title":"Mapa mundial","map.covered":"{covered} de {total} países","map.legend":"Piezas por país","map.noData":"Todavía no hay países",
  "stats.title":"Estadísticas","stats.items":"Referencias","stats.pieces":"Piezas","stats.coins":"Monedas","stats.banknotes":"Billetes","stats.countries":"Países","stats.images":"Fotografías","stats.years":"Intervalo de años","stats.spend":"Gasto","stats.completeness":"Completitud media",
  "settings.title":"Ajustes","settings.tab.general":"General","settings.tab.fields":"Campos de las piezas","settings.tab.access":"Acceso","settings.tab.about":"Acerca de","settings.saved":"Guardado","settings.appearance":"Idioma y apariencia","settings.appearance.hint":"Cambia los menús y las etiquetas. Los datos que hayas escrito en tus piezas no se modifican.","settings.profile":"Tu perfil","settings.language":"Idioma de la interfaz","settings.language.en":"Inglés","settings.language.hr":"Croata","settings.language.es":"Español","settings.theme":"Apariencia","settings.theme.system":"Según el sistema","settings.theme.light":"Claro","settings.theme.dark":"Oscuro","settings.displayName":"Nombre para mostrar","settings.displayName.hint":"Aparece en la barra superior. Déjalo vacío para utilizar tu correo electrónico.","settings.fields":"Campos de la ficha","settings.fields.hint":"Desmarca los campos que nunca utilizas para ocultarlos. No se elimina ningún dato; puedes volver a mostrarlos cuando quieras.","settings.fields.shown":"{shown} de {total} visibles","settings.fields.always":"Siempre visibles","settings.fields.alwaysHint":"El tipo, estado, nombre, país, valor facial, unidad monetaria y año siempre aparecen en cada pieza.","settings.fields.showAll":"Mostrar todos","settings.fields.hideAll":"Ocultar todos","settings.access":"Acceso","settings.access.password":"Se requiere contraseña","settings.access.open":"Sin inicio de sesión","settings.access.switchToOpen":"Desactivar el inicio de sesión","settings.access.switchToPassword":"Exigir contraseña","settings.access.openWarning":"Cualquier persona que pueda acceder a esta dirección podrá modificar tu colección.","settings.changePassword":"Cambiar contraseña","settings.currentPassword":"Contraseña actual","settings.newPassword":"Nueva contraseña","settings.passwordChanged":"Contraseña cambiada","settings.about":"Acerca de","settings.about.signedIn":"Sesión iniciada como","settings.about.autocrop":"Recorte automático","settings.about.maxUpload":"Fotografía máxima","settings.about.tls":"Conexión mediante HTTPS"
}

i18n = root / "frontend/src/i18n/dictionaries.ts"
s = i18n.read_text()
s = s.replace('export type Language = "en" | "hr";', 'export type Language = "en" | "hr" | "es";')
s = s.replace('export const LANGUAGES: Language[] = ["en", "hr"];', 'export const LANGUAGES: Language[] = ["en", "hr", "es"];')
s = s.replace('"settings.language.hr": "Croatian",', '"settings.language.hr": "Croatian",\n  "settings.language.es": "Spanish",')
s = s.replace('"settings.language.hr": "Hrvatski",', '"settings.language.hr": "Hrvatski",\n  "settings.language.es": "Španjolski",')
marker = "export type TranslationKey = keyof typeof en;"
if marker not in s:
    raise SystemExit("No se encuentra el punto de inserción del diccionario")
block = "const es: Partial<Record<keyof typeof en, string>> = " + json.dumps(translations, ensure_ascii=False, indent=2) + ";\n\n"
s = s.replace(marker, block + marker)
old = "export const dictionaries: Record<Language, Record<TranslationKey, string>> = {\n  en,\n  hr,\n};"
new = "export const dictionaries: Record<Language, Record<TranslationKey, string>> = {\n  en,\n  hr,\n  es: { ...en, ...es },\n};"
if old not in s:
    raise SystemExit("No se encuentra el objeto dictionaries esperado")
i18n.write_text(s.replace(old, new))

index = root / "frontend/src/i18n/index.tsx"
s = index.read_text().replace('{ en: "en-GB", hr: "hr-HR" }', '{ en: "en-GB", hr: "hr-HR", es: "es-ES" }')
index.write_text(s)

models = root / "backend/app/models.py"
s = models.read_text().replace('UI_LANGUAGES = ("en", "hr")', 'UI_LANGUAGES = ("en", "hr", "es")')
models.write_text(s)

schemas = root / "backend/app/schemas.py"
s = schemas.read_text().replace('Language = Literal["en", "hr"]', 'Language = Literal["en", "hr", "es"]')
s = s.replace('languages: list[Language] = ["en", "hr"]', 'languages: list[Language] = ["en", "hr", "es"]')
schemas.write_text(s)

for rel in ("frontend/src/pages/Settings.tsx", "frontend/src/pages/Setup.tsx"):
    p = root / rel
    s = p.read_text()
    old = '<option value="hr">{t("settings.language.hr")}</option>'
    new = old + '\n                  <option value="es">{t("settings.language.es")}</option>'
    if old not in s:
        raise SystemExit(f"No se encuentra selector de idioma en {rel}")
    p.write_text(s.replace(old, new))

print("Idioma español añadido; claves traducidas:", len(translations))
