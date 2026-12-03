# Auditoría de incorporación documental — 3 de diciembre de 2026

- **Repositorio:** `Osleyder1985/PymeCore`
- **Rama:** `main`
- **Commit auditado:** `9d23ebb34ba75c233cc17f86e15fb54ed5074e90`
- **Alcance:** nuevos PDF de Gacetas, extracción técnica, libro CNAE 2021, índice normativo y automatización.

## 1. Resultado ejecutivo

La incorporación documental y la extracción técnica están operativas. No obstante, integridad de copia, legibilidad y autenticidad de origen son controles distintos. Los hashes coincidentes no demuestran que un PDF proceda del portal oficial. El nuevo libro CNAE 2021 tampoco puede certificarse como nomenclador oficial únicamente por su nombre y ubicación.

## 2. Gacetas y extracción

El inventario de la carpeta principal contiene 17 PDF:
- 2024: Ordinarias 5 y 78.
- 2025: Ordinaria 99.
- 2026: Especiales 1, 12 y 24; Ordinarias 62, 65, 69, 71, 73, 78, 83, 94, 95, 97 y 98.

El control de integridad registra para los 17 archivos tamaño, SHA-256 del original, SHA-256 de la copia, igualdad de hashes, páginas y ruta del texto extraído. En el estado auditado las 17 copias figuran como idénticas. Esto verifica que la copia de comprobación reproduce los bytes del archivo principal, no que el archivo principal sea auténtico u oficial.

La Gaceta 65/2026 presenta:
- Ruta principal: `docs/01-marco-juridico/gacetas-oficiales/2026/goc-2026-o65_0.pdf`.
- Tamaño: 514 032 bytes.
- SHA-256: `80ca767d40e6a74ae42d98ca9d277a43ea947378588b1dcd2ceb8146a77f59d6`.
- 54 páginas.
- Texto extraído: `docs/13-extraccion-documental/textos-extraidos/goc-2026-o65_0.txt`.
- La primera página extraída identifica la edición ordinaria No. 65, fecha 4 de agosto de 2026 y su sumario.

**Incidencia:** no existe evidencia conservada de URL de descarga directa desde el dominio oficial, fecha de descarga o cotejo de bytes con el ejemplar institucional. La ficha y el índice se ajustan para decir “PDF incorporado; procedencia oficial pendiente”, en vez de afirmar que el original oficial está archivado.

## 3. CNAE

Se identifican dos libros en la carpeta CNAE:
- `CNAE.xlsx`: 367 868 bytes; material de trabajo que se identifica como “CNAE PRELIMINAR” y “VERSIÓN DE TRABAJO”.
- `2021_nomenclatura_cnae.xlsx`: 43 503 bytes; nuevo archivo recibido, pendiente de verificación de procedencia y contenido.

No se dispone en esta auditoría de evidencia suficiente para establecer que el segundo libro sea una descarga directa de ONEI, que corresponda íntegramente a la Resolución 109/2021 o que no existan revisiones posteriores. Por tanto:
- Se conserva el libro preliminar.
- Se conserva el nuevo libro sin reemplazar al anterior.
- Ninguno se declara certificado como nomenclador oficial vigente.
- La comparación código por código queda pendiente hasta disponer de una fuente institucional verificable.

## 4. Automatización

El flujo `.github/workflows/extraccion-gacetas.yml` tenía activadores para PDF de Gacetas y `CNAE.xlsx`, pero no para `2021_nomenclatura_cnae.xlsx`. Además, el código de extracción solo procesaba el libro preliminar.

Se modifica el flujo para:
1. Activarse cuando cambie el nuevo libro CNAE 2021.
2. Extraer sus hojas a CSV en una carpeta independiente.
3. Generar un inventario de hojas, filas y columnas.
4. Mantener separado el material nuevo del CSV derivado del libro preliminar.

La extracción sigue siendo técnica; no determina oficialidad ni vigencia jurídica.

## 5. Índice normativo y trazabilidad

Las cuatro normas relevantes identificadas en la ficha de la Gaceta 65 mantienen sus identificadores:
- Decreto 163/2026 — GOC-2026-426-O65.
- Resolución 104/2026 — GOC-2026-427-O65.
- Resolución 17/2026 — GOC-2026-428-O65.
- Resolución 52/2026 — GOC-2026-434-O65.

Se actualiza la ruta local de estas entradas al PDF incorporado y se hace constar que su procedencia oficial está pendiente. La fuente secundaria citada en la ficha no se presenta como fuente oficial.

## 6. Incidencias y acciones de cierre

| ID | Incidencia | Estado | Acción requerida |
|---|---|---|---|
| AUD-01 | Procedencia oficial del PDF Gaceta 65 | Abierta | Descargar desde dominio oficial y comparar SHA-256 |
| AUD-02 | Procedencia y versión del XLSX CNAE 2021 | Abierta | Obtener URL institucional, fecha y hash; cotejar estructura y contenido |
| AUD-03 | Comparación entre libros CNAE | Abierta | Comparar hojas, dimensiones, códigos, descripciones y notas |
| AUD-04 | Verificación jurídica de normas de Gaceta 65 | Parcial | Cotejar artículos y anexos con ejemplar oficial autenticado |
| AUD-05 | Validación del nuevo proceso de extracción CNAE | Pendiente de ejecución | Confirmar un run exitoso después del cambio del workflow |

## 7. Criterio de cierre

No se eliminarán ni sustituirán archivos originales por inferencia. Cada documento se mantendrá con su procedencia y estado de verificación explícitos. La igualdad de hashes demuestra identidad entre dos copias, no autenticidad de la fuente. La extracción de texto facilita búsqueda, pero el PDF es la referencia documental y el cotejo jurídico debe realizarse sobre la disposición íntegra y vigente.

