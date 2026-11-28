# Guía de fichas de aplicaciones de UmbrelGo

## Objetivo

Que todas las aplicaciones de la tienda tengan una ficha informativa y visual, coherente y honesta.

## Contenido obligatorio

1. **Nombre:** nombre oficial del producto, sin prefijos de la tienda ni del empaquetador.
2. **Icono:** logotipo oficial en formato y URL estables.
3. **Tagline:** una frase breve que explique el propósito de la aplicación.
4. **Descripción:** explicar qué hace, para quién sirve, sus funciones principales y qué incluye exactamente el paquete de UmbrelGo.
5. **Desarrollador:** fabricante original o mantenedor del proyecto; JADELAMO solo si es el desarrollador del paquete.
6. **Enlaces:** web oficial, repositorio y soporte.
7. **Galería:** objetivo de 2 a 4 capturas reales de la aplicación instalada o de la misma interfaz/versión que se empaqueta.

## Cómo preparar la galería

- Guardar las imágenes en `<id-de-app>/gallery/`.
- Preferir PNG o JPG, 1440 × 900 píxeles o una proporción similar.
- Mostrar pantallas diferentes: inicio, función principal, ajustes o una característica destacada.
- Recortar barras del navegador y datos personales cuando sea posible.
- No inventar interfaces ni usar imágenes promocionales de otro producto como si fueran capturas de la app empaquetada.
- Añadir los nombres de archivo al manifiesto, por ejemplo:

```yaml
gallery:
  - 1.jpg
  - 2.jpg
  - 3.jpg
```

- Si aún no hay capturas verificadas, declarar:

```yaml
gallery: []
```

No rellenar la galería con imágenes irrelevantes solo para alcanzar un número.

## Lista de comprobación antes de publicar

- [ ] Nombre visible correcto y sin prefijo JADELAMO.
- [ ] Identificador técnico estable.
- [ ] Icono oficial comprobado.
- [ ] Tagline y descripción en español, claros y precisos.
- [ ] Desarrollador y enlaces correctos.
- [ ] Entre 2 y 4 capturas reales, si están disponibles.
- [ ] Todos los archivos de galería existen y se ven correctamente.
- [ ] Puertos, volúmenes, credenciales y dependencias revisados.
- [ ] Docker Compose y manifiesto revisados.
- [ ] Prueba de instalación en Umbrel realizada o claramente indicada como pendiente.
