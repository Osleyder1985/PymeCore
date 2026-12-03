# Clasificación CNAE

Esta carpeta conserva los libros de clasificación de actividades económicas descargados del sitio oficial de la ONEI, según confirmación expresa del responsable del proyecto el 3 de diciembre de 2026. Se mantienen sin alteración como fuentes documentales.

## Archivo original
- `CNAE.xlsx` — 367 868 bytes.
- SHA-1 del objeto Git: `b26ee366f00943b937a870919d74df75215a66d1`.
- El archivo se conserva en esta ubicación documental; su traslado anterior desde la raíz no modificó sus bytes.

## Estado y uso
La procedencia de descarga desde el portal oficial de ONEI está confirmada por el responsable del proyecto. No obstante, el propio libro contiene una hoja denominada **CNAE PRELIMINAR** y la indicación **VERSIÓN DE TRABAJO**. Por ello se conserva como fuente oficial de procedencia, pero su contenido se identifica como preliminar/de trabajo y no como una edición consolidada o necesariamente vigente.

La extracción tabular está en `docs/13-extraccion-documental/cnae-extraido/`. La clasificación CNAE sirve como referencia para identificar actividades, pero no determina por sí sola si una actividad está autorizada para una MiPyme privada. Cada descripción debe cotejarse con el Decreto 160/2026, sus anexos, las licencias y los requisitos sectoriales aplicables.

## Incidencia abierta: códigos 4642–4647

La incorporación de los códigos 4642–4647 y las denominaciones asignadas en documentos de trabajo está **pendiente de cotejo con el nomenclador cubano original de ONEI**. La CIIU Rev. 4, referencia declarada por la Resolución 109/2021, solo presenta 4641 y 4649 dentro del grupo 464. Esta referencia internacional no permite descartar posibles desgloses nacionales, pero sí obliga a no certificar esos códigos ni sus denominaciones antes de recuperar el fichero oficial. Véase [Alerta de verificación de códigos 4642–4647](ALERTA_CODIGOS_4642_4647.md).


## Validación jurídica preliminar del catálogo

- [Informe de validación jurídica preliminar del catálogo CNAE](INFORME_VALIDACION_JURIDICA_CATALOGO_CNAE.md) — revisión de las 26 clases presentes en la extracción, marco comercial de 2026, requisitos de licencia y riesgos sectoriales.
- [Matriz de correspondencia CNAE y Decreto 160/2026](../../matrices/MATRIZ_CNAE_DECRETO_160_2026.md) — matriz principal y actualización del régimen comercial y de vehículos.


## Revisión sectorial complementaria

- [Transporte, logística, mensajería e instalaciones](REVISION_SECTORIAL_LOGISTICA_TRANSPORTE_INSTALACIONES.md) — requisitos y autorizaciones adicionales para 4923, 5210, 5224, 5320, 4321, 4322 y 4329; precisión normativa sobre 4510, 4530 y 4540.


## Segundo libro incorporado: nomenclatura CNAE 2021

- `2021_nomenclatura_cnae.xlsx` — 43 503 bytes, incorporado al repositorio el 3 de diciembre de 2026.
- **Procedencia:** descarga directa del sitio oficial de ONEI, confirmada por el responsable del proyecto el 3 de diciembre de 2026.
- **Contenido observado:** una hoja denominada `NOMENCLATURA        CNAE `, con 777 filas y 4 columnas según el inventario de extracción.
- **Estado:** fuente oficial aportada e inventariada. La correspondencia de cada código con la extracción, la vigencia frente a posibles actualizaciones posteriores y su aplicación jurídica están pendientes de análisis.
- No sustituye a `CNAE.xlsx` ni debe considerarse automáticamente la nomenclatura oficial vigente.
- El flujo de extracción se amplió para generar CSV e inventario de hojas en `docs/13-extraccion-documental/cnae-extraido/2021_nomenclatura_cnae/`.
- La validación debe comparar hojas, dimensiones, códigos, descripciones y notas entre ambos libros, identificar las diferencias y comprobar si existen actualizaciones posteriores. La procedencia oficial declarada no sustituye la comprobación de vigencia ni la validación jurídica.
