# Arquitectura inicial del Estatuto Social Maestro

- **Proyecto:** PymeCore
- **Documento:** arquitectura e índice de trabajo del Estatuto Social Maestro
- **Versión:** 0.1.0
- **Fecha:** 8 de diciembre de 2026
- **Estado:** propuesta de arquitectura; no es texto estatutario aprobado ni formalizable
- **Issue:** #16
- **Rama:** `docs/statutes-from-scratch-architecture-issue-16`

## 1. Finalidad y método

Este documento inicia la construcción desde cero del Estatuto Social Maestro de PymeCore. No existe un documento estatutario integral anterior que deba conservarse o corregirse.

El objetivo es producir un modelo matriz adaptable a las configuraciones societarias que admita el Derecho cubano vigente, y del que posteriormente pueda derivarse una versión concreta para una sociedad determinada. El modelo maestro no debe confundirse con una escritura de constitución ni con una versión lista para firma o inscripción.

Se seguirá el PROMPT MAESTRO 3.1 incorporado en `main` como directriz metodológica. Su contenido orienta el alcance, pero no sustituye la verificación independiente de cada norma ni convierte en jurídicamente admisible una modalidad por el solo hecho de mencionarla.

## 2. Principios de diseño

1. **Legalidad y jerarquía normativa:** ninguna cláusula puede contrariar normas imperativas.
2. **Trazabilidad:** cada artículo deberá vincularse con sus fuentes, fundamento, categoría jurídica y decisiones de configuración.
3. **Universalidad controlada:** las variantes se incluirán solo cuando su admisibilidad esté verificada; no se presumirán modalidades unipersonales, órganos o mecanismos.
4. **Separación de instrumentos:** distinguir estatutos, escritura pública, acuerdos sociales, poderes, reglamentos internos y pactos entre socios.
5. **No invención de datos:** los datos de una sociedad concreta permanecerán como campos pendientes hasta recibir decisiones e información acreditada.
6. **Gobierno y continuidad:** regular competencias, controles, conflictos, bloqueos, ausencias, sucesión y salida sin crear facultades contrarias a la ley.
7. **Modularidad:** cada artículo se revisará individualmente mediante su propio Issue y PR.
8. **Control de versiones:** el documento maestro solo se consolidará mediante PR; no se editará directamente `main`.

## 3. Arquitectura propuesta

La siguiente estructura es un índice de trabajo. La numeración definitiva y la inclusión de cada materia dependerán del cotejo normativo y de la aprobación de la arquitectura.

### Título I. Disposiciones generales e identidad de la sociedad
- Denominación, forma o tipo jurídico legalmente reconocido.
- Domicilio y ámbito territorial.
- Duración.
- Fecha o reglas de inicio de operaciones.
- Objeto social y actividades autorizadas.
- Sucursales, establecimientos y dependencias, cuando proceda.
- Personalidad jurídica, capacidad y régimen de actuación.

### Título II. Capital social, aportaciones y patrimonio
- Capital social y su expresión.
- Participaciones, titularidad, numeración y valor.
- Aportaciones dinerarias y no dinerarias.
- Acreditación, valoración y desembolso.
- Aumentos y reducciones de capital.
- Transmisión y gravamen de participaciones, dentro de los límites legales.
- Patrimonio social y separación patrimonial.
- Reservas y otros componentes patrimoniales, cuando proceda.

### Título III. Socios: condición, derechos y obligaciones
- Condición de socio y registro o libro correspondiente.
- Derechos económicos, políticos y de información.
- Obligaciones y deberes de conducta.
- Igualdad de trato y protección de derechos.
- Conflictos de interés y operaciones vinculadas.
- Incorporación de nuevos socios.
- Separación, exclusión y demás supuestos de pérdida de la condición de socio, solo si la ley los permite.

### Título IV. Transmisión de participaciones y continuidad de la composición societaria
- Transmisiones inter vivos.
- Derecho de adquisición preferente.
- Transmisiones mortis causa y tratamiento de sucesores.
- Requisitos de eficacia interna y formalización.
- Ausencia, incapacidad, fallecimiento o imposibilidad de actuación de un socio.
- Cambios en la composición societaria y sus efectos organizativos.

