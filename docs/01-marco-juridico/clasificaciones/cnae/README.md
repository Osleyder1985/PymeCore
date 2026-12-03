# Clasificación CNAE

Esta carpeta conserva los libros de clasificación de actividades económicas descargados del sitio oficial de la ONEI, según confirmación expresa del responsable del proyecto el 3 de diciembre de 2026. Se mantienen sin alteración como fuentes documentales.

## Catálogo de actividades PymeCore

- [Catálogo de actividades económicas de PymeCore](CATALOGO_ACTIVIDADES_MIPYME_PYMECORE.md) — tabla de tres columnas (código, actividad prevista y descripción exacta) elaborada a partir de la extracción del libro `CNAE.xlsx`.
- **Fuente de trabajo adoptada:** `CNAE.xlsx`, hoja identificada como «CNAE PRELIMINAR» y «VERSIÓN DE TRABAJO».
- **Alcance del cotejo:** 26 de los 32 códigos seleccionados aparecen como registros de nivel Clase; los códigos 4642–4647 quedan pendientes y no se presentan con denominaciones inventadas.
- El libro CNAE 2021 se conserva como antecedente documental, pero no se utiliza para determinar las descripciones de este catálogo.

## Archivo original de referencia
- `CNAE.xlsx` — 367 868 bytes.
- SHA-1 del objeto Git: `b26ee366f00943b937a870919d74df75215a66d1`.
- El archivo se conserva en esta ubicación documental; su traslado anterior desde la raíz no modificó sus bytes.
- La procedencia de descarga desde el portal oficial de ONEI fue confirmada por el responsable del proyecto. El propio libro está identificado como preliminar/de trabajo; esta procedencia no equivale a afirmar que sea una edición consolidada o que su vigencia normativa esté confirmada.

## Extracción documental
La extracción tabular está en `docs/13-extraccion-documental/cnae-extraido/`. La extracción permite localizar códigos y descripciones, pero no sustituye la revisión del libro fuente ni la validación jurídica.

## Estado y uso
La clasificación CNAE sirve como referencia para identificar actividades. No determina por sí sola si una actividad está autorizada para una MiPyme privada. Cada descripción debe cotejarse con el Decreto 160/2026, sus anexos, las licencias y los requisitos sectoriales aplicables.

## Incidencia abierta: códigos 4642–4647

La extracción del libro preliminar contiene registros de clase para 4641 y 4649, pero no para 4642–4647. La ausencia se limita a lo observado en el archivo disponible; no se declara que esos códigos sean inexistentes en cualquier nomenclatura cubana. Véase [Alerta de verificación de códigos 4642–4647](ALERTA_CODIGOS_4642_4647.md).

## Validación jurídica preliminar del catálogo

- [Informe de validación jurídica preliminar del catálogo CNAE](INFORME_VALIDACION_JURIDICA_CATALOGO_CNAE.md) — revisión del marco comercial de 2026, requisitos de licencia y riesgos sectoriales.
- [Matriz de correspondencia CNAE y Decreto 160/2026](../../matrices/MATRIZ_CNAE_DECRETO_160_2026.md) — matriz principal y actualización del régimen comercial y de vehículos.
- [Revisión sectorial complementaria](REVISION_SECTORIAL_LOGISTICA_TRANSPORTE_INSTALACIONES.md) — requisitos adicionales para transporte, logística, mensajería e instalaciones.

## Libro CNAE 2021 conservado como antecedente

- `2021_nomenclatura_cnae.xlsx` — 43 503 bytes.
- Se conserva para trazabilidad y comparación histórica.
- **No es la fuente utilizada para el catálogo actual de PymeCore**, por decisión expresa del promotor.
- Su CSV extraído permanece en `docs/13-extraccion-documental/cnae-extraido/2021_nomenclatura_cnae/`.
