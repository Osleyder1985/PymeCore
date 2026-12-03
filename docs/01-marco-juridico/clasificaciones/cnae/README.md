# Clasificación CNAE

Esta carpeta conserva los libros de clasificación de actividades económicas descargados del sitio oficial de la ONEI, según confirmación expresa del responsable del proyecto el 3 de diciembre de 2026. Se mantienen sin alteración como fuentes documentales.

## Catálogo de actividades PymeCore

- [Catálogo de actividades económicas de PymeCore](CATALOGO_ACTIVIDADES_MIPYME_PYMECORE.md) — tabla de tres columnas (código, actividad prevista y descripción exacta) elaborada a partir de la extracción del libro `CNAE.xlsx`.
- **Fuente de trabajo adoptada:** `CNAE.xlsx`, hoja identificada como «CNAE PRELIMINAR» y «VERSIÓN DE TRABAJO».
- **Conteo del catálogo:** el archivo de catálogo contiene actualmente 39 filas de códigos. Este conteo describe el contenido del documento, no significa que los 39 códigos estén aprobados como selección empresarial ni autorizados jurídicamente.
- El libro CNAE 2021 se conserva como antecedente documental, pero no se utiliza para determinar las descripciones del catálogo actual.

## Archivo original de referencia

- `CNAE.xlsx` — 367 868 bytes.
- SHA-1 del objeto Git: `b26ee366f00943b937a870919d74df75215a66d1`.
- El archivo se conserva en esta ubicación documental; su traslado anterior desde la raíz no modificó sus bytes.
- La procedencia de descarga desde el portal oficial de ONEI fue confirmada por el responsable del proyecto. El propio libro está identificado como preliminar/de trabajo; esta procedencia no equivale a afirmar que sea una edición consolidada o que su vigencia normativa esté confirmada.

## Extracción documental

La extracción tabular está en `docs/13-extraccion-documental/cnae-extraido/`. La extracción permite localizar códigos y descripciones, pero no sustituye la revisión del libro fuente ni la validación jurídica.

## Estado y uso

La clasificación CNAE sirve como referencia para identificar actividades. No determina por sí sola si una actividad está autorizada para una MiPyme privada. Cada descripción debe cotejarse con el Decreto 160/2026, sus anexos, las licencias y los requisitos sectoriales aplicables.

## Selección empresarial CNAE conciliada

La diferencia entre el catálogo de 39 códigos y la selección empresarial ha sido conciliada y actualizada por decisión expresa del promotor. Los 39 códigos permanecen como catálogo de referencia cotejado; la selección empresarial documental activa comprende 29 códigos. De los otros 10, siete tienen exclusión expresa y tres quedan fuera de la selección: 5310 y 4620 no se incorporan, y 7710 permanece en reserva jurídica.

Consultar [Selección empresarial CNAE de PymeCore: conciliación documental](SELECCION_EMPRESARIAL_CNAE_PYMECORE.md) para el listado completo y el estado individual. Este documento es la referencia para mantener sincronizados el catálogo, el perfil y la matriz. La selección no equivale a autorización jurídica o administrativa.

## Registro histórico: retiro de los códigos 4642–4647

Por decisión del promotor, los códigos 4642–4647 fueron retirados del catálogo activo porque no aparecen como registros de nivel Clase en el CNAE preliminar consultado. La documentación histórica de la comprobación y del retiro se conserva en [Registro de verificación y retiro de códigos 4642–4647](ALERTA_CODIGOS_4642_4647.md). No deben tratarse como actividades seleccionadas ni incorporarse al catálogo vigente.

## Validación jurídica preliminar del catálogo

- [Revisión jurídica individual de las 29 actividades seleccionadas](REVISION_JURIDICA_29_ACTIVIDADES_PYMECORE.md) — documento de referencia actualizado, con clasificación preliminar por actividad, requisitos y consultas pendientes.
- [Informe de validación jurídica preliminar del catálogo CNAE](INFORME_VALIDACION_JURIDICA_CATALOGO_CNAE.md) — antecedente de análisis del catálogo; debe leerse junto con la revisión individual de 29 actividades.
- [Matriz de correspondencia CNAE y Decreto 160/2026](../../matrices/MATRIZ_CNAE_DECRETO_160_2026.md) — matriz principal y actualización del régimen comercial y de vehículos.
- [Revisión sectorial complementaria](REVISION_SECTORIAL_LOGISTICA_TRANSPORTE_INSTALACIONES.md) — requisitos adicionales para transporte, logística, mensajería e instalaciones.

## Libro CNAE 2021 conservado como antecedente

- `2021_nomenclatura_cnae.xlsx` — 43 503 bytes.
- Se conserva para trazabilidad y comparación histórica.
- **No es la fuente utilizada para el catálogo actual de PymeCore**, por decisión expresa del promotor.
- Su CSV extraído permanece en `docs/13-extraccion-documental/cnae-extraido/2021_nomenclatura_cnae/`.