### Título V. Órganos sociales y adopción de decisiones
- Estructura de órganos legalmente procedente.
- Competencias reservadas a los socios.
- Convocatoria, reunión, deliberación y votación.
- Quórum y mayorías legales o estatutarias admisibles.
- Representación de socios y participación a distancia, si es admisible.
- Actas, certificaciones y conservación de acuerdos.
- Decisiones en configuraciones de socio único, únicamente si la legislación las reconoce y regula.
- Prevención y solución de bloqueos societarios.

### Título VI. Administración, representación y responsabilidad
- Órgano o modalidad de administración legalmente admitida.
- Designación, duración, aceptación, sustitución y cese.
- Competencias y límites.
- Representación de la sociedad.
- Deberes, diligencia, lealtad y conflictos de interés, según el marco legal.
- Responsabilidad y rendición de cuentas.
- Delegación y apoderamiento, distinguiendo representación orgánica y voluntaria.
- Vacantes, ausencias y continuidad de la gestión.

### Título VII. Control, fiscalización y cumplimiento
- Órgano o función de control cuando resulte exigible o admisible.
- Independencia e incompatibilidades.
- Acceso a información y documentación.
- Control interno y gestión de riesgos.
- Prevención de irregularidades y tratamiento de incumplimientos.
- Relación con auditorías, inspecciones y autoridades competentes.
- Protección y conservación de libros y registros.

### Título VIII. Régimen económico, contable y financiero
- Ejercicio económico y cierre.
- Sistema contable, estados financieros y documentación.
- Formulación, aprobación y presentación de información.
- Aplicación de resultados, utilidades y pérdidas.
- Reservas y distribución de utilidades.
- Pagos a socios y operaciones con partes vinculadas.
- Financiamiento y endeudamiento, dentro de las competencias legales.
- Obligaciones tributarias, laborales y de seguridad social como deberes de cumplimiento, sin sustituir las normas especiales.

### Título IX. Información, documentación y comunicaciones societarias
- Libros sociales y registros obligatorios.
- Libro de actas y registro de socios, según las exigencias aplicables.
- Custodia documental.
- Derecho de información y acceso.
- Convocatorias y notificaciones.
- Medios electrónicos y reuniones telemáticas, cuando estén legalmente permitidos.
- Confidencialidad y protección de información.

### Título X. Modificación de estatutos y reorganización
- Procedimiento para modificar estatutos.
- Competencia, quórum y mayorías.
- Formalización notarial y registral cuando corresponda.
- Aumentos y reducciones de capital.
- Transformación, fusión, escisión u otras modificaciones estructurales legalmente admisibles.
- Adaptación a cambios legislativos.

### Título XI. Conflictos, bloqueo y continuidad empresarial
- Prevención y gestión de conflictos.
- Negociación y mecanismos alternativos legalmente disponibles.
- Bloqueo de órganos y medidas de desbloqueo.
- Ausencia prolongada o imposibilidad de actuación.
- Continuidad de la administración y conservación de la empresa.
- Límites: no crear arbitraje, exclusiones, compras forzosas u otros remedios sin base jurídica verificada.

### Título XII. Disolución, liquidación y extinción
- Causas legales y estatutarias admisibles.
- Acuerdo y formalidades.
- Designación y facultades de liquidadores.
- Operaciones de liquidación y pago de acreedores.
- Distribución del haber social.
- Cancelación registral y extinción.
- Conservación documental posterior.

### Título XIII. Disposiciones finales y transitorias
- Interpretación y supletoriedad normativa.
- Régimen de nulidad parcial, si procede.
- Entrada en vigor y reglas transitorias.
- Adaptación de órganos, libros y procedimientos.
- Remisiones y prevalencia de normas imperativas.

## 4. Anexos y herramientas separados del articulado

El modelo maestro podrá acompañarse, sin confundirlos con el texto estatutario, de:
- Ficha de configuración de una sociedad concreta.
- Matriz de opciones y variantes autorizadas.
- Matriz de competencias de órganos.
- Modelos de convocatoria, actas y certificaciones.
- Calendario de obligaciones societarias.
- Guía de adaptación y modificación estatutaria.
- Registro de fuentes y control de vigencia.

