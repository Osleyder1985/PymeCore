# Auditoría preliminar de vigencia y relaciones normativas — PymeCore

**Fecha de corte:** 8 de diciembre de 2026  
**Expediente:** Issue #13 · biblioteca documental del PR #14  
**Naturaleza:** auditoría documental y de localización normativa; no constituye dictamen jurídico definitivo ni certificación exhaustiva de vigencia.

## 1. Base documental y alcance

El corpus de la ejecución GitHub Actions #10 contiene 15 PDF, 1.092 páginas y 1.092 extracciones de texto no vacías. La ejecución terminó correctamente: https://github.com/Osleyder1985/PymeCore/actions/runs/48196035366. El artefacto es el ID `16233817484`, con digest ZIP SHA-256 `eae931103a15808e58d4cf960ea1bfc88e677586d1fa95162ea1a5ec7abf02cf`.

Se toma como declaración de procedencia del responsable del proyecto que todos los PDF que aportó son ejemplares originales y auténticos descargados del sitio oficial de la Gaceta Oficial de Cuba. Los hashes documentan la identidad de los bytes procesados; no cuestionan esa declaración. La extracción y la inspección visual son controles técnicos, no una determinación jurídica de vigencia.

Esta auditoría relaciona las disposiciones que constan en el índice con las modificaciones, derogaciones y normas complementarias localizadas hasta la fecha de corte. No se ha revisado exhaustivamente cada una de las 238 ediciones de 2026 ni toda la normativa sectorial de cada organismo.

## 2. Conclusiones principales

| Materia | Conclusión documental | Tratamiento en PymeCore |
|---|---|---|
| Régimen de empresa privada | El DL 88/2024 debe leerse con las modificaciones del DL 133/2026 y el texto anotado/concordado de la Gaceta Especial 12/2026. El texto original de 2024 se conserva como antecedente y trazabilidad, no como texto consolidado autónomo. | Usar el texto concordado para lectura sistemática, cotejando cada punto con DL 133 y la publicación original. No reutilizar sin revisión formularios o referencias que aún digan solo «MIPYME». |
| Actividades permitidas/restringidas | El Decreto 160/2026 derogó expresamente el Decreto 107/2024 y entró en vigor siete días después de su publicación en la Gaceta 62/2026. Su Anexo diferencia prohibición absoluta, no autorización para determinados actores y actividad condicionada/autorizable. | El Decreto 107/2024 es antecedente histórico. Revisar literalmente cada actividad del Anexo del Decreto 160 y los permisos sectoriales; el objeto social no sustituye licencia ni autorización. |
| Comercio | La Gaceta 69/2026 incorpora el marco de comercio interior (Decreto 167), Registro Central Comercial (Decreto 168), y resoluciones MINCIN/MFP sobre comercio mayorista, establecimientos, requisitos técnicos y tarifas. La Resolución 15/2026 no debe interpretarse como autorización general irrestricta. | Separar objeto social, admisibilidad del rubro, inscripción registral, licencia, requisitos técnicos, moneda y modalidad de venta. Mantener requisitos de mayorista/minorista por separado. |
| Trabajo | La Ley 189/2026, Código de Trabajo, fue publicada el 18/09/2026 y entró en vigor el 25/09/2026. Su Disposición Final Sexta deroga expresamente varias resoluciones anteriores del MTSS, entre ellas la Resolución 71/2021 sobre trabajo a distancia y teletrabajo. La Gaceta 78/2026 contiene además Decreto 179/2026 y disposiciones complementarias, incluidas las Resoluciones 57 y 59/2026. | La Ley 116/2013 y las normas expresamente derogadas no deben usarse como marco vigente. Para teletrabajo, no citar la Resolución 71/2021 como vigente; localizar la regulación sustituta antes de redactar cláusulas. Implementar modelos e informaciones laborales de la Resolución 59/2026 cuando resulte aplicable. |
| Seguridad social | El DL 140/2026 modifica la Ley 105/2008 y varios regímenes especiales, incluido DL 92/2024. Para socios comprendidos en ese régimen, la contribución individual debe distinguirse de la contribución patronal por trabajadores contratados. | Parametrizar por condición de socio/empleado, régimen, base, porcentaje, fecha de aplicación y reglas transitorias. No trasladar automáticamente porcentajes de la Ley anual del Presupuesto al régimen especial. |
| Presupuesto e impuestos 2026 | La Ley 181/2025 regula el ejercicio 2026. El DL 142/2026 modifica los artículos 3.1 y 41 (déficit y deuda), no los artículos 19 y 53, según el cotejo del PDF incorporado. Los tipos y contribuciones de 2026 no deben extrapolarse al ejercicio 2027 sin la Ley de Presupuesto 2027. | Marcar tasas como parámetros temporales 2026; comprobar la nueva Ley de Presupuesto y disposiciones tributarias antes de generar cálculos de 2027. |
| Incentivos fiscales | La Resolución 208/2026 (GOC-2026-653-O95) establece bonificaciones condicionadas para inversiones/donaciones sociales y un beneficio sujeto a solicitud y autorización del MFP para ciertos actores dedicados fundamentalmente a servicios sociales. | Registrar como incentivos opcionales condicionados, no como tasa general ni ahorro automático. Exigir prueba documental, elegibilidad y autorización donde proceda. |
| Contabilidad | La Resolución MFP 351/2021 aparece en el corpus y no se identificó derogación expresa en los documentos revisados. El DL 133/2026 amplía la terminología del régimen, pero esto no prueba por sí solo la vigencia técnica de nomencladores, modelos, sistemas certificados o reportes de 2021. | Mantenerla como referencia provisional; solicitar confirmación MFP/ONEI de normas técnicas posteriores antes de fijar el plan contable y automatizar reportes. |
| Contraloría/control público | La obligación empresarial de control interno del DL 88 es distinta del ámbito subjetivo de la Ley 158/2022 y su Reglamento. La condición de empresa privada, por sí sola, no demuestra que toda la Ley 158 se aplique automáticamente; deben analizarse fondos públicos y supuestos legales concretos. | No declarar sujeción general automática. Determinar si PymeCore recibe, administra, custodia o utiliza fondos públicos o queda comprendida en una acción legal prevista. |
| Aduana y empleo aduanero | El Decreto 185/2026 de la Gaceta 99/2026 regula funcionarios y trabajadores designados de la Aduana General; no es el régimen laboral general de un empleador privado. | Conservar como fuente contextual/especial; no trasladar sus reglas a la plantilla ordinaria de PymeCore. |

