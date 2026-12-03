# Extracción del libro CNAE.xlsx

## Estado

**Extracción técnica completada** mediante GitHub Actions, sin modificar el archivo original `docs/01-marco-juridico/clasificaciones/cnae/CNAE.xlsx`.

- Libro original: `docs/01-marco-juridico/clasificaciones/cnae/CNAE.xlsx`
- Tamaño del original: 367 868 bytes
- Hojas detectadas: 2
- Hoja `CNAE PRELIMINAR`: 6 738 filas y 7 columnas
- Hoja `Hoja1`: 7 filas y 1 columna
- Formato de salida: CSV UTF-8 con BOM
- Flujo: https://github.com/Osleyder1985/PymeCore/actions/runs/47035199384

## Archivos generados

- `CNAE PRELIMINAR.csv`: contenido tabular extraído de la hoja principal.
- `Hoja1.csv`: contenido de la segunda hoja.
- `INVENTARIO_HOJAS.json`: nombre, dimensiones y ruta de cada hoja.

## Advertencia importante

El propio libro identifica la hoja principal como **“CNAE PRELIMINAR”** y contiene la indicación **“VERSIÓN DE TRABAJO”**. Por ello, la extracción no acredita que sea la versión oficial, definitiva o vigente del clasificador.

Tampoco significa que todos los códigos CNAE sean actividades autorizadas para una MiPyme privada. Antes de seleccionar actividades se debe:

1. Identificar el código y la descripción exacta en el clasificador.
2. Comparar la descripción —no solo el código— con el Anexo Único del Decreto 160/2026.
3. Determinar si la actividad está autorizada, condicionada o no autorizada.
4. Verificar licencias, permisos, habilitaciones y requisitos sectoriales aplicables.
5. Confirmar la versión oficial vigente del CNAE con la autoridad competente.

El CSV es una copia de trabajo para análisis; el libro original se conserva en `docs/01-marco-juridico/clasificaciones/cnae/`.