## 5. Matriz inicial de decisiones pendientes

| Decisión | Estado | Tratamiento |
|---|---|---|
| Alcance subjetivo del modelo (micro, pequeña, mediana y empresas privadas con más de cien personas ocupadas) | Pendiente de confirmación final del alcance de producto | Analizar por separado las reglas comunes y las obligaciones diferenciadas |
| Forma societaria y terminología jurídica exacta | Pendiente de verificación normativa | No utilizar siglas o categorías funcionales como figuras legales hasta comprobar su reconocimiento |
| Configuración unipersonal/pluripersonal | Pendiente de verificación normativa | Investigar antes de redactar variantes |
| Sociedad concreta a la que se adaptará el modelo | No identificada | Mantener campos de configuración sin completar |
| Número e identidad de socios | No aportados | No inventar |
| Capital y estructura de participaciones | No aportados | No inventar |
| Aportaciones y valoración | No aportadas | No inventar |
| Objeto social y actividades | No aportados | No inventar |
| Domicilio, duración y cierre del ejercicio | No aportados | No inventar |
| Modelo de administración y control | Pendiente de decisiones y límites legales | Presentar opciones solo después de verificar su admisibilidad |

## 6. Matriz de trazabilidad por desarrollar

Cada artículo tendrá, como mínimo, estos campos de control:

| Campo | Contenido requerido |
|---|---|
| Identificador | Título, capítulo y número de artículo |
| Materia | Problema que regula |
| Texto propuesto | Redacción del artículo |
| Fundamento | Norma, artículo y publicación oficial |
| Estado de vigencia | Verificado, modificado, derogado o pendiente |
| Categoría | Obligatoria, facultativa, complementaria, condicionada, no admisible o pendiente |
| Variante | Universal o específica de una configuración legalmente admitida |
| Decisión de socios | Dato u opción que requiere definición |
| Remisiones | Artículos relacionados |
| Riesgos | Ambigüedades, contradicciones o efectos no deseados |
| Revisión | Fecha, fuentes y resultado del control jurídico |

## 7. Base documental consultada y límites actuales

- **PROMPT MAESTRO 3.1**, incorporado en `main` mediante PR #6. Es la directriz metodológica vigente del proyecto.
- **PR #8 / Issue #7:** diagnóstico jurídico inicial y mapa normativo; permanece abierto y no fusionado.
- **PR #12 / Issue #11:** matriz preliminar de obligaciones por dimensión; permanece abierto y no fusionado.
- **PR #14 / Issue #13:** índice y biblioteca documental de fuentes; permanece abierto y no fusionado. El expediente registra doce PDF y la ejecución técnica de verificación de los doce adjuntos.
- **PR #15 / Issue #15:** automatización de descarga y verificación de PDF; permanece abierto y no fusionado.
- **Issue #16:** creación desde cero del documento integral de Estatutos Sociales.

Los documentos alojados en ramas de PR abiertos son insumos de trabajo, no documentos aprobados en `main`. Las conclusiones normativas preliminares no sustituyen la comprobación de vigencia a la fecha de redacción de cada artículo.

## 8. Próximos pasos y puertas de control

1. Revisar y aprobar esta arquitectura; ajustar el índice antes de redactar artículos.
2. Completar el barrido normativo dirigido pendiente en MFP, ONAT, ONEI, MTSS, BCC e INAE y registrar los resultados en los PR de investigación correspondientes.
3. Resolver la terminología y las configuraciones societarias jurídicamente admitidas.
4. Definir si el producto será exclusivamente un modelo maestro adaptable o si también se preparará una versión para una sociedad concreta.
5. Abrir un Issue y un PR por cada artículo estatutario, verificando antes de cada uno la última versión disponible del PROMPT MAESTRO y del documento integral en construcción.
6. Realizar una revisión transversal de coherencia antes de proponer el documento integral para aprobación.

**Estado de aprobación:** pendiente. Este archivo es una propuesta inicial de estructura y no contiene artículos estatutarios aprobados.