## 3. Normas posteriores localizadas que deben añadirse o evaluarse

Las siguientes normas no forman parte de los 15 PDF de la ejecución #10, salvo que se indique lo contrario. Se localizan en índices y textos digitales de consulta; antes de incorporarlas como fuentes primarias se debe obtener el PDF auténtico correspondiente, adjuntarlo al Issue #13 y ejecutar el verificador.

| Fuente localizada | Materia y relevancia | Prioridad |
|---|---|---|
| Resolución 200/2026 MFP, Gaceta 81/2026, 01/10/2026 | Depreciación/amortización acelerada de maquinaria y tecnología para producción y procesamiento industrial de alimentos; potencialmente relevante si PymeCore invierte en esos activos. | Media, condicionada al objeto/actividad |
| Resolución 201/2026 MFP, Gaceta 84/2026, 07/10/2026 | Beneficios tributarios específicos para empresas de Industrias Locales y talleres con personas en situación de discapacidad, y determinadas ventas mayoristas de insumos. No es beneficio general para cualquier empleador. | Media, solo si se cumplen los sujetos |
| Resolución 202/2026 MFP, Gaceta 87/2026, 21/10/2026 | Financiamiento presupuestario y tratamiento tributario, financiero, de precios y contable de proyectos de desarrollo local; deroga la Resolución 193/2024. | Alta si PymeCore participa en proyectos de desarrollo local |
| Resolución 197/2026 MFP, Gaceta 83/2026, 05/10/2026 | Importaciones comerciales por personas naturales en condición de viajeros/envíos. El supuesto descrito no debe confundirse con la importación comercial de una persona jurídica. | Baja para PymeCore como sociedad; revisar solo operaciones por personas naturales |
| Resolución 24/2026 del Ministerio de Comunicaciones, Gaceta 96/2026, 17/11/2026 | Metodología de transformación digital e IA en la Administración Pública; relevancia indirecta salvo contratación pública, prestación de servicios a entidades públicas o exigencia contractual/sectorial. | Baja/condicionada |
| Ley 182/2025 y Decreto-Ley 139/2026, Decretos 154 y 155/2026, Gaceta 94/2026, 09/11/2026 | Ciencia, tecnología e innovación; reglamento e innovación/racionalización. Relevante si PymeCore desarrolla I+D, innovación, transferencia tecnológica o participa en programas/incentivos. | Media/condicionada |

