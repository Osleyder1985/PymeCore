# PymeCore

Repositorio central del proyecto de investigación jurídica, diseño y documentación del sistema de estatutos sociales para las Mipymes privadas en Cuba.

## Gobernanza de contribuciones

**No se incorporarán cambios directamente en `main`**, salvo este commit inicial de arranque, autorizado expresamente para habilitar el flujo de trabajo.

Todo cambio posterior deberá cumplir este procedimiento:

1. Crear un [Issue](https://github.com/Osleyder1985/PymeCore/issues) que describa el objetivo, alcance y criterios de aceptación.
2. Crear una rama de trabajo a partir de `main`.
3. Realizar los cambios exclusivamente en esa rama.
4. Abrir un Pull Request hacia `main` y vincularlo al Issue correspondiente (por ejemplo, `Closes #N` cuando corresponda).
5. Revisar y explicar los cambios, incluyendo fuentes y decisiones relevantes.
6. Esperar la aprobación expresa del responsable del proyecto antes de fusionar el Pull Request.

No se fusionarán Pull Requests automáticamente ni se considerará el silencio como aprobación.

## Control individual de los artículos de los Estatutos Sociales

Cada artículo estatutario deberá tramitarse de manera individual antes de incorporarse a `main`:

1. Abrir un Issue específico para el artículo, indicando su objeto, alcance, fundamento, relaciones con otras disposiciones y criterios de aceptación.
2. Crear una rama de trabajo y preparar exclusivamente el artículo y los materiales de revisión comprendidos en ese Issue.
3. Abrir un Pull Request propio para ese artículo, vinculado al Issue. No se sustituirá esta revisión individual agrupando artículos distintos en un único PR.
4. Someter el artículo a revisión jurídica y de coherencia documental. El PR deberá describir las comprobaciones realizadas, sus resultados, las fuentes normativas pertinentes y las cuestiones pendientes.
5. Esperar la revisión y aprobación expresa antes de fusionar. La apertura del PR no autoriza su incorporación a `main`.

### Verificación obligatoria de las versiones maestras

Antes de redactar, revisar o proponer la incorporación de cada artículo, se identificarán y consultarán las versiones más recientes **aprobadas** de ambos documentos de referencia:

- El documento integral de los Estatutos Sociales.
- El PROMPT MAESTRO.

La revisión deberá comprobar, como mínimo:

- Coherencia del artículo con el sistema estatutario completo y con el PROMPT MAESTRO vigente.
- Compatibilidad con la legislación cubana vigente y con las decisiones jurídicas ya aprobadas.
- Consistencia de términos, definiciones, numeración y remisiones internas.
- Correspondencia de competencias, órganos, procedimientos, plazos y mayorías.
- Ausencia de contradicciones, duplicidades, vacíos o efectos no previstos.

El PR dejará constancia de las versiones maestras consultadas (identificador o número de versión y fecha), de las fuentes normativas verificadas y de cualquier incompatibilidad o incertidumbre detectada. Si no se puede localizar o confirmar la última versión aprobada de cualquiera de los dos documentos, el artículo no se considerará listo para aprobación ni para fusión.

## PROMPT MAESTRO

- [PROMPT MAESTRO 3.1](docs/prompts/PROMPT_MAESTRO_3.1.md): texto íntegro aportado como fuente por el responsable del proyecto. La fecha original no consta; su incorporación al repositorio queda sometida a revisión mediante este Pull Request.

## Organización documental prevista

La estructura se establecerá progresivamente mediante Issues y Pull Requests. Se prevé organizar, entre otros, los siguientes contenidos:

- Investigación y fuentes normativas oficiales.
- Matriz de vigencia y trazabilidad normativa.
- Análisis jurídico de las formas y configuraciones societarias.
- Prompts maestros y sus versiones.
- Arquitectura y modelos de estatutos.
- Matrices de compatibilidad y fichas de cláusulas.
- Anexos, modelos de acuerdos y actas.
- Auditorías jurídicas, notariales y registrales.

## Criterios de rigor documental

- Priorizar la Gaceta Oficial de la República de Cuba y fuentes institucionales oficiales.
- Registrar referencias, fechas, vigencia y modificaciones de las normas.
- Diferenciar hechos normativos verificados, interpretaciones, recomendaciones y cuestiones pendientes.
- Mantener historial de cambios y versiones; no sobrescribir silenciosamente documentos relevantes.
- No presentar borradores como documentos jurídicamente validados o formalizables sin la revisión correspondiente.

## Registro de gobernanza

- [Issue #1 — Establecer flujo de trabajo y gobernanza documental](https://github.com/Osleyder1985/PymeCore/issues/1): implementación inicial de la gobernanza; cierre propuesto mediante el Pull Request que actualiza este registro.
- [Issue #2 — Establecer revisión y control individual de cada artículo](https://github.com/Osleyder1985/PymeCore/issues/2): completado mediante el Pull Request #3.
