# Metodología de organización documental basada en normas ISO

## 1. Propósito y alcance

Esta metodología establece cómo inventariar, clasificar, describir, conservar, consultar y controlar los documentos del repositorio PymeCore. Se aplica a legislación, Gacetas Oficiales, documentos constitutivos, autorizaciones, contratos, registros administrativos, documentación económica, procedimientos, plantillas y evidencias de gestión de la MiPyme.

La metodología utiliza normas ISO como referencias técnicas. **No significa que PymeCore ni la futura MiPyme estén certificados o sean conformes en su totalidad con dichas normas.**

## 2. Referencias normativas y función

| Norma | Uso en PymeCore |
|---|---|
| ISO 15489-1:2016 | Referencia principal: principios de gestión de documentos, ciclo de vida, autenticidad, fiabilidad, integridad, usabilidad, responsabilidades y controles. |
| ISO 23081-1:2017 | Metadatos: identificación, contexto, clasificación, fechas, autoría, relaciones, estado y trazabilidad de cada documento. |
| ISO 30301:2019 | Referencia para estructurar objetivos, responsabilidades, controles, evaluación y mejora del sistema de gestión documental. Vigilar la publicación de la nueva edición anunciada por ISO en 2026 antes de actualizar esta referencia. |
| ISO/IEC 27001:2022 | Referencia complementaria para confidencialidad, integridad, disponibilidad, control de acceso, riesgos y protección de información. |

La ISO 15489-1:2016 fue confirmada por ISO en 2021 como versión vigente, aunque ISO ya tiene en desarrollo un proyecto de revisión. Se comprobará su estado antes de cada revisión importante de esta metodología.

## 3. Principios obligatorios

1. **Preservar el original:** no modificar el contenido de Gacetas, leyes, resoluciones, contratos firmados ni otros documentos fuente.
2. **Trazabilidad:** cada documento tendrá identificador, procedencia, fecha de incorporación y ubicación.
3. **Autenticidad y fiabilidad:** distinguir el documento oficial original de copias, transcripciones, resúmenes y análisis.
4. **Integridad:** no sustituir silenciosamente versiones; registrar cambios y conservar las anteriores cuando corresponda.
5. **Clasificación funcional:** ubicar los documentos según el proceso o actividad que respaldan, no solo por su formato.
6. **Acceso controlado:** no publicar datos personales, bancarios, fiscales, credenciales ni información confidencial.
7. **Vigencia verificable:** el estado jurídico se asignará solo después de comprobar fuentes oficiales y modificaciones.
8. **Conservación:** establecer reglas de respaldo, retención y archivo histórico; GitHub no será la única copia de seguridad.

## 4. Metadatos mínimos por documento

El inventario documental deberá registrar, cuando corresponda:

- ID documental único.
- Nombre del archivo y título oficial.
- Tipo documental y categoría funcional.
- Número, fecha y órgano emisor (para normas).
- Fecha de publicación y número de Gaceta (cuando aplique).
- Fuente oficial y URL de procedencia.
- Fecha de descarga o incorporación.
- Formato, idioma y versión.
- Estado de autenticidad: original oficial / copia / transcripción / análisis interno / plantilla.
- Estado jurídico: pendiente de verificar / vigente verificada / modificada / derogada / no aplicable.
- Norma modificadora o derogatoria y relación con otros documentos.
- Responsable de revisión y fecha de última comprobación.
- Nivel de acceso: público / interno / confidencial / restringido.
- Ruta dentro del repositorio y observaciones.

No todos los campos serán aplicables a todos los documentos. Los datos desconocidos se marcarán como pendientes, nunca se inventarán.

## 5. Flujo de trabajo documental

1. Inventariar el contenido existente sin mover ni eliminar archivos.
2. Identificar duplicados exactos y versiones relacionadas, sin borrar ninguna durante el diagnóstico.
3. Clasificar cada documento según el cuadro de organización del repositorio.
4. Verificar procedencia, integridad, legibilidad y, cuando sea posible, firma o sello digital.
5. Completar los metadatos y registrar las relaciones normativas.
6. Proponer una nueva ubicación; revisar antes de mover.
7. Registrar cada cambio mediante commit descriptivo.
8. Comprobar enlaces, índices, nombres y referencias después de cada reorganización.
9. Mantener respaldo independiente del repositorio.
10. Revisar periódicamente vigencia normativa, permisos y documentación pendiente.

## 6. Criterios para legislación cubana

- Priorizar la Gaceta Oficial de la República de Cuba y los sitios oficiales de los organismos competentes.
- Registrar el tipo de Gaceta, número, fecha, norma y páginas.
- Diferenciar publicación original, modificaciones, derogaciones, correcciones y normas complementarias.
- No concluir que una norma está vigente por el solo hecho de estar publicada.
- Relacionar cada requisito de constitución y funcionamiento con la disposición y artículo que lo fundamentan.
- Conservar todas las Gacetas incorporadas al repositorio, incluidas las Ordinarias 69, 73, 78 y 95 de 2026. Su pertinencia se determina mediante análisis jurídico según la actividad concreta de la MiPyme; no excluir ejemplares en bloque por una decisión preliminar.

## 7. Seguridad y publicación

GitHub es adecuado para controlar versiones de documentos no sensibles y materiales de trabajo. Antes de incorporar archivos se comprobará que no contengan datos personales, información bancaria o tributaria sensible, firmas manuscritas, credenciales, claves, tokens ni secretos comerciales. Los documentos restringidos se conservarán en un entorno privado con permisos y copias de seguridad apropiados.

## 8. Límites

Esta metodología es una adaptación práctica para PymeCore. No sustituye la consulta de los textos oficiales completos de las normas ISO, la legislación cubana aplicable, ni una evaluación formal de conformidad o certificación.
