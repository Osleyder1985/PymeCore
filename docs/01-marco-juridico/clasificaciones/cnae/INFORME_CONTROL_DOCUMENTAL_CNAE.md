# Informe de control documental del CNAE para PymeCore

- **Fecha de revisión:** 3 de diciembre de 2026
- **Repositorio:** `Osleyder1985/PymeCore`, rama `main`
- **Objeto:** determinar si el libro CNAE incorporado al proyecto puede utilizarse como nomenclatura oficial validada para seleccionar las actividades de la MiPyme.
- **Resultado:** cotejo normativo de referencia realizado; cotejo íntegro, código por código, **pendiente**. El archivo actualmente conservado no puede certificarse como versión oficial vigente.

## 1. Referencia normativa identificada

La Resolución 109/2021 de la Oficina Nacional de Estadística e Información (ONEI), publicada en la Gaceta Oficial No. 130 Ordinaria de 12 de noviembre de 2021, aprueba la nomenclatura del Clasificador Nacional de Actividades Económicas, estructurada en secciones, divisiones, grupos y clases. Su entrada en vigor se fijó para el 1 de enero de 2022. La propia resolución encarga a la ONEI publicar el documento de nomenclatura en su sitio web.

Fuentes públicas consultadas:

- Resolución 109/2021, ficha y texto: https://www.cibercuba.com/s/gacetaoficial/resolucion-109-de-2021-de-oficina-nacional-de-estadistica-e-informacion
- Gaceta Oficial No. 130 Ordinaria de 2021, texto de la resolución: https://www.directoriocubano.com/servicios/gaceta-oficial/2021/ordinaria/130/
- Referencia del Ministerio de Trabajo y Seguridad Social al fichero CNAE publicado por ONEI: https://t.me/s/MTSS_Cuba/2027
- URL histórica del fichero citada por el MTSS: http://www.onei.gob.cu/sites/default/files/cnae.zip

**Alcance de la comprobación:** las fuentes permiten identificar la Resolución 109/2021 y el canal oficial de publicación del nomenclador. No se pudo recuperar en esta revisión el ZIP de ONEI para comparar sus bytes, hojas, filas y códigos con el XLSX del repositorio. Tampoco se obtuvo evidencia suficiente para afirmar que no existan actualizaciones posteriores del fichero.

## 2. Estado del archivo conservado en PymeCore

Archivo: `docs/01-marco-juridico/clasificaciones/cnae/CNAE.xlsx`

Datos documentales registrados:

- Tamaño: 367 868 bytes.
- SHA-1 del objeto Git registrado: `b26ee366f00943b937a870919d74df75215a66d1`.
- La hoja se denomina `CNAE PRELIMINAR`.
- El propio libro contiene la indicación `VERSIÓN DE TRABAJO`.

Por tanto, el XLSX es una fuente de trabajo útil para orientar la búsqueda, pero **no es prueba suficiente de que el nomenclador sea una copia íntegra y vigente del publicado por la ONEI**.

La extracción CSV existente hereda esta limitación. Además, el proceso de extracción presenta problemas de alineación de columnas y posibles errores puntuales de lectura. La columna `CODIGO` de cuatro dígitos debe tratarse como un dato extraído pendiente de verificación, no como una fuente normativa autónoma.

## 3. Hallazgos que deben resolverse antes de cerrar la matriz

Se mantienen como incidencias abiertas:

1. **Procedencia y versión:** incorporar el fichero directamente desde ONEI o una copia oficial verificable, conservando URL, fecha de descarga, tamaño y hash.
2. **Comparación de integridad:** contrastar estructura, hojas, número de registros y códigos de cuatro dígitos entre el fichero oficial y `CNAE.xlsx`.
3. **Alineación de extracción:** reconstruir el CSV desde la fuente verificada, sin desplazar los campos de sección, estructura, código y descripción.
4. **Códigos no localizados o dudosos:** revisar especialmente la ausencia de 4723 en la extracción y las series 9512 y 9522–9529, cuyos registros presentan señales de desalineación o lectura incorrecta.
5. **Descripciones completas:** validar las denominaciones de cada clase y sus notas de inclusión/exclusión; no basta con que el código exista.
6. **Matriz jurídica:** volver a cruzar los códigos confirmados con el Anexo Único del Decreto 160/2026. La descripción literal del Anexo prevalece sobre el código CNAE, conforme al artículo 5.2.
7. **Vigencia sectorial:** verificar las licencias y disposiciones de los organismos rectores para cada actividad; la inclusión en el CNAE no constituye autorización para ejercerla.
8. **Grupo 464 y códigos añadidos:** la CIIU Rev. 4, referencia declarada por la Resolución 109/2021, presenta las clases 4641 y 4649, no 4642–4647. El libro preliminar y los documentos de PymeCore atribuyen denominaciones a 4642–4647; estas quedan en estado no verificado hasta comprobar si el nomenclador cubano de ONEI incorpora desgloses nacionales. Se abrió la incidencia `ALERTA_CODIGOS_4642_4647.md` y se vinculó desde el README de esta carpeta y la matriz jurídica.

