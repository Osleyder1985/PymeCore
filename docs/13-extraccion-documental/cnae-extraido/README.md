# Extracción de los libros CNAE

Esta carpeta contiene exportaciones técnicas de los libros Excel originales conservados en `docs/01-marco-juridico/clasificaciones/cnae/`. Los originales no se modifican.

## Libros procesados

### 1. `CNAE.xlsx`

- Procedencia: descarga directa del sitio oficial de ONEI, según confirmación del responsable del proyecto.
- Tamaño registrado: 367 868 bytes.
- Hojas: 2.
- `CNAE PRELIMINAR`: 6 738 filas y 7 columnas.
- `Hoja1`: 7 filas y 1 columna.
- La hoja principal contiene la indicación `VERSIÓN DE TRABAJO`; se conserva esa calificación y no se presenta como edición consolidada.

### 2. `2021_nomenclatura_cnae.xlsx`

- Procedencia: descarga directa del sitio oficial de ONEI, según confirmación del responsable del proyecto.
- Hoja detectada: `NOMENCLATURA        CNAE `.
- Dimensiones registradas: 777 filas y 4 columnas.
- Campos de la tabla: `SECCIONES`, `DESCRIPCIÓN ESTRUCTURA`, `CODIGO`, `DESCRIPCIÓN`.
- Su contenido corresponde a una nomenclatura titulada «CLASIFICADOR NACIONAL DE ACTIVIDADES ECONÓMICAS, CNAE».

## Archivos generados

- Exportaciones CSV de las hojas de ambos libros.
- Inventarios JSON de hojas, filas, columnas y rutas.
- El CSV es un derivado técnico para búsquedas y comparación; no sustituye ni modifica los Excel originales.

## Alcance y advertencias

1. La procedencia oficial de ambos libros fue confirmada expresamente por el responsable del proyecto el 3 de diciembre de 2026.
2. La procedencia oficial no demuestra por sí sola que el archivo sea la última versión vigente ni que no existan modificaciones posteriores.
3. El libro `CNAE.xlsx` se identifica internamente como preliminar/versión de trabajo; se mantiene esa advertencia.
4. Los códigos y descripciones deben cotejarse entre los dos libros, y luego con las disposiciones jurídicas aplicables.
5. La inclusión de una clase CNAE no constituye por sí sola autorización para ejercer una actividad económica.

Flujo automatizado: [GitHub Actions](https://github.com/Osleyder1985/PymeCore/actions/workflows/extraccion-gacetas.yml).
