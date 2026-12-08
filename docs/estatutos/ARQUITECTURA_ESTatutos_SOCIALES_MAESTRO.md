# Plan operativo para construir el Estatuto Social Maestro desde cero

- **Proyecto:** PymeCore
- **Documento:** plan de ejecución subordinado al PROMPT MAESTRO 3.1
- **Versión:** 0.3.0
- **Fecha:** 8 de diciembre de 2026
- **Estado:** documento operativo; no sustituye ni modifica el PROMPT MAESTRO
- **Issue:** #16
- **PR:** #17

## 1. Punto de partida correcto

La arquitectura, las materias y la metodología de elaboración del Estatuto Social Maestro ya están definidas en el **PROMPT MAESTRO 3.1**, aprobado e incorporado en `main` mediante el PR #6:

`docs/prompts/PROMPT_MAESTRO_3.1.md`

En particular, el apartado 9 contiene el inventario integral de materias del Estatuto Maestro, organizado en diez bloques y ochenta y cuatro materias numeradas. Los apartados 10 a 16 desarrollan gobierno corporativo, continuidad, protección de socios, matriz de compatibilidad, ficha jurídica individual de cada artículo, auditoría notarial/registral y actualización normativa. El apartado 17 establece el trabajo por fases.

**Este plan no propone una arquitectura alternativa, no resume ni reemplaza el índice del apartado 9 y no requiere volver a aprobar el diseño conceptual ya establecido en el PROMPT MAESTRO.** Toda discrepancia se resolverá a favor del PROMPT MAESTRO vigente, salvo modificación expresa y controlada de ese documento.

## 2. Objetivo de este documento

Traducir las instrucciones ya aprobadas en una secuencia de ejecución verificable para construir el Estatuto Social Maestro desde cero, con trazabilidad jurídica y control de cambios.

No existe un documento integral de Estatutos Sociales previo. Por tanto, el trabajo consiste en crear el texto completo, no en corregir o adaptar uno existente.

## 3. Reglas obligatorias de ejecución

1. Aplicar íntegramente el PROMPT MAESTRO 3.1, incluidos sus apartados 1–23 y sus anexos metodológicos.
2. No volver a diseñar una arquitectura paralela ni omitir materias del inventario maestro.
3. Investigar y verificar la admisibilidad jurídica de cada figura, órgano, modalidad y mecanismo antes de redactarlo como regla.
4. Diferenciar exigencias legales, opciones estatutarias y recomendaciones de gobernanza.
5. Utilizar la terminología societaria establecida en el artículo 16 del Decreto-Ley 88/2024, según la modificación introducida por el Decreto-Ley 133/2026: Sociedad de Responsabilidad Limitada (S.R.L.) y Sociedad Unipersonal de Responsabilidad Limitada (S.U.R.L.), según corresponda. Analizar sus diferencias jurídicas y operativas sin presumir que todos sus procedimientos son idénticos.
6. Contrastar expresamente el contenido estatutario con los requisitos de los artículos 33 y 34 del Decreto-Ley 88/2024, en su redacción vigente, y verificar sus concordancias, modificaciones y disposiciones complementarias.
7. No inventar datos ni decisiones de una sociedad concreta. Cuando falten, registrar campos pendientes o alternativas condicionadas.
8. Preparar para cada artículo la ficha jurídica individual exigida por el apartado 14 del PROMPT MAESTRO.
9. Mantener la matriz de compatibilidad del apartado 13 y la trazabilidad normativa de cada cláusula.
10. Crear un Issue y un PR por cada artículo, sin agrupar artículos para sustituir su revisión individual.
11. Antes de trabajar cada artículo, verificar las últimas versiones disponibles del PROMPT MAESTRO y del documento integral en construcción. Registrar versión, fecha y referencias.
12. Si falta la última versión aprobada de cualquiera de esos documentos, no declarar el artículo listo para aprobación o fusión.
13. No modificar `main` directamente. Ningún PR se fusionará sin autorización expresa.

## 4. Secuencia de trabajo

### Etapa A. Insumos jurídicos y cierre de investigación