Fuentes de localización:
- Gaceta 94/2026: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/ordinaria/94/
- Gaceta 96/2026: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/ordinaria/96/
- Resolución 200/2026: https://www.cibercuba.com/s/gacetaoficial/resolucion-200-de-2026-de-ministerio-de-finanzas-y-precios
- Resolución 201/2026: https://www.cibercuba.com/s/gacetaoficial/resolucion-201-de-2026-de-ministerio-de-finanzas-y-precios
- Resolución 202/2026: https://www.cibercuba.com/s/gacetaoficial/resolucion-202-de-2026-de-ministerio-de-finanzas-y-precios
- Resolución 197/2026: https://www.cibercuba.com/s/gacetaoficial/resolucion-197-de-2026-de-ministerio-de-finanzas-y-precios
- Gaceta 97/2026: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/ordinaria/97/
- Gaceta 98/2026: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/ordinaria/98/
- Resolución 208/2026: https://www.cibercuba.com/s/gacetaoficial/resolucion-208-de-2026-de-ministerio-de-finanzas-y-precios

## 4. Incidencias y correcciones de calidad documental

1. **Ley 181/2025:** conservar la discrepancia impresa en el propio PDF: portada/sumario/encabezados de la Gaceta apuntan a O99, pero el encabezamiento anterior al texto de la Ley imprime O98. No normalizar el identificador sin aclaración oficial.
2. **Conteos por ejecución:** los totales 11/1.022, 12/1.024, 13/1.034, 14/1.080 y 15/1.092 corresponden a ejecuciones sucesivas, no a cinco corpus simultáneos. La cifra vigente del último corte es 15/1.092 (run #10).
3. **Estado de los PDF:** el inventario debe distinguir claramente adjunto recibido, descargado por Actions, validado estructuralmente, extraído, inspeccionado visualmente y cotejado jurídicamente. No usar «verificado» sin indicar qué control se completó.
4. **Resolución 351/2021:** no declarar vigencia plena únicamente porque no se encontró derogación expresa en 15 PDF. La búsqueda de resoluciones MFP/ONEI y normas técnicas posteriores sigue abierta.
5. **Tipos fiscales:** la Ley 181/2025 es anual para 2026. Evitar que porcentajes del ejercicio 2026 queden codificados como constantes permanentes o se proyecten a 2027.
6. **Decreto 185/2026:** su alcance especial aduanero debe mantenerse separado del Código de Trabajo aplicable a empleadores ordinarios.

## 5. Acciones siguientes para cerrar la auditoría

- [ ] Incorporar PDFs de Gacetas 81, 83, 84 y 87/2026 (Resoluciones MFP 200, 197, 201 y 202) si los supuestos de PymeCore los hacen relevantes.
- [ ] Obtener PDF de Gaceta 94/2026 (ciencia, tecnología e innovación) y 96/2026 (transformación digital pública) si el objeto/operación del proyecto los requiere.
- [ ] Revisar las disposiciones complementarias posteriores a la Ley 189/2026, en particular la regulación sustitutiva de teletrabajo tras la derogación de la Resolución 71/2021.
- [ ] Confirmar con fuentes MFP/ONEI la vigencia técnica de la Resolución 351/2021 y sus modelos/nomencladores.
- [ ] Obtener la Ley de Presupuesto 2027 y revisar cambios tributarios antes de actualizar parámetros fiscales para ese ejercicio.
- [ ] Mantener abierta la discrepancia O99/O98 de la Ley 181/2025 hasta obtener aclaración o confirmación oficial.
- [ ] Realizar revisión visual página por página de los PDF antiguos y cotejo de tablas/anexos cuando vayan a sustentar una cláusula o cálculo concreto.

## 6. Referencias normativas de contraste

- Ley 189/2026, Código de Trabajo, Gaceta 78/2026: https://www.cibercuba.com/s/gacetaoficial/ley-189-de-2026-de-asamblea-nacional-del-poder-popular
- DL 133/2026, modificativo de DL 88, 89 y 90: https://www.cibercuba.com/s/gacetaoficial/decreto-ley-133-de-2026-de-consejo-de-estado
- DL 140/2026, seguridad social: https://www.cibercuba.com/s/gacetaoficial/decreto-ley-140-de-2026-de-consejo-de-estado
- DL 142/2026, Presupuesto 2026: https://www.cibercuba.com/s/gacetaoficial/decreto-ley-142-de-2026-de-consejo-de-estado
- Decreto 160/2026, actividades no autorizadas o condicionadas: https://www.cibercuba.com/s/gacetaoficial/decreto-160-de-2026-de-consejo-de-ministros
- Gaceta 69/2026, comercio: https://www.cibercuba.com/s/gacetaoficial/gaceta-oficial-no-69-ordinaria-de-2026

**Estado final:** auditoría preliminar incorporada como documento de trabajo. No se recomienda cerrar Issue #13 ni aprobar/fusionar PR #14 hasta completar las acciones de prioridad alta y la validación normativa específica del objeto social, actividades, régimen laboral, contable y tributario que finalmente adoptará PymeCore.