## 4. Criterio jurídico de interpretación

El Decreto 160/2026, publicado como GOC-2026-412-O62 en la Gaceta Oficial No. 62 Ordinaria de 28 de julio de 2026, establece en sus artículos 3 y 5 que las actividades lícitas no comprendidas en el Anexo Único se consideran permitidas, sin perjuicio de autorizaciones, licencias, certificaciones y límites sectoriales; asimismo, ordena interpretar literalmente las descripciones del Anexo y dispone que estas prevalecen sobre los códigos CNAE.

Fuente de consulta del texto y la Gaceta: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/ordinaria/62/

En consecuencia, la revisión de PymeCore debe mantener separados tres niveles:

- **Clasificación estadística:** código y denominación CNAE confirmados.
- **Admisibilidad jurídica:** resultado de aplicar la descripción literal del Decreto 160/2026 a una MiPyme privada.
- **Habilitación operativa:** licencias, registros, autorizaciones y requisitos sectoriales adicionales.

No se debe inferir que una actividad es autorizada únicamente porque aparezca en el CNAE o porque no se haya localizado una prohibición en una extracción preliminar.

## 5. Decisión documental

Hasta completar la comparación con la fuente ONEI:

- Se conserva `CNAE.xlsx` como **material preliminar de trabajo**.
- Se conserva la matriz CNAE–Decreto 160/2026 como **matriz jurídica preliminar**, no como dictamen definitivo.
- No se debe cerrar ni presentar a la autoridad una lista definitiva de códigos CNAE basada exclusivamente en el XLSX y el CSV actuales.
- Las actividades comerciales, de transporte, logística, almacenamiento, instalación y reparación deben validarse individualmente, atendiendo también a la descripción y las exclusiones de cada clase.

## 6. Próximo paso técnico

Obtener el ZIP directamente de ONEI (o una copia oficial cuya procedencia pueda acreditarse), incorporarlo sin alteraciones al repositorio y generar una comparación reproducible con el libro preliminar. El resultado debe producir:

- inventario de códigos oficiales;
- códigos faltantes, sobrantes y duplicados;
- diferencias de denominación;
- diferencias en notas de inclusión y exclusión;
- CSV reconstruido desde la fuente verificada;
- matriz jurídica actualizada con trazabilidad a la clase y al numeral del Decreto 160/2026.

**Estado final de este informe:** referencia normativa identificada; fuente oficial de datos pendiente de recuperación; cotejo código por código no ejecutado; ninguna discrepancia se considera resuelta por inferencia.

### Resultado de auditoría del grupo 464 en la extracción del repositorio

La revisión de `docs/13-extraccion-documental/cnae-extraido/CNAE PRELIMINAR.csv` identificó registros de tipo `Clase` para 4641 y 4649, pero ninguno para 4642–4647. Las notas de 4641 abarcan textiles, prendas de vestir y calzado; las de 4649 incluyen aparatos domésticos, muebles, iluminación, vajilla, cristalería y productos farmacéuticos y medicinales, entre otros. Este resultado describe el contenido del libro preliminar conservado en el repositorio; no lo convierte en fuente oficial ni excluye una posible adaptación nacional. Se documentó el detalle y la reclasificación provisional en `ALERTA_CODIGOS_4642_4647.md`. La validación definitiva requiere el nomenclador oficial de ONEI.

### Cotejo de presencia de los 32 códigos seleccionados

La comprobación automatizada de los registros de nivel `Clase` en `CNAE PRELIMINAR.csv` encontró 399 códigos de clase distintos. De los 32 códigos seleccionados por el promotor, 26 aparecen en el archivo y seis no aparecen: **4642, 4643, 4644, 4645, 4646 y 4647**. Los 26 presentes son: 4630, 4641, 4649, 4651, 4652, 4653, 4659, 4661, 4663, 4690, 4711, 4719, 4774, 4781, 4782, 4789, 4510, 4530, 4540, 4923, 5210, 5224, 5320, 4321, 4322 y 4329. El resultado acredita presencia en el archivo preliminar, no su vigencia oficial. Véase `ALERTA_CODIGOS_4642_4647.md`.