Completar y revisar los insumos actualmente en ramas de trabajo:
- PR #8 / Issue #7: diagnóstico jurídico y mapa normativo.
- PR #12 / Issue #11: matriz comparativa de obligaciones por dimensión.
- PR #14 / Issue #13: biblioteca documental y cotejo de fuentes.
- PR #15 / Issue #15: automatización de verificación de documentos normativos.

Estos PR siguen abiertos y no fusionados. Sus contenidos son materiales de investigación, no documentos aprobados en `main`. Deben revisarse y consolidarse conforme a sus propios Issues y PRs. La existencia de cuestiones de investigación pendientes no impide preparar trabajo jurídico preliminar, pero sí impide declarar validada una cláusula cuyo fundamento dependa de ellas.

### Etapa B. Parametrización jurídica del modelo

Determinar, con base normativa comprobada:
- Forma societaria y terminología legal exacta: S.R.L. para la configuración pluripersonal y S.U.R.L. para la unipersonal, conforme al artículo 16 del Decreto-Ley 88/2024 modificado por el Decreto-Ley 133/2026; comprobar el texto vigente y no extender estas denominaciones fuera de su ámbito legal.
- Alcance subjetivo del modelo y su relación con las categorías de empresas.
- Configuraciones societarias realmente admitidas.
- Materias comunes y variantes legalmente condicionadas.
- Contenido que pertenece a los estatutos frente al que corresponde a escritura, acuerdos, poderes, reglamentos o pactos separados.

La distinción S.R.L./S.U.R.L. no autoriza a presumir que todos los procedimientos sean idénticos: deben analizarse específicamente las decisiones del socio único, la Junta General en la pluripersonal, administración, representación, control, derechos, transmisión y transición entre configuraciones.

No se presumirán modalidades societarias adicionales a las reconocidas por la legislación. La admisibilidad de cualquier configuración, órgano o mecanismo concreto deberá verificarse en su contexto normativo.

### Etapa C. Redacción artículo por artículo

Para cada artículo:
1. Abrir Issue individual con objetivo, alcance y criterios de aceptación.
2. Verificar las versiones vigentes del PROMPT MAESTRO y del documento integral.
3. Identificar normas primarias, modificaciones, derogaciones, vigencia y disposiciones complementarias.
4. Elaborar la ficha jurídica individual prevista en el apartado 14.
5. Redactar el texto y registrar variantes, campos pendientes y remisiones.
6. Revisar coherencia con artículos ya trabajados, sin dar por aprobados los que estén en PR abierto.
7. En el bloque de control y cumplimiento, desarrollar expresamente los libros obligatorios previstos en el artículo 34 del Decreto-Ley 88/2024, en su redacción vigente: libro de actas de la Junta General de Socios, libro de actas del órgano de administración y libro de registro de socios. Precisar contenido, soporte papel o electrónico, inscripción notarial o registral según corresponda, custodia, actualización, acceso y valor informativo/probatorio, sin inventar formalidades.
8. Contrastar las cláusulas obligatorias del artículo 33.1 con cada materia del apartado 9 del PROMPT MAESTRO; documentar la correspondencia y señalar expresamente cualquier exigencia legal sin ubicación o desarrollo suficiente.
9. Crear PR individual vinculado al Issue.
10. Registrar fuentes, decisiones, reservas y cuestiones pendientes.
11. Mantener el PR sin fusionar hasta autorización expresa.

El orden de los artículos seguirá el inventario del apartado 9 del PROMPT MAESTRO, salvo que la investigación justifique una secuencia de trabajo distinta sin alterar ni omitir el contenido requerido.

### Etapa D. Integración y auditoría

Una vez desarrollados los artículos:
- Integrar el documento completo con numeración, títulos y remisiones coherentes.
- Ejecutar la matriz de compatibilidad entre configuraciones.
- Auditar competencias, órganos, procedimientos, quórums, mayorías, plazos, representación, responsabilidad, libros, contabilidad, fiscalización, transmisión, continuidad, disolución y liquidación.
- Realizar la auditoría notarial y registral prevista en el apartado 15.
- Registrar reservas que requieran confirmación de notario, Registro Mercantil u otra autoridad.
- Proponer la integración final mediante PR propio, sin fusión automática.

## 5. Estado documental inicial

| Elemento | Estado |
|---|---|
| PROMPT MAESTRO 3.1 | Aprobado en `main`, PR #6; apartado 9 contiene 84 materias numeradas |
| Documento integral de Estatutos Sociales | No existe; debe construirse desde cero |
| Diagnóstico jurídico | PR #8 abierto, no fusionado |
| Delimitación de alcance | PR #10 abierto, no fusionado; alcance final pendiente |
| Matriz de obligaciones | PR #12 abierto, no fusionado |
| Biblioteca de fuentes | PR #14 abierto, no fusionado |
| Automatización de verificación PDF | PR #15 abierto, no fusionado |
| Inicio formal de construcción | Issue #16 y PR #17 |

## 6. Criterio para comenzar la redacción

No hace falta aprobar una nueva arquitectura: esa función ya la cumple el PROMPT MAESTRO 3.1. El inicio de redacción jurídica sustantiva debe producirse una vez delimitadas las cuestiones de aplicabilidad que condicionan el primer artículo y verificada la norma primaria que lo regula.

El primer artículo se tramitará con su propio Issue y PR, conforme a las reglas de gobernanza. La selección del primer artículo se hará siguiendo el orden del apartado 9 y la secuencia de investigación de las fases del apartado 17.

## 7. Correcciones de precisión incorporadas en la versión 0.3.0

- Corregida la referencia errónea a 77 contenidos: el inventario del apartado 9 contiene 84 materias numeradas en diez bloques.
- Explicitada la terminología S.R.L. y S.U.R.L. conforme al artículo 16 del Decreto-Ley 88/2024, modificado por el Decreto-Ley 133/2026, sin presumir identidad de régimen entre ambas configuraciones.
- Incorporada una comprobación expresa de los contenidos mínimos del artículo 33.1.
- Incorporados los tres libros societarios obligatorios del artículo 34 y los aspectos que deben verificarse sobre soporte, inscripción, contenido, custodia y acceso.
- Estas precisiones orientan la investigación y la redacción; no sustituyen el cotejo de fuentes primarias ni constituyen una validación anticipada de cláusulas.

## 8. Límites y estado

Este plan organiza la ejecución, pero no constituye texto estatutario ni dictamen jurídico. No certifica la vigencia integral del corpus normativo ni la aceptación notarial o registral de un futuro documento.

**Estado:** plan operativo propuesto para revisión. El PROMPT MAESTRO 3.1 continúa siendo la fuente rectora de la arquitectura, el contenido y la metodología.


## 9. Decisiones de alcance confirmadas por el responsable — 8 de diciembre de 2026

Para ejecutar el PROMPT MAESTRO 3.1 y este plan operativo, quedan confirmadas estas decisiones:

1. **Ámbito empresarial:** MIPYMES privadas y empresas privadas con más de cien (100) personas ocupadas. Se aplicará el indicador legal de personas ocupadas, incluidos los socios, para clasificar la dimensión; los umbrales de trabajadores, plantilla o centro de trabajo establecidos por normas específicas se controlarán separadamente.
2. **Estructura documental:** un único Estatuto Maestro con núcleo común y variantes S.R.L./S.U.R.L. jurídicamente diferenciadas. De él se prepararán versiones formalizables separadas para cada configuración. No se presumirá identidad de competencias, procedimientos ni formalidades entre S.R.L. y S.U.R.L.
3. **Actividades:** cobertura de todos los sectores económicos, con módulos especiales para actividades sujetas a licencias, autorizaciones, prohibiciones, requisitos técnicos o regímenes sectoriales específicos. La cobertura no significa que toda actividad esté autorizada.

La parametrización deberá cruzar dimensión, forma societaria, número y condición de socios, actividad, licencias, plantilla y regímenes especiales. Cada cláusula y módulo se clasificará como obligación legal, opción estatutaria, obligación regulatoria externa o recomendación de gobernanza. Las versiones formalizables solo se producirán tras validar la aplicabilidad de cada cláusula y completar los datos de la sociedad concreta.

Estas decisiones fijan el alcance del producto, pero no validan anticipadamente cláusulas ni sustituyen el cotejo jurídico artículo por artículo.
