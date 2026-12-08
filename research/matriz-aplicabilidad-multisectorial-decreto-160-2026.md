# Matriz inicial de aplicabilidad multisectorial — PymeCore

**Versión:** 0.1.0  
**Fecha de corte:** 8 de diciembre de 2026  
**Estado:** línea base normativa inicial; no es una matriz completa ni una certificación de habilitación.  
**Issue:** #19  
**Rama:** `research/multisector-activity-matrix-issue-19`

## 1. Alcance y decisiones rectoras

Esta matriz se construye para:

- MIPYMES privadas y empresas privadas con más de cien personas ocupadas.
- Un Estatuto Maestro con núcleo común, variantes S.R.L./S.U.R.L. y versiones formalizables separadas.
- Todos los sectores económicos, con módulos especiales cuando sean necesarios.

La dimensión se determina con el indicador legal aplicable de personas ocupadas, incluidos los socios, sin confundirlo con umbrales específicos de trabajadores contratados, plantilla o centros de trabajo que otras normas establezcan. La forma S.R.L./S.U.R.L. se analiza por separado cuando afecte capacidad, competencias, responsabilidad o formalidades.

## 2. Hallazgo normativo crítico: Decreto 160/2026

La línea base que debe utilizar PymeCore **no es el Decreto 107/2024**. El Decreto 160/2026, identificado como **GOC-2026-412-O62**, fue publicado en la Gaceta Oficial Ordinaria No. 62 de 28 de julio de 2026 y derogó expresamente el Decreto 107/2024. Su ámbito comprende empresas privadas, MIPYMES privadas, cooperativas no agropecuarias y trabajadores por cuenta propia. La norma entró en vigor siete días después de su publicación.

Los artículos 3 a 5 establecen:

1. Los actores económicos no estatales pueden ejercer actividades lícitas, excepto las identificadas como no autorizadas o condicionadas en el Anexo Único.
2. Las actividades no incluidas en el Anexo se consideran permitidas **sin perjuicio** de licencias, autorizaciones, certificaciones y límites previstos en otras disposiciones.
3. El Anexo distingue cuatro categorías:
   - **PA — Prohibición absoluta:** no autorizada a ningún actor económico no estatal.
   - **NE — No autorizada a actores económicos no estatales:** reserva estatal, sin perjuicio de los mecanismos de concesión/asociación/inversión que el propio texto contempla.
   - **TCP — No autorizada a trabajadores por cuenta propia:** admisible para empresas privadas, MIPYMES privadas y cooperativas no agropecuarias, cuando así lo expresa la norma.
   - **AC — Autorizable o condicionada:** exige autorización, licencia o certificación de la institución competente y cumplimiento de sus condiciones.
4. La interpretación de las actividades restringidas es literal, sin analogía ni extensión.
5. La descripción literal del Anexo prevalece sobre el código del Clasificador Nacional de Actividades Económicas (CNAE), que es referencia estadística e interpretativa.

**Regla de parametrización:** no clasificar una actividad únicamente por su código CNAE; guardar siempre la descripción literal, el numeral y la categoría del Anexo. No extender una prohibición por analogía a actividades no descritas.

## 3. Inventario inicial de los 79 numerales del Anexo Único

**Nota de estructura:** el ejemplar impreso presenta las secciones A–G, I–J y L–Q; no aparecen rótulos H ni K. La matriz conserva la numeración individual de los 79 numerales tal como está publicada.

La siguiente tabla es una transcripción-resumen de trabajo. Antes de usarla para decisiones de admisibilidad o generar cláusulas estatutarias, cada fila debe cotejarse con el PDF de la Gaceta, su descripción íntegra, excepciones, autoridad habilitante y normas sectoriales. La categoría se expresa con las siglas definidas arriba.

| N.º | Sector / actividad descrita en el Anexo | CNAE referencial | Categoría inicial y alcance |
|---:|---|---|---|
| 1 | Caza ordinaria y mediante trampas con fines comerciales | 0170 | AC; autorización ambiental y cuotas |
| 2 | Pesca de especies protegidas, amenazadas, en peligro, tóxicas o restringidas | 0311 | PA |
| 3 | Extracción de petróleo crudo y gas natural | 0610, 0620 | AC; concesión/asociación/inversión; aprobación estatal para ejercicio directo |
| 4 | Extracción de minerales metalíferos | 0710, 0721, 0722, 0729 | TCP para TCP; AC para pequeña minería en zonas controladas; gran minería por asociación/inversión |
| 5 | Explotación de otras minas y canteras | 0891, 0892, 0893, 0899 | AC; autorizaciones y licencias |
| 6 | Elaboración de productos de tabaco | 1200 | NE |
| 7 | Fabricación de calzado ortopédico especializado a la medida | 1520 | NE; requerimientos MINSAP/regulatorios |
| 8 | Impresión o emisión de moneda, sellos, timbres, títulos, cheques, cuños oficiales y documentos de garantía | 1811 | PA |
| 9 | Fabricación de productos de la refinación del petróleo | 1920 | NE |
| 10 | Fabricación de sustancias químicas básicas | 2011 | AC; autorización y certificación de seguridad/ambiental |
| 11 | Fabricación de pólvoras, productos pirotécnicos, detonadores, fósforos y otros explosivos no autorizados | 2029 | PA |
| 12 | Fabricación de productos farmacéuticos | 2100 | AC; permiso MINSAP/autoridad reguladora; excepciones expresas |
| 13 | Fabricación de metales comunes | 2410, 2420, 2421 | NE; concesión/asociación/inversión |
| 14 | Fabricación, reparación y mantenimiento de armas de fuego, neumáticas, accesorios y municiones | 2520, 3311 | PA |
| 15 | Fabricación de uniformes e insignias militares | 2599, 3290 | NE; excepción de contratación exclusiva por MININT/FAR |
| 16 | Fabricación y ensamblaje de vehículos automotores | 2910 | TCP para TCP; AC para MIPYMES/CNA con certificación técnica |
| 17 | Construcción de buques y embarcaciones | 3011, 3012 | AC; supuestos de pesca comercial no estatal y recreación autorizada |
| 18 | Fabricación y ensamblaje de aeronaves y medios no tripulados | 3030 | NE; medios no tripulados civiles sujetos a norma especial |
| 19 | Fabricación de vehículos militares | 3040 | NE; excepción de contratación exclusiva MININT/FAR |
| 20 | Fabricación y ensamblaje de ciclomotores, motocicletas, triciclos, remolques y semirremolques | 3091 | TCP para TCP; AC para MIPYMES/CNA con certificación técnica |
| 21 | Transmisión, distribución y comercialización de energía eléctrica por la red nacional | 3510 | AC; límites a gestión de red; generación renovable y comercialización habilitables |
| 22 | Fabricación de gas y distribución de combustibles gaseosos por tuberías | 3520 | NE |
| 23 | Recogida y manejo de desechos peligrosos | 3812, 3822 | NE |
| 24 | Descontaminación y otros servicios de gestión de desechos | 3900 | AC; autorización/certificación ambiental; excepciones para residuos aprovechables |
| 25 | Comercio mayorista de productos autorizados; venta de armas y otros productos restringidos | No único | TCP para comercio mayorista por TCP; PA para armas; AC para productos restringidos conforme a normas especiales |
| 26 | Venta al por mayor de tabaco torcido y en rama | — | NE |
| 27 | Transporte por tuberías, incluida explotación de gasolineras | 4930 | TCP para TCP; AC para empresas privadas/MIPYMES/CNA mediante los instrumentos indicados y normas especiales |
| 28 | Transporte marítimo internacional, de crucero y turístico | 5011, 5012 | NE; concesión/asociación/inversión |
| 29 | Explotación de terminales, estaciones ferroviarias, carreteras, peajes, puentes y túneles | 5221 | TCP para TCP; empresas privadas/MIPYMES/CNA mediante concesión, arrendamiento u otros derechos sobre activos |
| 30 | Servicios vinculados al transporte acuático | 5222 | AC; salvamento de embarcaciones menores y marinas autorizadas bajo condiciones |
| 31 | Servicios vinculados al transporte aéreo | 5223 | TCP para TCP; AC para servicios no críticos con autorización/asociación |
| 32 | Servicios transitarios, agentes de aduanas y de buques, y documentos de transporte | 5229 | NE |
| 33 | Servicio postal universal y emisión de sello postal | 5310 | NE |
| 34 | Publicación de periódicos, libros y revistas; editoriales y sellos editoriales | 5811, 5812, 5813 | NE |
| 35 | Producción audiovisual y cinematográfica profesional | 5911 | AC; marco del DL 373 y habilitaciones previstas |
| 36 | Creación de sellos discográficos/editoras musicales/comercialización de soportes fonográficos | 5920 | AC; ciertas actividades técnicas expresamente habilitadas; no nuevas licencias de vendedores de discos |
| 37 | Transmisiones de radio | 6010 | NE; servicios técnicos/de producción habilitables cuando se autoricen |
| 38 | Programación y transmisiones de televisión | 6020 | NE; servicios técnicos/de producción habilitables cuando se autoricen |
| 39 | Telecomunicaciones por satélite, acceso público a Internet, conducción de señales, infraestructura, centros de datos críticos, radiocomunicación y televisión por suscripción | 6110, 6120, 6130 | NE |
| 40 | Estaciones terminales satelitales, reventa de telecomunicaciones sin acuerdo y aplicaciones especializadas de telecomunicaciones | 6190 | NE |
| 41 | Servicios de ciberseguridad, investigación de incidentes y análisis de redes en redes públicas, estatales o infraestructuras críticas, incluido hacking ético en los supuestos descritos | 6203 | NE en el alcance literal descrito; delimitar servicios informáticos no comprendidos |
| 42 | Agencia de noticias y servicios de información noticiosa | 6391, 6399 | NE; prensa especializada y contenidos no noticiosos habilitables cuando se autoricen |
| 43 | Seguros de vida, generales y reaseguros | 6511, 6512, 6520 | NE |
| 44 | Fondos de pensiones | 6530 | NE |
| 45 | Actividades auxiliares de seguros y fondos de pensiones; agentes de seguros | 6621, 6629 | NE para actividades auxiliares; AC para agentes solo TCP |
| 46 | Actividades profesionales y técnicas reguladas | 6910, 6920, 7010, 7020, 7110, 7120, 7210, 7220, 7310, 7320, 7490, 7500, 8211 | AC; habilitación profesional; el propio numeral identifica servicios permitidos |
| 47 | Arrendamiento de propiedad intelectual y productos similares | 7740 | AC; exclusiones de obras protegidas por derecho de autor/propiedad industrial según literal |
| 48 | Actividades de empleo | 7810, 7820, 7830 | NE |
| 49 | Seguridad y protección física | 8010 | NE para empresas privadas/MIPYMES/CNA; ciertas funciones de portero/cuidador/sereno solo TCP; prohibiciones expresas |
| 50 | Servicios de sistemas de seguridad | 8020 | AC; certificación/aprobación para detección de incendios; reglas diferenciadas para alarmas/CCTV |
| 51 | Seguridad y protección de sustancias peligrosas controladas | — | NE; excepción limitada para empresas privadas/MIPYMES en sustancias de bajo riesgo y pequeñas cantidades con autorización MININT |
| 52 | Centros de llamadas y centros de contacto | 8220 | AC; autorización |
| 53 | Convocatoria y organización de eventos internacionales | 8230 | AC; participación a solicitud de institución estatal convocante |
| 54 | Servicios de apoyo: actas, registros y transcripciones empresariales | 8299 | NE |
| 55 | Administración pública | 8411 | NE; función estatal indelegable |
| 56 | Regulación de servicios sanitarios, educativos, culturales y sociales | 8412 | NE; función estatal indelegable |
| 57 | Regulación y facilitación de la actividad económica | 8413 | NE; función estatal indelegable |
| 58 | Censos de población y viviendas | 8415 | NE; servicios técnicos/logísticos de apoyo habilitables cuando se autoricen |
| 59 | Relaciones exteriores, misiones diplomáticas y organismos internacionales | 8421, 9900 | NE |
| 60 | Defensa | 8422 | PA |
| 61 | Orden público y seguridad | 8423 | PA |
| 62 | Seguridad social obligatoria | 8430 | NE |
| 63 | Enseñanza formal y titulación oficial; cuidado infantil y actividades educativas no formales descritas | 8510, 8511, 8513, 8521, 8522, 8523, 8530, 8549, 8562 | NE para enseñanza formal/titulación; AC para cuidado infantil; ciertas clases limitadas a TCP sin contratar trabajadores |
| 64 | Actividades técnicas y profesionales de atención médica y social; servicios farmacéuticos, ópticos, cuidado y rehabilitación | 8610 | NE para atención médica/social descrita; AC para servicios farmacéuticos, ópticos, cuidado y rehabilitación |
| 65 | Investigaciones médicas y científicas en seres humanos | 8620 | NE; entidades autorizadas/certificadas por comité de ética en asociación descrita |
| 66 | Atención institucional a personas con trastornos psicosociales y adicciones | 8720 | NE |
| 67 | Actividades de periodistas | 9000 | NE |
| 68 | Actividades literarias, artísticas y programación cultural en espacios públicos | 9000 | AC; autorización de instituciones facultadas |
| 69 | Gestión de salas de conciertos, salas de video, librerías, casas de cultura, teatros y similares | 9000 | NE; excepción de venta de libros de uso |
| 70 | Actividades de grupos, circos, compañías, orquestas o bandas y comercialización/representación descritas | 9000 | NE con excepciones expresas del DL 373 y para artes visuales |
| 71 | Bibliotecas físicas/digitales, archivos, centros de información, museos y gestión de lugares/edificios históricos | 9101, 9102 | NE |
| 72 | Gestión de reservas naturales y preservación de flora/fauna; ecoturismo, agroturismo y servicios ambientales | 9103 | NE para gestión/reservas; AC cuando se habiliten las actividades expresamente exceptuadas |
| 73 | Juegos de azar y apuestas | 9200 | PA |
| 74 | Gestión de instalaciones deportivas | 9311 | AC; asociación con entidad estatal propietaria; excepciones expresas para determinadas instalaciones |
| 75 | Clubes deportivos | 9312 | NE |
| 76 | Otras actividades deportivas y actividades de productores/promotores/árbitros/jueces/cronometradores | 9319 | NE |
| 77 | Asociaciones empresariales y profesionales | 9411, 9412 | NE |
| 78 | Actividades de sindicatos | 9420 | NE como actividad económica; preservar la distinción con el derecho de asociación sindical reconocido en el propio numeral |
| 79 | Otras asociaciones | 9491, 9492, 9499 | NE |

**Importante:** en las filas mixtas, la sigla resume solo la clasificación inicial del numeral. La fila no sustituye la lectura de sus excepciones, sujetos, condiciones ni remisiones. Las actividades de una misma fila pueden tener tratamientos diferentes según el actor o el servicio concreto.

## 4. Lectura transversal para el diseño estatutario

### 4.1 Cuatro preguntas distintas

Para cada actividad propuesta, PymeCore debe contestar en este orden:

1. **Admisibilidad del actor:** ¿la actividad está permitida a una empresa privada/MIPYME privada, o el numeral la reserva, prohíbe o condiciona?
2. **Admisibilidad de la forma:** ¿existe alguna regla específica que afecte S.R.L. o S.U.R.L., o la limitación es independiente de la forma?
3. **Habilitación de la actividad:** ¿se exige licencia, autorización, concesión, certificación, inscripción, habilitación profesional, contrato con entidad estatal o aprobación previa?
4. **Condiciones de operación:** ¿qué requisitos técnicos, ambientales, sanitarios, laborales, de seguridad, infraestructura, trazabilidad, información, inspección o supervisión se aplican?

Una respuesta positiva a la primera pregunta no resuelve las otras tres.

### 4.2 No confundir objeto social y licencia

La inclusión de una actividad en el objeto social no otorga licencia ni sustituye una autorización administrativa. A la inversa, la existencia de una licencia no permite ampliar el objeto social más allá de lo jurídicamente admisible. Las versiones formalizables deben describir actividades de manera precisa y compatible con el régimen de habilitación.

### 4.3 Tratamiento diferenciado por dimensión

El Decreto 160 menciona expresamente a empresas privadas y MIPYMES privadas, pero algunos numerales reservan habilitaciones a un tipo de actor, usan excepciones particulares o remiten a normas sectoriales. Por ello, la matriz no debe trasladar automáticamente a empresas de más de cien personas ocupadas una excepción escrita solo para MIPYMES, ni negarles una posibilidad cuando el propio texto las incluya. Cada fila debe registrar literalmente los sujetos nombrados y resolver la aplicación a la categoría empresarial concreta con fuente y criterio jurídico.

## 5. Disposiciones transversales que afectan la matriz

- **Arrendamiento a residentes en el exterior:** la Disposición Especial Primera establece deber de informar al órgano facultado del MININT datos de identificación del arrendatario y acompañantes.
- **Zona Priorizada para la Conservación:** la Disposición Especial Segunda requiere consulta a la Oficina del Historiador o del Conservador a través de la institución legalmente facultada.
- **CNAE:** sirve de referencia, pero la descripción literal del Anexo prevalece.
- **Revisión normativa:** el Consejo de Ministros revisa como mínimo cada dos años el Decreto; los organismos rectores debían emitir disposiciones de implementación en siete días. Hay que localizar y verificar esas normas de desarrollo, no presumir que fueron emitidas ni que su texto es uniforme.

## 6. Prioridades de investigación sectorial

| Prioridad | Bloque | Verificaciones pendientes esenciales |
|---|---|---|
| Crítica | Constitución, objeto social y registro | Correspondencia entre actividad, objeto social, forma S.R.L./S.U.R.L., autorización constitutiva y registro |
| Crítica | Decreto 160 y actos de implementación | Localizar normas ministeriales posteriores, procedimientos, autoridades, plazos, formularios y supervisión basada en riesgo |
| Alta | Salud, medicamentos, óptica, rehabilitación y productos sanitarios | Autoridad reguladora, registros, habilitación de establecimientos, profesionales, importación, fabricación, distribución y publicidad |
| Alta | Educación y cuidado infantil | Resolución 30/2026 MINED y demás disposiciones de desarrollo; diferenciar cuidado infantil, clases no formales y enseñanza oficial |
| Alta | Energía, minería y recursos naturales | Concesiones, permisos, autoridad minera/energética, evaluación ambiental, seguridad industrial y régimen de inversión |
| Alta | Alimentos, agricultura, pesca y veterinaria | Inocuidad, sanidad animal/vegetal, permisos de pesca, trazabilidad, transporte, almacenamiento y comercialización |
| Alta | Transporte, logística, terminales y turismo | Licencias de transporte, seguridad operacional, concesiones, activos estatales, aduanas y transporte internacional |
| Alta | Finanzas, seguros, pagos y cambio | Reserva de actividad, licencia del BCC, entidades autorizadas y límites a intermediación |
| Alta | Química, sustancias peligrosas y residuos | Autorizaciones MININT, ambientales, almacenamiento, transporte, gestión y certificaciones |
| Media-alta | Telecomunicaciones, software y ciberseguridad | Delimitar servicios prohibidos frente a desarrollo de software, soporte, consultoría y servicios TIC no incluidos |
| Media-alta | Construcción e instalaciones técnicas | Licencias de construcción, proyectos, certificación, responsabilidad profesional, seguridad y uso del suelo |
| Media | Comercio y manufactura | Productos restringidos, importación, distribución mayorista, etiquetado, metrología, calidad y protección al consumidor |
| Media | Cultura, audiovisual, deporte y eventos | Autorizaciones culturales, derechos de autor, representación artística, espacios públicos y contratos con entidades estatales |
| Media | Servicios profesionales y administrativos | Habilitación profesional, certificación, independencia, incompatibilidades y alcance de cada servicio |

## 7. Registro de normas sectoriales detectadas inicialmente

| Norma | Materia | Estado de la verificación |
|---|---|---|
| Decreto 160/2026, GOC-2026-412-O62 | Actividades no autorizadas o condicionadas | Texto íntegro del ejemplar de Gaceta localizado; pendiente incorporar el PDF al repositorio y completar cotejo visual/huella |
| Decreto 107/2024, GOC-2024-446-O78 | Listado anterior de actividades no autorizadas | Derogado expresamente por Decreto 160; conservar solo como antecedente |
| Decreto-Ley 373 | Creador audiovisual y cinematográfico independiente | Remisión expresa en el numeral 35 y excepciones del 70; revisar texto vigente y desarrollo |
| Resolución 30/2026 del MINED, GOC-2026-540-O78 | Procedimiento de atención y control de actividades de actores no estatales en educación | Detectada; requiere cotejo del PDF primario, requisitos por actividad y alcance subjetivo |

La Resolución 30/2026 del Ministerio de Educación se publicó en la Gaceta Oficial Ordinaria No. 71/2026, identificador **GOC-2026-477-O71**, de 2 de septiembre de 2026 (páginas 2105 y siguientes). No debe confundirse con la Resolución 30/2026 del Ministerio de Cultura publicada en la Gaceta No. 78/2026, que es una norma distinta.

## 8. Modelo de datos que tendrá cada fila de la matriz final

Campos mínimos:

- Identificador interno y numeral normativo.
- Sector y actividad en descripción literal.
- Código CNAE referencial.
- Norma base, artículo/numeral, Gaceta, página y URL del PDF.
- Categoría (PA/NE/TCP/AC/permitida bajo otras normas).
- Sujetos expresamente incluidos y excluidos.
- Aplicabilidad a MIPYME privada / empresa privada >100 personas ocupadas / S.R.L. / S.U.R.L.
- Autoridad competente y fundamento de competencia.
- Instrumento requerido: licencia, autorización, certificación, concesión, inscripción, habilitación profesional, contrato u otro.
- Condiciones previas y de operación.
- Normas complementarias y modificaciones/derogaciones.
- Evidencia documental y estado de verificación.
- Riesgo de interpretación y cuestiones pendientes.
- Regla de configuración estatutaria: excluir, permitir condicionado, módulo especial o cláusula de objeto.
- Fecha de última comprobación y responsable de revisión.

## 9. Bloqueos para declarar una actividad apta

Una actividad no podrá marcarse como habilitada o lista para incorporarse a una versión formalizable si concurre cualquiera de estos supuestos:

- No se ha cotejado la descripción literal del Anexo o existe discrepancia entre texto y código.
- No está identificada la autoridad competente o el instrumento habilitante.
- La habilitación depende de una norma de desarrollo que no se ha localizado.
- La excepción se refiere a otro tipo de actor y no se ha fundamentado su extensión.
- Se desconoce si la licencia es previa a la constitución, previa al inicio o exigible durante la operación.
- Falta verificación de requisitos técnicos, ambientales, sanitarios, de seguridad, profesionales o de infraestructura.
- Existe conflicto entre la actividad descrita en el objeto social y el régimen de autorización.

## 10. Fuentes y reservas

**Fuente primaria de referencia:** Decreto 160/2026, GOC-2026-412-O62, Gaceta Oficial Ordinaria No. 62, 28 de julio de 2026. PDF oficial anunciado por el portal de la Gaceta: https://www.gacetaoficial.gob.cu/sites/default/files/goc-2026-o62.pdf

Se localizó el texto íntegro del PDF de diez páginas mediante una copia digital del ejemplar de Gaceta. La URL oficial indicada debe descargarse y cotejarse; si no resulta accesible, se conservará el PDF alternativo identificando claramente su procedencia y limitaciones. No se afirmará autenticidad criptográfica hasta calcular SHA-256 sobre el archivo descargado y comparar metadatos/visuales.

**Fuente de detección secundaria:** https://www.cibercuba.com/s/gacetaoficial/decreto-160-de-2026-de-consejo-de-ministros — útil para localizar texto y referencias, no sustituye la Gaceta oficial.

**Reserva general:** esta versión no constituye dictamen jurídico definitivo ni acredita que todas las normas sectoriales hayan sido localizadas. El inventario es un punto de partida para una revisión normativa por bloques. Ninguna fila autoriza por sí sola a ejercer una actividad.


## 11. Primera norma sectorial de desarrollo cotejada: educación

**Resolución 30/2026 del Ministerio de Educación, GOC-2026-477-O71**, Gaceta Oficial Ordinaria No. 71, 2 de septiembre de 2026, páginas 2105–2111. La identificación se ha cotejado con el sumario de la Gaceta No. 71: el mismo número de resolución existe en otros organismos, por lo que siempre se debe registrar ministerio + número + identificador GOC.

La norma actualiza el procedimiento de atención y control de cinco actividades no estatales: cuidado de niños, clases de idioma, servicios de repaso, taquigrafía y mecanografía.

### Requisitos comunes (artículo 1)
- Graduación de nivel superior o medio superior, salvo cuidado de niños.
- Certificado de salud de aptitud.
- Conducta social acorde con los principios y valores que la norma enuncia.
- Enseñanza de símbolos nacionales conforme a la capacidad de aprendizaje.
- Presencia personal adecuada.
- Materiales impresos o audiovisuales conformes a las exigencias educativas establecidas.
- Ausencia de peligros potenciales en el área de actividad.

### Cuidado de niños (arts. 5–13)
- Casa de Cuidado Infantil en locales, casas u otros inmuebles destinados al fin.
- Certificado de curso de habilitación para quienes ejercen.
- Restricción por sanciones por delitos relacionados con niños.
- Aval de la Dirección General de Educación Municipal, que acredita delimitación segura del área, espacio de estancia/movilidad y mobiliario/materiales adecuados.
- Curso de habilitación y certificación de preparación con frecuencia bianual.
- Cumplimiento de exigencias de afecto, respeto, higiene, alimentación, sueño, seguridad y licencia sanitaria del MINSAP.
- Posibilidad de retiro de autorización ante violaciones de higiene, atención y seguridad.

### Clases de idioma (art. 14)
- Local con condiciones higiénico-sanitarias.
- Certificado de dominio mínimo B1 expedido por escuela de idiomas del MINED o institución acreditada.
- Materiales y mobiliario apropiados.
- Actualización de saberes y habilidades cada dos años.

### Servicios de repaso (arts. 17–20)
- Habilitación de quienes ejercen, con exención para docentes activos en los cursos/certificación que la norma indica.
- Desarrollo después de que el docente y el estudiante hayan cumplido las actividades y horarios de su institución.
- Exclusiones: no usar cuadernos de trabajo de estudiantes, locales de instituciones, no expedir títulos/certificaciones ni utilizar el permiso para otros fines.
- Deberes de control de directores de centros educativos sobre docentes activos y alumnos atendidos.

### Taquigrafía y mecanografía (art. 21)
- Títulos, certificados o constancias de habilidades técnicas.
- Iluminación, ventilación y ergonomía.
- Equipos en buen estado y con protecciones eléctricas.
- Ambiente de respeto y comunicación.

### Consecuencia para PymeCore
El Decreto 160, numeral 63, limita algunas actividades educativas a trabajadores por cuenta propia y condiciona otras; la Resolución 30/2026 detalla requisitos individuales para su ejercicio. **No debe interpretarse que la existencia de un procedimiento para actores no estatales habilita automáticamente a una S.R.L./S.U.R.L. a impartir esas actividades**: el tipo de actor permitido debe leerse junto con el numeral 63 y con las disposiciones de constitución/objeto social. Antes de ofrecer un módulo de educación para una sociedad, verificar si la actividad está jurídicamente disponible para empresas privadas o únicamente para TCP, y evitar cualquier versión estatutaria que atribuya a la sociedad una actividad reservada.

**Estado:** texto íntegro de la resolución localizado en reproducción digital de Gaceta; pendiente incorporar PDF binario al repositorio, verificar huella SHA-256 y cotejo visual de sus páginas.

## 12. Corrección de trazabilidad
La referencia previa en esta matriz a “GOC-2026-540-O78” para la Resolución 30/2026 del MINED era incorrecta y queda sustituida por **GOC-2026-477-O71**. GOC-2026-540-O78 corresponde a la Ley 189/2026, Código de Trabajo. La Resolución 30/2026 del Ministerio de Cultura en Gaceta No. 78 es una norma diferente.


## 13. Recepción del PDF de Gaceta No. 62/2026 y estado de cotejo

El PDF fue adjuntado al Issue #13: [comentario de recepción](https://github.com/Osleyder1985/PymeCore/issues/13#issuecomment-7529024109). Su verificación técnica terminó con éxito en Actions run #6. El archivo tiene 260.866 bytes, 10 páginas, 10 extracciones no vacías y SHA-256 `a73c32446a5f8ec7eb038c80780fe4f5a8ed9ca712b8dcd458959c0802b8b163`. Las diez páginas fueron renderizadas y revisadas en una hoja de contacto.

La ejecución procesó los 13 PDF del corpus: 1.034 páginas y 1.034 archivos de texto por página, sin extracciones vacías. Artefacto: ID `16207754075`, digest ZIP `493060e41b51701964d2aa1c28f799440e9cb9f3f2177a53b1a5e77b191944b0`. [Actions run #6](https://github.com/Osleyder1985/PymeCore/actions/runs/48145705995).

La revisión del ejemplar confirma 79 numerales en el Anexo Único, artículos 1–5, dos disposiciones especiales y cuatro finales. La matriz sigue siendo una línea base inicial: cada numeral y sus excepciones deben someterse a revisión jurídica sectorial individual, así como a búsqueda de normas de implementación. El hash identifica los bytes descargados y no acredita por sí solo autenticidad jurídica ni cotejo criptográfico con el portal oficial.


## 14. Módulo sectorial de comercio interior — Gaceta No. 69/2026

Se identificó la Gaceta Oficial Ordinaria No. 69, de 28/08/2026 (46 páginas), con ocho disposiciones relevantes: Decreto-Ley 129/2026 GOC-2026-466-O69; Decreto 167/2026 GOC-2026-467-O69; Decreto 168/2026 GOC-2026-468-O69; Resolución 195/2026 MFP GOC-2026-469-O69; Resoluciones 15, 23, 24 y 25/2026 MINCIN GOC-2026-470/471/472/473-O69.

**Estado de la fuente:** texto consultado en reproducción digital de la Gaceta; PDF oficial identificado en https://www.gacetaoficial.gob.cu/sites/default/files/goc-2026-o69.pdf, pero no accesible durante esta revisión. Copia digital de consulta: https://www.cibercuba.com/s/gacetaoficial/pdf/goc-2026-o69.pdf. El PDF binario no se ha adjuntado ni procesado en Actions; no se atribuye hash ni autenticidad técnica.

### 14.1 Decreto 167/2026 — Del Comercio Interior (GOC-2026-467-O69)

Establece el marco general del comercio interior mayorista y minorista, derechos y obligaciones de comercializadores y régimen de contravenciones. El artículo 6 exige comercializadores debidamente autorizados; los artículos 15 y 16 regulan derechos y obligaciones; el artículo 73 sanciona ejercer actividad comercial sin licencia con multa y clausura temporal hasta obtenerla. Su Disposición Final Segunda encarga al MINCIN dictar normas de implementación en treinta días. Debe integrarse con el numeral 25 del Anexo del Decreto 160: el comercio mayorista no está autorizado a TCP; las restantes operaciones siguen sujetas a productos restringidos y licencias.

### 14.2 Decreto 168/2026 — Del Registro Central Comercial (GOC-2026-468-O69)

El Registro Central es un registro público de permisos y licencias. La inscripción obligatoria es condición de legitimidad de la actividad comercial (arts. 1.2 y 4.a). Para personas jurídicas, el artículo 5.1 exige, entre otros documentos y condiciones, actividad aprobada en objeto social o actividades secundarias, certificado de personalidad jurídica, canales de pago electrónico y declaración responsable de cumplimiento técnico. La declaración se comprueba dentro de los 60 días naturales posteriores a la licencia; el incumplimiento puede determinar su revocación (art. 5.2–3).

El artículo 21 establece inscripción obligatoria para comercio mayorista y minorista; cuando se realicen ambos se solicitan inscripciones diferenciadas. Si se comercializa en CUP y divisas, se requieren licencias para cada moneda. El artículo 26 prevé hasta 10 días naturales para tramitar inscripción/reinscripción/actualización/duplicado y otorgar licencia. El artículo 28 establece licencias en CUP o divisas con vigencia de hasta tres años. La licencia es específica del establecimiento/actividad y no sustituye la admisibilidad sectorial del Decreto 160.

### 14.3 Resoluciones de implementación MINCIN/MFP

- **Resolución 15/2026 MINCIN (GOC-2026-470-O69):** deroga las Resoluciones 56/2024 y 18/2025 sobre comercio mayorista. No deroga el requisito de licencia ni las restricciones del Decreto 160.
- **Resolución 23/2026 MINCIN (GOC-2026-471-O69):** aprueba el Clasificador de Establecimientos Comerciales y deroga la Resolución 139/2019.
- **Resolución 24/2026 MINCIN (GOC-2026-472-O69):** requisitos técnicos generales: canales de pago electrónico, permisos/licencias, correspondencia del objeto social, identificador visual, instrumentos de medición certificados y condiciones para comprobar bienes/equipos. Mayorista: almacén propio o contratado categorizado al menos en primer nivel tecnológico. Minorista: información al consumidor sobre productos/precios/unidades, medios de manipulación de refrigerantes cuando proceda, higiene de utensilios/materiales. Establece verificación posterior y revocación si no se cumplen los requisitos.
- **Resolución 195/2026 MFP (GOC-2026-469-O69):** tarifas máximas en divisas para servicios de trámites de licencia comercial, aplicables a comercializadores que operan en divisas.
- **Resolución 25/2026 MINCIN (GOC-2026-473-O69):** tarifas máximas en CUP para servicios del Registro Central Comercial.
- **Decreto-Ley 129/2026 (GOC-2026-466-O69):** deroga el Decreto-Ley 155 sobre decomiso vinculado al régimen registral anterior; revisar articulación con el régimen contravencional del Decreto 167 y las normas vigentes de sanciones.

### 14.4 Consecuencias para PymeCore

La matriz y los formularios estatutarios deben tratar separadamente: (1) objeto social/personería, (2) admisibilidad del actor conforme al Decreto 160, (3) inscripción y licencia comercial del establecimiento o actividad, (4) declaración responsable y verificación técnica posterior, (5) clasificación tipológica del establecimiento, (6) moneda de operación y licencia correspondiente, y (7) sanciones y revocación. No debe generarse una conclusión de “actividad habilitada” solo porque el objeto social la contemple o porque se haya derogado una restricción previa.

**Pendiente:** cotejar estas disposiciones contra el PDF binario de Gaceta No. 69, incorporar dicho ejemplar al Issue #13 y al workflow del PR #15, y verificar posibles normas complementarias posteriores al 28/08/2026.


## 15. Adenda de trazabilidad — recepción del PDF de Gaceta No. 69/2026

El ejemplar `goc-2026-o69_0.pdf` fue adjuntado al [Issue #13](https://github.com/Osleyder1985/PymeCore/issues/13#issuecomment-7530713746) y añadido al script y al workflow del [PR #15](https://github.com/Osleyder1985/PymeCore/pull/15). Ejecuciones automáticas de verificación: [Actions #7](https://github.com/Osleyder1985/PymeCore/actions/runs/48157697776) y [Actions #8](https://github.com/Osleyder1985/PymeCore/actions/runs/48157707090).

**Resultado técnico (Actions run #8):** ejecución `48157707090` terminó con `success`. El PDF adjunto se descargó como `application/pdf`; tamaño 411.785 bytes; 46 páginas; SHA-256 `e45708f2e634558d709def27162d47c20d651cdba2387b4bd1c441708a85e97f`. Las 46 páginas se extrajeron sin textos vacíos y se renderizaron/revisaron visualmente en hojas de contacto, sin páginas en blanco ni anomalías evidentes de composición. El corpus del workflow contiene 14 PDF, 1.080 páginas y 1.080 archivos de texto no vacíos. Artefacto ID `16214711693`, 14.808.392 bytes, digest ZIP `11af2546acdf0ac0b9e81fb9f10e04f642a7cbf5a477cad4aebc0367ac9f9ce3`, retención hasta el 22/12/2026. [Actions run #8](https://github.com/Osleyder1985/PymeCore/actions/runs/48157707090).

El hash prueba la identidad de los bytes descargados desde el adjunto, no su autenticidad jurídica independiente ni su equivalencia criptográfica con el ejemplar del portal oficial. El análisis jurídico de la sección 14 sigue siendo preliminar y requiere cotejo sustantivo de vigencia, disposiciones complementarias e interpretación normativa.


## 16. Módulo agropecuario — actualización del Decreto 143/2025 por Decreto 161/2026

**Norma de modificación:** Decreto 161/2026 del Consejo de Ministros, identificador **GOC-2026-506-O75**, Gaceta Oficial Ordinaria No. 75, 9 de septiembre de 2026, páginas 2295–2297. La publicación del PDF de la edición fue consultada en FAOLEX; el texto visible contiene el articulado y las disposiciones finales. Fuente: https://faolex.fao.org/docs/pdf/cub247630.pdf

El Decreto 161 modifica el Decreto 143 «De la comercialización de productos agropecuarios y forestales», norma marco que abarca producción, transformación y comercialización, incluidas cosecha, sacrificio, acopio, envasado, beneficio, conservación, procesamiento, transporte, distribución y almacenamiento.

### Cambios jurídicamente relevantes

- **Gobiernos territoriales y contratación:** modifica competencias de gobernadores y consejos de administración municipales en la definición de destinos a contratar, balances, prioridades y control del encargo estatal (arts. 1 y 2).
- **Contratación:** añade que las personas naturales y jurídicas vinculadas a la comercialización que tributan al encargo estatal conciertan los contratos correspondientes (art. 2, nuevo art. 13.3).
- **Precios:** sustituye la regla del artículo 44.1 por el acuerdo entre partes contractuales; contempla precios diferenciados para productos orgánicos certificados y productos de escenarios certificados mediante el Sistema Participativo de Garantía Agroecológica (art. 3).
- **Derogaciones parciales:** deja sin efecto una lista concreta de apartados, incisos, artículos y el capítulo de sistema de información del Decreto 143; no deroga íntegramente el Decreto 143 (Disposición Final Primera).
- **Objeto social/proyecto de trabajo:** elimina expresamente el requisito de tener aprobada la producción y comercialización agropecuaria y forestal en el objeto social o proyecto de trabajo en los artículos enumerados del Decreto 143 (Disposición Final Segunda). Esta modificación no debe confundirse con una dispensa general de objeto social para cualquier actividad, ni con una autorización para actividades que el Decreto 160 reserve o condicione.
- **Texto concordado:** encarga a la Ministra de Justicia publicar dentro de treinta días una versión actualizada, revisada y concordada del Decreto 143 (Disposición Final Tercera).
- **Vigencia:** entra en vigor desde su publicación (Disposición Final Cuarta).

### Regla de aplicación en PymeCore

Para producción/comercialización agropecuaria, no bloquear automáticamente una operación por la ausencia de la actividad en el objeto social cuando el supuesto concreto esté comprendido en los artículos expresamente modificados por la Disposición Final Segunda del Decreto 161. La regla de configuración debe, sin embargo, exigir comprobar: (1) sujeto que produce/comercializa; (2) encargo estatal y contrato, cuando procedan; (3) balances/destinos priorizados y reglas territoriales; (4) inocuidad, calidad, sanidad animal/vegetal y demás autorizaciones sectoriales; (5) precios aplicables y certificación orgánica/agroecológica cuando se invoquen; (6) categoría y límites del Decreto 160/2026. La supresión del requisito de objeto social no deroga las restricciones del Anexo del Decreto 160 ni los demás permisos sectoriales.

**Estado:** texto del Decreto 161 cotejado en el PDF publicado por FAOLEX, con identificador GOC y páginas visibles. Pendiente integrar el ejemplar PDF al corpus propio y revisar el texto concordado del Decreto 143 cuya publicación fue ordenada por la Disposición Final Tercera.

## 17. Módulo de petróleo y gas — Decreto-Ley 135/2026 y Decreto 184/2026

**Fuentes normativas:** Decreto-Ley 135/2026 «De Petróleo y Gas», identificador **GOC-2026-605-O85**, y Decreto 184/2026, Reglamento del Decreto-Ley 135, identificador **GOC-2026-606-O85**, ambos publicados en la Gaceta Oficial Ordinaria No. 85 de 12 de octubre de 2026. El reglamento ocupa las páginas 21–67 de la edición. Fichas y texto: https://www.cibercuba.com/s/gacetaoficial/decreto-ley-135-de-2026-de-consejo-de-estado y https://www.cibercuba.com/s/gacetaoficial/decreto-184-de-2026-de-consejo-de-ministros. La ficha de la edición y sus identificadores GOC también se contrastaron en https://www.directoriocubano.com/servicios/gaceta-oficial/2026/ordinaria/85/.

El Decreto-Ley 135 establece el régimen jurídico de exploración, explotación, refinación, transporte, almacenamiento y comercialización de petróleo, gas y derivados, tanto en tierra como en la plataforma continental y zona económica exclusiva. Entró en vigor siete días después de su publicación, el 19 de octubre de 2026. El Decreto 184 desarrolla el régimen y regula, entre otras materias, el Registro Central Minero Petrolero de Permisos y Licencias, la concesión de derechos, la evaluación y acreditación de entidades, contratos de producción compartida, concesiones petroleras, venteo/quema de gas y cierre de pozos/campos.

### Impacto sobre el Anexo del Decreto 160

Los numerales 3, 9, 21, 22 y 27 del Anexo del Decreto 160 ya contienen límites relativos a extracción de petróleo y gas, refinación, energía, combustibles gaseosos y transporte por tuberías/gasolineras. Los nuevos Decreto-Ley 135 y Decreto 184 aportan un régimen sectorial especial y procedimientos de registro, evaluación, acreditación y otorgamiento de derechos. No se deben interpretar como una apertura general del sector a empresas privadas: cualquier admisión debe satisfacer simultáneamente la categoría del numeral aplicable, el régimen especial petrolero y los instrumentos de derecho/concesión correspondientes.

### Regla de configuración

PymeCore debe separar, como mínimo, exploración, explotación, refinación, transporte, almacenamiento, comercialización, servicios auxiliares y actividades técnicas contratadas. Para cada una debe comprobar: (1) numeral del Anexo y categoría; (2) tipo de actor admitido; (3) acreditación/evaluación de entidad; (4) inscripción en el Registro Central Minero Petrolero; (5) permiso, licencia, concesión o contrato de producción compartida; (6) autorizaciones ambientales, de seguridad industrial y cierre; (7) vigencia y obligaciones de información. Los servicios auxiliares o profesionales no se deben equiparar a la titularidad de derechos petroleros.

**Estado:** identificadores, objeto general y estructura del reglamento contrastados con fichas de la Gaceta y texto publicado. La lectura integral artículo por artículo de ambos instrumentos, sus anexos y disposiciones derogatorias queda pendiente; por tanto, no se declara completado el análisis de petróleo y gas.

## 18. Control de calidad y prioridades de la siguiente iteración

1. Obtener e incorporar la versión concordada del Decreto 143 ordenada por el Decreto 161 y cotejarla contra la norma modificativa, para evitar usar artículos derogados o numeraciones desactualizadas.
2. Incorporar al corpus los PDF de las Gacetas No. 75 y 85 y ejecutar extracción, recuento de páginas, SHA-256 y revisión visual, manteniendo la procedencia declarada por el responsable del proyecto para los ejemplares que él aporte.
3. Completar lectura integral del Decreto-Ley 135 y Decreto 184 antes de traducir el régimen petrolero a reglas de admisibilidad.
4. Continuar con transporte, salud y alimentos/inocuidad, priorizando las normas que incidan directamente en numerales AC/TCP/NE del Anexo.
5. Registrar por separado la fecha de consulta de reproducciones digitales, la identificación GOC y la comprobación técnica del ejemplar PDF. Un hash acredita identidad de bytes, no por sí solo la vigencia o interpretación jurídica.


## 19. Módulo de transporte y logística — Decreto 160/2026 y habilitaciones sectoriales

**Corte de investigación:** 8 de diciembre de 2026. **Estado:** análisis normativo inicial; no equivale a dictamen de admisibilidad ni acredita que una licencia concreta esté disponible para un actor determinado.

### 19.1. Regla matriz: numerales 27–32 del Anexo Único

La Sección G del Anexo del Decreto 160/2026 diferencia seis grupos y no permite tratar «transporte» como una actividad única:

| Numeral | Actividad | Regla expresa del Decreto 160/2026 | Consecuencia para la evaluación |
|---:|---|---|---|
| 27 | Transporte por tuberías, incluida explotación de gasolineras (4930) | No autorizado a TCP; autorizable/condicionado para empresas privadas, MIPYMES privadas y CNA mediante concesión administrativa, asociación económica, empresa mixta nacional y modalidades de inversión extranjera; servicentros sujetos a normas especiales | Exigir identificar si se trata de conducción por tuberías o explotación de servicentro; no inferir habilitación solo del objeto social. Coordinar con el módulo petrolero de la sección 17 |
| 28 | Transporte marítimo internacional, de crucero y turístico (5011, 5012) | No autorizado a actores no estatales; se ordena mediante concesión administrativa, asociación económica, empresa mixta nacional y modalidades de inversión extranjera | No presentar como actividad directamente abierta a una empresa privada. Identificar la modalidad de participación y el título concesional/asociativo |
| 29 | Explotación de terminales, estaciones ferroviarias, carreteras, peajes, puentes y túneles (5221) | No autorizado a TCP; empresas privadas, MIPYMES privadas y CNA pueden ejercerla mediante concesión administrativa, arrendamiento y demás derechos reales sobre activos estatales | Verificar titularidad del activo, derecho de uso/explotación, plazo, alcance, obligaciones de servicio e inversiones |
| 30 | Servicios vinculados al transporte acuático (5222) | Autorizable/condicionado; el salvamento de embarcaciones menores y la operación de marinas autorizadas pueden ser ejercidos por actores no estatales; marinas por arrendamiento, usufructo oneroso o concesión | Separar servicios auxiliares, salvamento y operación de marina; comprobar autorización y título sobre la instalación |
| 31 | Servicios vinculados al transporte aéreo (5223) | No autorizado a TCP; servicios no críticos y otros que no pongan en riesgo la seguridad aérea pueden ser ejercidos por empresas privadas, MIPYMES privadas y CNA previa autorización o mediante asociación económica | Identificar el servicio concreto y su criticidad; no extender la excepción de servicios no críticos a operación aeroportuaria, navegación o funciones de seguridad |
| 32 | Servicios transitarios, agentes de aduanas y de buques, y documentos de transporte (5229) | No autorizado a actores económicos no estatales | No habilitar como actividad propia de la sociedad por la sola obtención de una licencia general de transporte; diferenciar tareas auxiliares contratadas que no constituyan la actividad reservada |

La interpretación debe respetar los artículos 3–5 del Decreto 160: las restricciones se interpretan literalmente, sin analogía ni extensión; la descripción del Anexo prevalece sobre el CNAE. La condición de actividad no incluida o de servicio auxiliar no sustituye las licencias, concesiones y límites establecidos por otras normas.

### 19.2. Licencia de Operación de Transporte — Resolución 140/2024

La Resolución 140/2024 del Ministerio del Transporte, publicada en Gaceta Oficial Ordinaria No. 78 de 19 de agosto de 2024, regula el procedimiento de la Licencia de Operación de Transporte (LOT) y se mantiene como referencia sectorial localizada en esta investigación. Su artículo 2 alcanza a personas naturales y jurídicas nacionales o extranjeras radicadas o autorizadas en Cuba que presten servicios terrestres, marítimos, fluviales o lacustres, así como servicios auxiliares y conexos.

Puntos que deben reflejarse en el modelo:

- La licencia es nominativa e intransferible; se expide a quien la solicita y reúne los requisitos.
- Se otorga una licencia o comprobante por cada actividad aprobada, según corresponda.
- El documento identifica el objeto y descripción del servicio, medio, ámbito geográfico y modalidades autorizadas.
- El artículo 6 enumera servicios sujetos a licencia, incluidos transporte de cargas y pasajeros, renta/arrendamiento de medios, operación de terminales, marinas, contenedores, agencias y servicios auxiliares/conexos.
- Las actividades no incluidas en el listado y no comprendidas en las actividades no autorizadas requieren consulta al Ministro del Transporte para su tramitación.

**Regla de diseño:** registrar la LOT como habilitación distinta del objeto social y del permiso de uso del activo. Una LOT no desplaza las prohibiciones del numeral 28 o 32 ni sustituye concesiones y autorizaciones específicas. Antes de aplicar la Resolución 140/2024 a una actividad concreta, comprobar que no haya sido modificada o complementada por disposiciones posteriores y cotejar el texto íntegro en el ejemplar oficial.

### 19.3. Transporte turístico y alquiler — Resolución 70/2026

La Resolución 70/2026 del Ministerio de Turismo, de 31 de agosto de 2026, se publicó en la Gaceta Oficial Ordinaria No. 73 de 3 de septiembre de 2026, páginas 40–45. Aprueba el Reglamento para la Actividad de Transporte Turístico y deroga la Resolución 121/2005.

Su ámbito comprende empresas estatales, modalidades de inversión extranjera y formas de gestión no estatal autorizadas para transporte turístico terrestre. Distingue el alquiler de vehículos de la prestación de transporte turístico. Entre los requisitos de alquiler figuran flota asegurada, inspección de transporte vigente, licencia operativa de entidad y flota, asistencia técnica vial, atención al cliente, infraestructura de mantenimiento y matrícula turística. Para transporte turístico añade, entre otros, requisitos de equipamiento, limpieza, equipaje, extintor, botiquín y chequeos médicos de conductores profesionales.

La habilitación se solicita ante el Ministerio de Turismo. El texto consultado prevé decisión en treinta días hábiles desde la admisión y licencia por tres años, renovable; después de obtenerla, procede la inscripción en el Registro Turístico Nacional. También exige declaración anual de la flota.

**Regla de aplicación:** la Resolución 70/2026 no debe interpretarse como apertura irrestricta de todo transporte turístico a cualquier actor no estatal. La propia norma limita su ámbito a formas autorizadas y exige licencia del MININTUR; la admisibilidad del servicio debe comprobarse primero frente al numeral pertinente del Decreto 160, el tipo de actor, la modalidad de transporte y la regulación específica. El alquiler turístico de vehículos no se debe confundir automáticamente con la prestación de transporte público o regular de pasajeros.

### 19.4. Vehículos, ensamblaje y seguridad vial — normas de 2026

La Gaceta Oficial Ordinaria No. 65 de 4 de agosto de 2026 publicó tres instrumentos que inciden en la infraestructura material del transporte:

1. **Decreto-Ley 122/2026 (GOC-2026-425-O65):** modificó el artículo 229 de la Ley 109, Código de Seguridad Vial, para autorizar la fabricación y el ensamblaje de vehículos, remolques y semirremolques a partir de la adquisición lícita de partes y piezas, conforme a lo que disponga el Consejo de Ministros. Entró en vigor siete días después de su publicación.
2. **Decreto 163/2026 (GOC-2026-426-O65):** regula transmisión de propiedad, comercialización e importación de vehículos de motor, remolques y semirremolques. Su objeto incluye transmisiones por herencia, compraventa, permuta o donación, inscripción registral, compraventa en comercializadoras, importación y comercialización de piezas y accesorios.
3. **Resolución 52/2026 del MITRANS (GOC-2026-434-O65):** desarrolla aspectos técnicos y administrativos de comercialización, importación, fabricación/ensamblaje y desarme. Regula el Comité Evaluador de Medios Automotores (CEMA), requisitos técnicos de vehículos y condiciones de proveedores, garantías, servicio posventa, compatibilidad con infraestructura vial y normas ambientales.

Estas normas afectan la adquisición, fabricación, ensamblaje y disponibilidad de flota, pero no son por sí mismas títulos para prestar servicios de transporte. Tampoco deben confundirse con la autorización de fabricación/ensamblaje que exige el numeral 16 o el numeral 20 del Anexo del Decreto 160, cuyas condiciones por tipo de actor y certificación técnica deben comprobarse separadamente.

### 19.5. Código de Seguridad Vial concordado

La Edición Especial No. 10, de 10 de agosto de 2026, publicó la Ley 109/2010 «Código de Seguridad Vial» anotada y concordada (GOC-2026-441-ES10), en cumplimiento de la Disposición Final Primera del Decreto-Ley 122. El texto concordado contiene reglas operativas que inciden directamente en transportistas y poseedores legales de vehículos, entre ellas:

- hoja de ruta y recorrido por vías establecidas para vehículos de carga;
- acondicionamiento, sujeción y límites dimensionales de la carga;
- autorizaciones previas para vehículos sobredimensionados o cargas que excedan límites;
- restricciones de circulación y transporte de sustancias peligrosas;
- deberes de identificación de vehículos de carga y pasajeros, registros de flota y documentación entregada al conductor.

La matriz debe registrar estas exigencias como **condiciones operativas y de seguridad vial**, no como criterios que por sí solos resuelvan la admisibilidad societaria. Deben consultarse los artículos concretos del texto concordado y las autorizaciones adicionales aplicables a la carga, vehículo y ruta.

### 19.6. Implicaciones para PymeCore y controles mínimos

Para cada servicio o línea de negocio de transporte, el formulario y el motor de reglas deben exigir una clasificación más precisa que «transporte»:

1. Modalidad: terrestre, ferroviaria, marítima/fluvial/acuática o aérea.
2. Objeto: carga, pasajeros, turístico, alquiler, transporte propio, servicio auxiliar/conexo, terminal/infraestructura, tubería/servicentro o actividad transitara/aduanal.
3. Actor: empresa privada, MIPYME privada, CNA, TCP, empresa estatal o modalidad de inversión extranjera.
4. Numeral y tratamiento del Decreto 160, incluida la literalidad de excepciones.
5. Título sobre los activos: propiedad, arrendamiento, usufructo, concesión u otro derecho habilitante.
6. Habilitaciones: LOT, licencia turística, autorización sectorial, registro y certificación técnica que procedan.
7. Flota: propiedad/posesión legal, matrícula, inspección, seguro, capacidad, mantenimiento y personal habilitado.
8. Seguridad y operación: ruta, hoja de ruta, carga, sustancias peligrosas, equipamiento, trazabilidad, atención al usuario y obligaciones de información.
9. Vigencia, autoridad emisora, alcance geográfico, modalidad y condiciones de renovación de cada título.

**Bloqueos sugeridos:** no permitir que un objeto social genérico de «servicios de transporte y logística» active automáticamente todas las subactividades; no equiparar una licencia de operación con una concesión de infraestructura; no clasificar transitarios/agentes aduanales como simples transportistas; no asumir que la autorización de transporte turístico permite operar transporte marítimo internacional o servicios aéreos; y no extrapolar a TCP las excepciones expresamente limitadas a empresas privadas/MIPYMES/CNA.

### 19.7. Fuentes localizadas y reservas

- Decreto 160/2026, GOC-2026-412-O62, Gaceta Ordinaria No. 62, 28/07/2026: https://www.gacetaoficial.gob.cu/sites/default/files/goc-2026-o62.pdf. Se cotejó la transcripción digital del Anexo, numerales 27–32, con la matriz existente.
- Resolución 140/2024, Gaceta Ordinaria No. 78, 19/08/2024: https://www.cibercuba.com/s/gacetaoficial/resolucion-140-de-2024-de-ministerio-del-transporte.
- Resolución 70/2026, GOC de 03/09/2026, Gaceta Ordinaria No. 73, pp. 40–45: https://www.cibercuba.com/s/gacetaoficial/resolucion-70-de-2026-de-ministerio-de-turismo.
- Decreto-Ley 122/2026, Decreto 163/2026 y Resolución 52/2026, GOC-2026-425-O65, 426-O65 y 434-O65, Gaceta Ordinaria No. 65, 04/08/2026: https://cuba.vlex.com/vid/diario-oficial-republica-cuba-1131524079.
- Ley 109/2010 concordada, GOC-2026-441-ES10, Edición Especial No. 10, 10/08/2026: https://www.directoriocubano.com/wp-content/uploads/dc-gaceta/archive/pdf/2026/08/edicion-especial/010/gaceta.pdf.

**Reservas pendientes:** incorporar los ejemplares PDF de las Gacetas No. 65, 73 y Edición Especial No. 10 al corpus documental y ejecutar los controles técnicos ya definidos para los PDF aportados por el responsable; verificar si existen modificaciones posteriores a las Resoluciones 140/2024 y 70/2026; cotejar artículos, anexos y disposiciones de vigencia contra los ejemplares completos; localizar normas de desarrollo de concesiones, transporte marítimo, puertos, servicios aéreos y terminales; y precisar el régimen de los servicios logísticos auxiliares que puedan confundirse con el numeral 32. La lectura aquí documentada es una clasificación de riesgos y dependencias normativas, no una afirmación de que todas las licencias o concesiones estén abiertas o sean otorgables a cualquier sociedad.

## 20. Módulo de salud, cuidados y servicios sanitarios autorizables

**Corte de investigación:** 8 de diciembre de 2026. Este módulo se refiere a los límites de los numerales 64–66 del Anexo del Decreto 160/2026 y a las habilitaciones específicas identificadas. No convierte la excepción para servicios concretos en autorización para prestar atención médica general.

### 20.1. Regla de admisibilidad del Decreto 160

El numeral 64 (CNAE 8610) declara no autorizadas a actores económicos no estatales las actividades técnicas y profesionales de atención médica y social o vinculadas a los servicios de salud, incluidos los odontológicos, dentro y fuera del Sistema Nacional de Salud, por la reserva del Sistema y el principio de gratuidad. El propio numeral, sin embargo, permite que empresas privadas, MIPYMES privadas y cooperativas no agropecuarias ejerzan, previa autorización, los servicios farmacéuticos, ópticos, de cuidado y de rehabilitación.

El numeral 65 (CNAE 8620) reserva a entidades autorizadas y certificadas por el comité de ética, mediante asociación con la industria biofarmacéutica, las investigaciones médicas y científicas en seres humanos; no es una habilitación general para que una sociedad privada realice ensayos clínicos o investigación biomédica por cuenta propia.

El numeral 66 (CNAE 8720) no autoriza a actores económicos no estatales la atención institucional a personas con trastornos psicosociales y adicciones. Debe diferenciarse de los servicios de cuidado de adultos mayores o personas con discapacidad que el propio Anexo y sus normas de desarrollo habilitan bajo condiciones específicas.

**Regla de lectura:** el objeto social o la autorización de una actividad auxiliar no permite anunciar, contratar ni prestar consultas médicas, odontología, diagnóstico, tratamiento clínico, hospitalización, investigación en seres humanos o atención institucional de adicciones si el supuesto cae dentro de las reservas expresas. La excepción debe corresponder exactamente al servicio autorizado.

### 20.2. Marco general — Ley 165/2023 de Salud Pública

La Ley 165/2023, identificador **GOC-2026-122-O9**, fue publicada en la Gaceta Oficial Ordinaria No. 9 de 23 de enero de 2026. Establece principios de organización y funcionamiento de los servicios de prevención, atención, protección y recuperación de la salud; reconoce el carácter público y gratuito de los servicios de atención, protección y recuperación, e identifica al Ministerio de Salud Pública como órgano rector.

Su enfoque de «Una Salud» integra salud humana, animal, vegetal y ambiental. Para PymeCore, esto exige separar la actividad económica privada autorizable de las funciones y servicios propios del Sistema Nacional de Salud, y enlazar el análisis de salud humana con los controles veterinarios, alimentarios y ambientales cuando corresponda.

### 20.3. Servicios de cuidado de adultos mayores y personas con discapacidad

La Resolución 247/2025 del MINSAP, **GOC-2026-272-O35**, fue publicada en la Gaceta Oficial Ordinaria No. 35 de 21 de abril de 2026. Regula el funcionamiento y control de los servicios de cuidados autorizados a ofrecer por actores económicos no estatales a personas adultas mayores o en situación de discapacidad.

Requisitos y controles que deben convertirse en campos independientes:

- Aval de cumplimiento de requisitos previos emitido por el Director General de Salud municipal; la norma prevé un plazo de cinco días desde la solicitud.
- Local en buenas condiciones, accesible y sin barreras arquitectónicas, con electricidad, agua potable, iluminación y ventilación adecuadas, y entorno ambiental sano.
- Personal de cuidado certificado por las escuelas territoriales; el titular también debe acreditar su capacitación.
- Licencia sanitaria y autorización de la autoridad competente.
- Reserva de al menos el 10 % de las capacidades para necesidades de interés social.
- Modalidades diurnas, permanentes y combinadas; máximo de 60 personas por local.
- Protocolos de atención, coordinación con el área de salud, evaluación médica periódica, manejo de medicamentos dentro de los límites descritos por la norma, traslado a centros sanitarios y atención de urgencias por el Sistema Integral de Urgencia.
- Requisitos de infraestructura, accesibilidad, suministro alternativo de energía, agua, saneamiento, ropa, camas y espacio entre camas.
- Control municipal mensual durante el primer año y trimestral después; la autorización puede retirarse ante hechos que afecten la dignidad, autodeterminación, seguridad, salud o calidad de vida de las personas cuidadas.

La Resolución entra en vigor treinta días después de su publicación. La atención médica que brinda el área de salud a los beneficiarios forma parte de los servicios gratuitos del Sistema y no puede incluirse en las tarifas del titular del servicio de cuidado. La tarifa de capacitación de cuidadores fue objeto además de la Resolución 50/2026 del MFP, GOC-2026-273-O35.

### 20.4. Licencia sanitaria y servicios ópticos — Resolución 245/2024 MINSAP

La Resolución 245/2024 del MINSAP, **GOC-2024-457-O78**, publicada en la Gaceta Oficial Ordinaria No. 78 de 19 de agosto de 2024, establece requisitos sanitarios y procedimientos de licencia sanitaria para actividades que incluyen tratamiento de alimentos, cuidados de niños, enfermos, personas con discapacidad y adultos mayores, residencias de cuidado y servicios ópticos autorizados. Deroga la Resolución 137/2021.

La regulación establece licencia sanitaria para actividades o proyectos de producción, almacenamiento, transportación o expendio de alimentos y para determinados servicios de cuidado; incluye requisitos comunes sobre aptitud médica del personal, abasto suficiente de agua y disposición de residuos. Para alimentos establece condiciones estructurales e higiénicas, limpieza, desinfección, control de temperaturas y condiciones especiales para productores y expendio ambulatorio.

**Advertencia de trazabilidad:** una ficha digital consultada bajo el título erróneo «Decreto-Ley 90/2024» mezclaba el encabezado de otra norma con el texto de la Resolución 245/2024. La identificación correcta de esta disposición es Resolución 245/2024 MINSAP, GOC-2024-457-O78. PymeCore debe conservar el identificador correcto y evitar propagar el error de catálogo.

### 20.5. Otras normas sanitarias de 2026 detectadas

- Resolución 174/2025 MINSAP, publicada en Gaceta Ordinaria No. 40 de 6 de mayo de 2026, regula la organización de los servicios de salud sexual y reproductiva dentro del Sistema Nacional de Salud, con protocolos y responsabilidades públicas específicas. No constituye una habilitación para que una sociedad privada preste atención clínica sexual o reproductiva.
- Resolución 115/2026 MINSAP, Gaceta Ordinaria No. 78 de 18 de septiembre de 2026, regula contratación, ubicación, reubicación, promoción, suspensión e inhabilitación de profesionales y técnicos de la salud. Debe revisarse antes de configurar contratación de personal sanitario, aunque la sociedad no preste atención clínica reservada.
- Resoluciones 114/2026 y 116/2026 MINSAP, también publicadas en Gaceta No. 78, regulan enfermedades profesionales y exámenes médicos ocupacionales. Son relevantes para cumplimiento laboral y salud ocupacional, no títulos de admisibilidad de servicios sanitarios privados.
- Resolución 4/2026 MINSAP, Gaceta No. 7 Extraordinaria de 17 de enero de 2026, regula la importación excepcional sin carácter comercial de medicamentos e insumos médicos. No equivale a licencia para importar comercialmente, fabricar, distribuir o vender medicamentos.

### 20.6. Parametrización y bloqueos

Para cada actividad relacionada con salud, PymeCore debe registrar: (1) servicio literal; (2) numeral 64, 65 o 66 aplicable; (3) tipo de actor expresamente admitido; (4) autoridad competente; (5) autorización y licencia sanitaria; (6) establecimiento, alcance y capacidad; (7) profesionales, titulaciones y habilitación; (8) registros de productos o equipos; (9) protocolos, inspección, calidad y seguridad; (10) vigencia, suspensión y revocación.

Bloquear o escalar a revisión jurídica si se intenta: (a) transformar una autorización de óptica, farmacia, rehabilitación o cuidado en una autorización de consulta médica general; (b) ofrecer servicios odontológicos o de diagnóstico clínico bajo nombres comerciales distintos; (c) realizar investigación en seres humanos sin la habilitación y asociación expresamente exigidas; (d) abrir una institución para atención de adicciones o trastornos psicosociales; o (e) cobrar dentro del servicio de cuidado la atención médica gratuita que corresponde al Sistema Nacional de Salud.

**Estado:** marco general, reserva del Decreto 160 y regulación de cuidados contrastados en textos publicados. Quedan pendientes la lectura integral y cotejo con PDF de la Resolución 245/2024, revisión de los procedimientos de autorización de farmacia, óptica y rehabilitación, y análisis de las normas sobre dispositivos médicos, medicamentos, establecimientos y profesionales. No se declara cerrado el sector salud.

## 21. Módulo de alimentos e inocuidad — cadena alimentaria, licencias y trazabilidad

**Corte de investigación:** 8 de diciembre de 2026. Este módulo conecta el Decreto-Ley 9/2020 y su Reglamento con la Ley 165/2023 de Salud Pública, la Resolución 245/2024 MINSAP, el Decreto 161/2026 y las normas de comercio interior. La inocuidad se trata como obligación transversal de la cadena y no como una sola licencia de establecimiento.

### 21.1. Autoridad y alcance de la inocuidad alimentaria

El Decreto-Ley 9/2020 «Inocuidad Alimentaria» (GOC-2020-676-O76), su Reglamento aprobado por Decreto 18/2020 (GOC-2020-677-O76), y la Ley 165/2023 de Salud Pública (GOC-2026-122-O9) forman el núcleo normativo localizado.

La Ley 165 atribuye al MINSAP la rectoría de la vigilancia de la inocuidad de los alimentos y dispone que las reglas sanitarias alcancen elaboración, manipulación, almacenamiento, transportación y expendio. También atribuye al MINSAP las disposiciones de registro sanitario y control de importación, exportación y comercialización de alimentos y aditivos. La gestión se coordina con los órganos competentes de agricultura, industria alimentaria, comercio, normalización y otras autoridades.

El Decreto 18/2020 se aplica a personas naturales y jurídicas que intervienen en la cadena alimentaria, desde o en el territorio nacional, incluidas las inversiones en el sector. Por tanto, el cumplimiento no se limita al vendedor final: comprende producción primaria, procesamiento, envase, almacenamiento, transporte, distribución, servicios de comida, importación y exportación.

### 21.2. Licencias sanitarias de establecimientos, transporte y productos

El Decreto 18/2020, artículos 35–43, regula las licencias Sanitaria y Sanitaria Veterinaria:

- Son obligatorias para actividades de cualquier índole relacionadas con alimentos, según la competencia sanitaria o veterinaria aplicable.
- Se solicitan ante los centros municipales o provinciales correspondientes para establecimientos o instalaciones donde se produzcan, beneficien, procesen, envasen, comercialicen, almacenen, distribuyan o exporten alimentos y productos/materiales conexos.
- Se otorgan después de inspección sanitaria y cumplimiento de requisitos de la autoridad reguladora.
- La licencia ampara exclusivamente el establecimiento o transporte, la actividad y el tipo de producto indicados; no debe tratarse como una habilitación general transferible a toda la sociedad o a todas sus sucursales.
- La autoridad puede retirar la licencia cuando se incumplen las disposiciones sanitarias.

Los artículos 44–53 regulan el Registro Sanitario de alimentos para consumo humano y el registro de alimentos destinados a alimentación animal. El certificado sanitario es relevante para importación y comercialización; la inscripción no exime de inspecciones, certificación ni controles posteriores. Determinados alimentos, aditivos, envases, materiales en contacto, equipos y productos de interés sanitario requieren evaluación y aprobación.

### 21.3. Requisitos operativos a lo largo de la cadena

Los artículos 3–19 del Decreto 18/2020 exigen, entre otros:

- capacitación de manipuladores y productores y evidencia de certificación;
- exámenes médicos preempleo y periódicos de manipuladores;
- higiene personal, buenas prácticas y limpieza/desinfección documentada de establecimientos;
- aprobación y conformidad de contenedores, envases, embalajes y medios auxiliares en contacto con alimentos;
- control de tiempo y temperatura en elaboración, almacenamiento, distribución y venta;
- exclusión de alimentos nocivos, adulterados, contaminados, vencidos o preparados, almacenados y transportados en condiciones insalubres;
- gestión de aditivos, contaminantes, alérgenos y micotoxinas; trazabilidad de cosecha y poscosecha.

Los artículos 54–72 asignan responsabilidad a productores, manipuladores y demás actores; exigen programas de control de alimentos, sistemas de trazabilidad interna, hacia atrás y hacia delante según la función de cada eslabón, registros de origen, materias primas, procesos, controles, fechas y destinos, e información veraz y etiquetado que no induzca a error.

Los artículos 73–80 estructuran el Sistema Nacional de Control y Vigilancia, con inspección basada en riesgos y participación de autoridades y laboratorios reconocidos/acreditados. Los artículos 81–85 regulan controles sanitarios en importación y exportación.

### 21.4. Requisitos específicos de la Resolución 245/2024 MINSAP

La Resolución 245/2024 (GOC-2024-457-O78) desarrolla requisitos sanitarios para producción, almacenamiento, manipulación, transporte y expendio de alimentos. Entre los requisitos descritos en el texto publicado figuran: superficies de trabajo lisas e impermeables, áreas de fregado y utensilios adecuados, limpieza y desinfección sistemáticas, ropa sanitaria, envases autorizados, lavado de manos, cocción por encima de 70 °C durante el tiempo requerido y conservación de refrigerados a 5 °C y congelados a −18 °C. También exige fuentes seguras de materias primas, control de vectores y flujo tecnológico conforme a las disposiciones de la industria alimentaria para productores.

El expendio ambulatorio se limita a productos de bajo riesgo epidemiológico que no requieran conservación especial y cuya exposición ambiental no genere riesgo. No debe extrapolarse esta excepción a comidas preparadas, productos cárnicos, lácteos u otros alimentos perecederos.

### 21.5. Transporte y almacenamiento de alimentos

La licencia sanitaria del transporte es específica para el medio y tipo de producto amparados. PymeCore debe relacionar la matriz de inocuidad con la sección 19 de transporte, sin confundir la LOT con la licencia sanitaria:

- LOT: autoriza el servicio de transporte en el ámbito y modalidad correspondientes.
- Licencia Sanitaria/Sanitaria Veterinaria: habilita el vehículo o instalación y el tipo de producto para la actividad alimentaria.
- Controles de inocuidad: limpieza, segregación, control de temperatura, protección contra contaminación, trazabilidad, documentación de carga y condiciones de transporte.

La posesión de una licencia no debe presumirse extensiva a otros vehículos, almacenes, sucursales, categorías de alimentos o modalidades no descritas en ella.

### 21.6. Agricultura, contratación y comercialización

El Decreto 161/2026 (GOC-2026-506-O75) actualiza parcialmente el Decreto 143 sobre comercialización agropecuaria y forestal, según la sección 16 de esta matriz. La eliminación puntual del requisito de incluir determinadas actividades agropecuarias/forestales en el objeto social o proyecto de trabajo no suprime las obligaciones de inocuidad, sanidad animal/vegetal, trazabilidad, calidad, almacenamiento, transporte ni las categorías del Decreto 160.

El módulo debe vincular cada lote con productor/proveedor, origen, fecha, certificado o declaración aplicable, controles de calidad, almacenamiento, transporte, destinatario y destino comercial. Para productos orgánicos o agroecológicos certificados, conservar la evidencia de certificación cuando se pretenda aplicar el tratamiento diferenciado de precios descrito en la sección 16.

### 21.7. Comercio interior y requisitos del establecimiento

Los Decretos 167/2026 y 168/2026, y las Resoluciones 23, 24 y 25/2026 del MINCIN (Gaceta Ordinaria No. 69 de 28 de agosto de 2026), ya se describen en la sección 14. Para alimentos deben combinarse con las licencias sanitarias, sin sustituirlas:

1. autorización de la actividad y correspondencia con el objeto social cuando proceda;
2. inscripción/licencia del Registro Central Comercial y clasificación correcta del establecimiento;
3. requisitos técnicos del comercio, pagos, información al consumidor y condiciones de almacenamiento;
4. licencia Sanitaria o Sanitaria Veterinaria para establecimiento, transporte y tipo de producto;
5. registro sanitario del producto cuando sea exigible;
6. trazabilidad, etiquetado, control de temperatura, capacitación, limpieza y vigilancia sanitaria.

Una licencia del Registro Central Comercial no equivale a una licencia sanitaria. Del mismo modo, una licencia sanitaria no sustituye el registro comercial ni resuelve la admisibilidad del actor bajo el numeral 25 del Anexo del Decreto 160.

### 21.8. Modelo de datos y bloqueos de PymeCore

Para cada actividad alimentaria, producto, local y vehículo, registrar de forma separada:

- eslabón de cadena: producción primaria, beneficio, procesamiento, envasado, almacenamiento, transporte, distribución, expendio, restauración/catering, importación o exportación;
- actor y actividad admitida bajo el Decreto 160, Decreto 161 y demás normas sectoriales;
- autoridad sanitaria o veterinaria y licencia aplicable;
- identificador del establecimiento/vehículo, domicilio, alcance, tipo de producto, fecha de emisión y vencimiento;
- registro sanitario/certificado del producto, lote, fabricante, origen y destino;
- capacitación y aptitud médica del personal;
- plan de limpieza, desinfección y control de plagas;
- controles de tiempo/temperatura, agua, residuos, envases y materiales en contacto;
- sistema de trazabilidad y registros de proveedores, transformación, transporte y destinatarios;
- inspecciones, hallazgos, medidas correctivas, retención, retirada o revocación.

**Bloqueos recomendados:** (a) no habilitar la venta/producción de alimentos por el mero objeto social o licencia comercial; (b) no reutilizar una licencia sanitaria de un establecimiento o vehículo en otro; (c) no permitir producto sin registro sanitario cuando sea obligatorio; (d) impedir distribución de lotes sin trazabilidad mínima; (e) no aceptar alimentos vencidos, contaminados o transportados fuera de condiciones seguras; (f) exigir revisión de autoridad cuando el producto, aditivo, envase o tecnología requiera aprobación; y (g) escalar cualquier incidente de inocuidad, alerta o fraude alimentario.

### 21.9. Fuentes y reservas

- Ley 165/2023, GOC-2026-122-O9, Gaceta Ordinaria No. 9, 23/01/2026: https://www.cibercuba.com/s/gacetaoficial/ley-165-de-2023-de-asamblea-nacional-del-poder-popular.
- Decreto-Ley 9/2020, GOC-2020-676-O76, y Decreto 18/2020, GOC-2020-677-O76, Gaceta Ordinaria No. 76, 30/10/2020: https://www.cibercuba.com/s/gacetaoficial/decreto-18-de-2020-de-consejo-de-ministros.
- Resolución 245/2024 MINSAP, GOC-2024-457-O78, Gaceta Ordinaria No. 78, 19/08/2024: https://www.directoriocubano.com/servicios/gaceta-oficial/norma/goc-2024-457-o78/.
- Resolución 247/2025 MINSAP, GOC-2026-272-O35, y Resolución 50/2026 MFP, GOC-2026-273-O35, Gaceta Ordinaria No. 35, 21/04/2026: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/ordinaria/35/.
- Decreto 161/2026, GOC-2026-506-O75, Gaceta Ordinaria No. 75, 09/09/2026: https://faolex.fao.org/docs/pdf/cub247630.pdf.

**Reservas pendientes:** incorporar al corpus los PDF de las Gacetas No. 9/2026, 35/2026 y 78/2024, así como los ejemplares de 2020 si no están ya en el repositorio; cotejar los textos íntegros y anexos de la Resolución 245/2024 y de las normas de higiene específicas; revisar procedimientos actuales del Registro Sanitario y licencias sanitarias/veterinarias; identificar normas sectoriales de sanidad vegetal y animal, producción industrial, mataderos, lácteos, pesca, agua y envases; y comprobar modificaciones posteriores al Decreto 18/2020 y Resolución 245/2024. El módulo es una base de cumplimiento, no una certificación sanitaria ni una autorización para comercializar productos.

## 22. Módulo financiero, pagos, fintech, divisas y seguros

**Corte:** 8 de diciembre de 2026. Se distingue entre el uso de servicios bancarios para la tesorería propia y la prestación de servicios financieros a terceros. Utilizar cuentas, transferencias o pasarelas autorizadas no convierte por sí solo a una sociedad en institución financiera; captar fondos, intermediar, conceder crédito como negocio, emitir fondos de pago electrónico, operar billeteras, procesar pagos de terceros, transferir remesas o prestar servicios cambiarios sí exige análisis regulatorio específico.

### 22.1. Marco normativo general

El Decreto-Ley 362/2018 regula la constitución, funcionamiento, supervisión y licencia de instituciones del Sistema Bancario y Financiero, así como de entidades no financieras que prestan servicios de apoyo, cobranza o pago. La licencia del Banco Central de Cuba (BCC) define la clase de institución y las operaciones autorizadas.

El Decreto-Ley 100/2024 «Sobre el Sistema de Pagos», publicado en Gaceta Ordinaria No. 2 de 12/01/2026, regula instrumentos, canales, servicios y supervisión del sistema de pagos. La obligación de una empresa de bancarizar cobros/pagos no le confiere derecho a operar infraestructura o servicios de pago para terceros.

El Decreto-Ley 363/2018, concordado como GOC-2026-321-ES3 (Gaceta Edición Especial No. 3, 20/05/2026), y el Decreto-Ley 118/2026 (GOC-2026-300-O41, Gaceta Ordinaria No. 41, 08/05/2026) contienen el régimen sancionador bancario, financiero y cambiario. Se contemplan multas, vigilancia, cese de la conducta y congelación temporal de cuentas; el texto concordado fija máximos generales de hasta 50.000 CUP para personas naturales y 5.000.000 CUP para personas jurídicas, sin perjuicio de rangos especiales.

### 22.2. Resoluciones 113 y 114/2026 BCC — novedad de Gaceta No. 100

La Gaceta Oficial Ordinaria No. 100, publicada el 7 de diciembre de 2026, contiene dos normas decisivas:

- **Resolución 113/2026 — Agente de Pago de Última Milla.** Una persona natural o jurídica puede actuar mediante contrato de agencia con una institución financiera, en nombre y por cuenta de esta, para entregar efectivo, pagar remesas/giros y recaudar servicios públicos, impuestos y tasas. El agente privado no adquiere licencia para operar un banco, captar depósitos, emitir dinero electrónico ni prestar servicios de pago autónomos. Debe actuar mediante la plataforma y bajo el control de la institución contratante, con verificación de identidad, comprobantes, conciliación y atención de reclamaciones.
- **Resolución 114/2026 — Instituciones Financieras no Bancarias Tecnológicas (IFNBT).** Establece autorización y supervisión de modelos fintech, incluidos fondos de pago electrónico, financiamiento colectivo, agregadores/facilitadores de pago y otras categorías tecnológicas. La clasificación depende de las funciones reales, no del nombre comercial de una aplicación. La constitución de una MIPYME tecnológica no sustituye la licencia del BCC.

Ambas disposiciones entran en vigor siete días después de su publicación. Deben mantenerse separadas la fecha de publicación y la fecha de eficacia. El texto íntegro, anexos y requisitos de capital, gobierno, salvaguarda de fondos, ciberseguridad, prevención de lavado y supervisión deben cotejarse en el PDF de la Gaceta No. 100 antes de parametrizar cada categoría; la síntesis disponible no basta para cerrar esos requisitos.

### 22.3. Pagos electrónicos y proveedores tecnológicos

Una empresa que recibe pagos de sus propios clientes mediante bancos o pasarelas autorizadas no es automáticamente agregador, facilitador, adquirente o procesador. Si enruta pagos de terceros, liquida fondos a comercios, agrega vendedores, custodia saldos, administra instrumentos o procesa operaciones para instituciones, debe detenerse la clasificación automática y exigirse análisis de licencia BCC.

La Resolución 74/2025 BCC (GOC-2026-212-EX38, Gaceta Extraordinaria No. 38, 26/02/2026) modificó la licencia de SERVICIOS DE PAGO RED S.A. y enumera operaciones concretas autorizadas a esa entidad. Es evidencia de que las licencias son individualizadas y no transferibles a otras sociedades.

### 22.4. Divisas y activos virtuales

Deben diferenciarse cuentas en CUP/divisas, operaciones nacionales, operaciones transfronterizas, cuentas en bancos extranjeros, compraventa/intermediación cambiaria, uso de activos virtuales en pagos y prestación de servicios sobre activos virtuales.

La Resolución 4/2026 BCC (Gaceta Extraordinaria No. 46, 23/03/2026) autorizó bajo condiciones a determinadas personas jurídicas a utilizar activos virtuales en pagos transfronterizos vinculados a su objeto social, mediante proveedores licenciados y con obligaciones de reporte. No constituye libertad general para custodiar, intercambiar, transferir o intermediar activos virtuales.

Se detectaron además las Resoluciones 100, 102 y 103/2026 en Gaceta Ordinaria No. 76 y la Resolución 118/2026 BCC en Gaceta Ordinaria No. 87. Sus textos íntegros deben revisarse para cuentas en bancos extranjeros, cuentas denominadas en divisas, asignación de divisas y financiamiento de proyectos de desarrollo local; no se infiere su alcance solo por el título.

### 22.5. Seguros

La contratación de pólizas por una empresa para cubrir activos, responsabilidad civil, vehículos, carga, trabajadores o instalaciones es distinta de desarrollar el negocio asegurador. Emitir pólizas, asumir riesgos de terceros, intermediar, distribuir profesionalmente seguros o gestionar reaseguros exige verificar la legislación especial, autoridad supervisora y licencia.

La investigación de esta iteración no ha permitido cerrar un inventario consolidado y vigente del régimen cubano de aseguradores, corredores, agentes y reaseguro. Por tanto, no se declara la actividad aseguradora permitida ni prohibida en general. **Bloqueo provisional:** todo proyecto cuyo ingreso provenga de asumir riesgos, emitir pólizas, intermediar seguros o cobrar primas por cuenta de aseguradoras requiere dictamen y cotejo de licencia sectorial.

### 22.6. Controles de PymeCore

Registrar separadamente: (1) tesorería propia o servicio a terceros; (2) titularidad y recorrido de fondos; (3) instrumento, canal y moneda; (4) categoría institucional; (5) licencia BCC, titular, operaciones y vigencia; (6) contrato de agencia/proveedor; (7) salvaguarda de fondos de clientes; (8) conciliación, reversos y reclamaciones; (9) controles AML/CFT y conocimiento del cliente; (10) ciberseguridad y continuidad; (11) reportes y auditoría; (12) activos virtuales y pagos transfronterizos; (13) pólizas contratadas por la sociedad; y (14) licencia de asegurador/intermediario cuando corresponda.

**Bloqueos:** no permitir captación de depósitos, crédito al público, billeteras, remesas, cambio, procesamiento/agregación de pagos o custodia de fondos sin análisis de licencia; no asumir que el agente de última milla opera por cuenta propia; no confundir autorización de pago transfronterizo con licencia general de activos virtuales; no extrapolar licencias concedidas a otras entidades; no ofrecer seguros ni asumir riesgos como asegurador sin comprobar habilitación.

### 22.7. Fuentes y tareas pendientes

- Decreto-Ley 100/2024, Gaceta Ordinaria No. 2: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/ordinaria/2/
- Decreto-Ley 118/2026, GOC-2026-300-O41: https://www.directoriocubano.com/servicios/gaceta-oficial/norma/goc-2026-300-o41/
- Decreto-Ley 363/2018 concordado, GOC-2026-321-ES3: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/edicion-especial/3/
- Resolución 74/2025 BCC, GOC-2026-212-EX38: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/extraordinaria/38/
- Resolución 136/2025 BCC, Reglamento de supervisión, GOC-2026-237-EX45: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/extraordinaria/45/
- Resoluciones 113 y 114/2026 BCC, Gaceta Ordinaria No. 100, 07/12/2026; PDF y anexos pendientes de incorporación/cotejo.

Prioridades: lectura integral y concordada de DL 362 y DL 100; cotejo íntegro de Resoluciones 113/114 y sus reglas transitorias; análisis de Resoluciones 100, 102, 103 y 118/2026; identificar régimen vigente de seguros y su autoridad; revisar AML/CFT, activos virtuales, protección de datos, ciberseguridad y capital mínimo. Este módulo es una clasificación de riesgo regulatorio, no una licencia ni un dictamen de admisibilidad de una actividad concreta.


## 23. Construcción, medio ambiente, recursos hídricos y residuos

**Corte:** 8 de diciembre de 2026. Este módulo separa la admisibilidad de la actividad económica bajo el Decreto 160/2026 de las autorizaciones que recaen sobre el proyecto, la obra, el emplazamiento, el recurso natural o la instalación. La existencia de una actividad constructiva o de servicios ambientales en el objeto social no sustituye licencias de construcción, permisos hidráulicos ni licencia ambiental.

### 23.1. Correspondencia con el Anexo Único del Decreto 160/2026

Los numerales con relación más directa son:

- **Numeral 4:** extracción de minerales metalíferos; su tratamiento diferenciado para TCP y empresas debe leerse con la legislación minera y las concesiones aplicables.
- **Numeral 5:** explotación de otras minas y canteras, sujeta a autorizaciones y licencias.
- **Numeral 23:** recogida y manejo de desechos peligrosos, clasificado como no autorizado a actores económicos no estatales.
- **Numeral 24:** descontaminación y otros servicios de gestión de desechos, condicionados a autorización/certificación ambiental y con excepciones que deben interpretarse literalmente.
- **Numeral 72:** gestión de reservas naturales y preservación de flora/fauna, con restricciones y excepciones expresas para actividades ambientales y turísticas.
- **Numeral 46:** actividades profesionales y técnicas reguladas, relevante para proyectos, ingeniería, arquitectura, inspección, ensayos y consultoría; requiere comprobar la habilitación profesional y los límites concretos del numeral.

El Anexo no contiene una autorización general para ejecutar cualquier obra ni para explotar recursos naturales. Tampoco debe extenderse la restricción de los numerales 23 o 24 a residuos ordinarios o materiales aprovechables sin cotejar la descripción literal y el régimen específico.

### 23.2. Régimen ambiental general: Ley 150/2022

La Ley 150/2022, «Del Sistema de los Recursos Naturales y el Medio Ambiente» (GOC-2023-771-O87, Gaceta Ordinaria No. 87, 13/09/2023), establece el marco transversal de protección y uso sostenible de los recursos naturales. Sus disposiciones alcanzan entidades y establecimientos donde se desarrollan actividades laborales, sean estatales o no estatales y cualquiera que sea su forma de gestión. Por ello, una sociedad privada no queda fuera del régimen ambiental por su naturaleza jurídica.

La ley exige integrar prevención, control, monitoreo y gestión ambiental en la actividad. Para PymeCore deben registrarse, según proceda, emisiones y vertimientos, consumo y captación de agua, residuos generados, almacenamiento de sustancias peligrosas, medidas de prevención, contingencias, monitoreo y evidencia de cumplimiento. Los artículos 87–89 regulan desechos peligrosos: la importación, exportación, tránsito y disposición requieren autorización previa del CITMA; los generadores deben crear facilidades y disponer de financiamiento para su gestión.

### 23.3. Evaluación de impacto y licencia ambiental

Los artículos 123 y 124 de la Ley 150 estructuran el proceso de Evaluación de Impacto Ambiental bajo control del CITMA. El proceso comprende solicitud de licencia ambiental, estudio de impacto cuando proceda, evaluación y decisión sobre el otorgamiento de la licencia. La obligación de someter un proyecto a evaluación antes de ejecutarlo alcanza, entre otros, presas y embalses, canales de riego, acueductos, alcantarillados, drenajes, dragados y alteraciones significativas de cursos de agua; instalaciones de manejo, transporte, almacenamiento, tratamiento y disposición final de productos químicos y desechos peligrosos; actividades mineras; centrales eléctricas y líneas de transmisión; y determinadas infraestructuras lineales y obras de gran impacto.

La lista legal y sus restantes incisos deben cotejarse en el texto íntegro antes de convertirla en reglas automáticas. No toda reparación o pequeña obra queda automáticamente sometida a un estudio de impacto ambiental; la evaluación depende del tipo de proyecto, su localización, escala y criterios de la autoridad competente. La Resolución 90/2023 del CITMA regula la Evaluación Ambiental Estratégica de políticas, planes y programas; no debe confundirse con la evaluación de impacto ambiental de un proyecto individual.

### 23.4. Aguas terrestres y obras hidráulicas

La Ley 124/2017 «De las Aguas Terrestres» y su Reglamento, Decreto 337/2017 (GOC-2017-716-EX51), constituyen el marco específico identificado para protección, seguridad y conservación de la infraestructura hidráulica y ejecución de inversiones en obras hidráulicas. Deben examinarse antes de modelar actividades que impliquen captación, aprovechamiento, conducción, almacenamiento, tratamiento, vertimiento o modificación de cauces y cuerpos de agua.

**Regla provisional de PymeCore:** no habilitar automáticamente pozos, captaciones, bombeos, acueductos, obras de drenaje, canalizaciones, represamientos, vertimientos ni explotación comercial del agua por el solo hecho de incluirlos en el objeto social. Exigir identificación del titular, fuente y volumen, destino, emplazamiento, autorización hidráulica aplicable, evaluación/licencia ambiental cuando proceda, condiciones de medición y control, y permisos de obra. La distribución de agua potable y el saneamiento deben tratarse además como servicios regulados, sin asumir que un permiso de captación habilita su prestación a terceros.

### 23.5. Construcción, inversión y licencias de obra

El Decreto 327/2014, Reglamento del Proceso Inversionista, figura como norma modificada y publicada en la Gaceta Extraordinaria No. 5/2015. La regulación contempla sujetos estatales y no estatales y fases de preparación, planificación, contratación, ejecución y control de inversiones. Su texto y modificaciones deben cotejarse antes de parametrizar procedimientos generales para empresas privadas.

La Ley 187/2026, Ley de la Vivienda, y el Decreto 176/2026, Reglamento General de la Ley de la Vivienda, contienen reglas específicas de licencias de construcción/obra para intervenciones en viviendas, edificios, locales e instalaciones productivas en el ámbito que regulan. No deben extrapolarse sus trámites particulares a toda obra industrial, comercial, vial o de infraestructura sin revisar la legislación urbanística y del proceso inversionista correspondiente.

**Controles mínimos por proyecto:** titularidad o derecho de uso del terreno; compatibilidad urbanística y territorial; proyecto ejecutivo; profesionales y proyectistas habilitados; licencia de construcción/obra o autorización que corresponda; permisos sectoriales; evaluación y licencia ambiental; autorización hidráulica cuando proceda; permisos de tecnologías/equipos/materiales si son exigibles; inspecciones; acta de aceptación; certificado de habitable/utilizable; y cierre documental. La licencia de obra no equivale a licencia ambiental, ni el certificado de habitable acredita por sí solo la habilitación de la actividad económica.

### 23.6. Residuos ordinarios, aprovechables y peligrosos

Deben mantenerse tres clases operativas separadas:

1. **Residuos propios ordinarios:** obligaciones de segregación, almacenamiento, higiene, transporte y entrega a los servicios o gestores habilitados. Su generación incidental por una empresa no la convierte en gestora de residuos.
2. **Materiales y residuos aprovechables:** clasificación, recuperación, reciclaje y comercialización requieren comprobar las reglas de gestión, comercio y autorizaciones ambientales aplicables. No presumir que todo residuo aprovechable es de libre recogida o transporte.
3. **Desechos peligrosos:** el numeral 23 del Anexo del Decreto 160 reserva la recogida y manejo a actores no estatales; la Ley 150 exige autorizaciones previas para importación, exportación, tránsito y disposición, y obligaciones específicas al generador. No ofrecer recogida, tratamiento o disposición de residuos peligrosos como servicio privado sin resolver expresamente la prohibición del Anexo y las habilitaciones legales.

La Resolución 96/2023 del CITMA regula consumo y producción sostenibles, economía circular y reducción paulatina de plásticos desechables o de un solo uso. Las Resoluciones 93/2023 y 95/2023 añaden, respectivamente, el control de emisiones y transferencias de contaminantes y el reconocimiento del manejo sostenible de tierras. Su aplicación concreta debe cotejarse con el proceso y sector de que se trate.

### 23.7. Responsabilidad, daños y controles de cumplimiento

La Resolución 91/2023 del CITMA regula la declaración y valoración del daño ambiental y el procedimiento administrativo de reclamaciones. La matriz debe contemplar inspecciones, incidentes, medidas correctivas, reclamaciones, restauración, reparación y resarcimiento de daños. La Ley 150 también impone deberes preventivos al empleador respecto de las condiciones ambientales del trabajo, el manejo de residuos y sustancias peligrosas y la capacitación del personal.

**Datos que PymeCore debe conservar:** expediente del proyecto; ubicación y coordenadas; titularidad y uso del suelo; actividad y numeral del Decreto 160; permisos y autoridad emisora; alcance, vigencia y condiciones de cada licencia; fuentes y volúmenes de agua; balances de consumo y vertimiento; inventario y clasificación de residuos; gestor receptor y comprobantes de entrega; emisiones y monitoreos; sustancias peligrosas; plan de contingencia; inspecciones; incidentes; medidas correctivas; y evidencia de cierre o restauración.

**Bloqueos recomendados:** (a) impedir inicio de obras sujetas a licencia sin el documento correspondiente; (b) impedir ejecución de proyectos sometidos a evaluación ambiental antes de completar el procedimiento; (c) bloquear captación, vertimiento u obras hidráulicas sin autorización aplicable; (d) bloquear gestión privada de desechos peligrosos por conflicto con el numeral 23; (e) no inferir que la autorización para descontaminación habilita recogida o disposición de peligrosos; (f) separar la generación propia de residuos de la prestación comercial de servicios de gestión; y (g) exigir revisión humana cuando la clasificación del residuo, impacto o alcance de una licencia sea incierto.

### 23.8. Fuentes y reservas de verificación

- Ley 150/2022, GOC-2023-771-O87, Gaceta Ordinaria No. 87, 13/09/2023: https://www.directoriocubano.com/servicios/gaceta-oficial/norma/goc-2023-771-o87/
- Gaceta Ordinaria No. 87/2023, con Ley 150 y Resoluciones CITMA 90–96/2023: https://www.directoriocubano.com/servicios/gaceta-oficial/2023/ordinaria/87/
- Ley 124/2017 y Decreto 337/2017, Reglamento de la Ley de las Aguas Terrestres, GOC-2017-716-EX51: https://faolex.fao.org/docs/pdf/cub184134.pdf
- Decreto 327/2014, Reglamento del Proceso Inversionista, Gaceta Extraordinaria No. 5/2015: https://www.directoriocubano.com/servicios/gaceta-oficial/norma/decreto-327-de-2014-de-consejo-de-ministros/
- Ley 187/2026, Ley de la Vivienda: https://www.cibercuba.com/s/gacetaoficial/ley-187-de-2026-de-asamblea-nacional-del-poder-popular
- Decreto 176/2026, Reglamento General de la Ley de la Vivienda: https://www.cibercuba.com/s/gacetaoficial/decreto-176-de-2026-de-consejo-de-ministros
- Resolución 90/2023 CITMA, Evaluación Ambiental Estratégica: https://www.cibercuba.com/s/gacetaoficial/resolucion-90-de-2023-de-ministerio-de-ciencia-tecnologia-y-medio-ambiente
- Resolución 91/2023 CITMA, daño ambiental: https://www.cibercuba.com/s/gacetaoficial/resolucion-91-de-2023-de-ministerio-de-ciencia-tecnologia-y-medio-ambiente

**Pendiente antes de cerrar el módulo:** cotejar el PDF de la Gaceta No. 87/2023 y los ejemplares de las normas de aguas y construcción con el corpus documental del proyecto; identificar modificaciones posteriores de la Ley 124/2017, Decreto 337/2017 y Decreto 327/2014; obtener el texto íntegro de las normas de desarrollo sobre residuos ordinarios y reciclaje; verificar el alcance de los numerales 24, 46 y 72 del Decreto 160 frente a cada modelo de negocio; y revisar los procedimientos territoriales vigentes de licencias de obra y compatibilidad urbanística. Este módulo no constituye autorización ambiental, hidráulica ni constructiva.


## 24. Energía, minería y recursos naturales

**Corte:** 8 de diciembre de 2026. Este módulo complementa las secciones 17 (petróleo y gas) y 23 (medio ambiente, aguas y residuos). Distingue generación para autoconsumo, entrega de excedentes al Sistema Electroenergético Nacional (SEN), prestación de servicios energéticos a terceros, explotación de recursos minerales y actividades reservadas o concesionadas.

### 24.1. Correspondencia con el Anexo Único del Decreto 160/2026

Los numerales directamente relacionados son:

- **Numeral 3:** extracción de petróleo crudo y gas natural, bajo el régimen específico de concesión/asociación/inversión descrito en el Anexo y concordante con el Decreto-Ley 135/2026 y el Decreto 184/2026, ya tratados en la sección 17.
- **Numeral 4:** extracción de minerales metalíferos; el Anexo diferencia el tratamiento del TCP, la pequeña minería en zonas controladas y los proyectos de gran minería mediante los mecanismos previstos.
- **Numeral 5:** explotación de otras minas y canteras, sujeta a autorizaciones y licencias.
- **Numeral 21:** transmisión, distribución y comercialización de energía eléctrica por la red nacional, categoría AC y sometida a los límites y habilitaciones que establece el propio numeral.
- **Numeral 22:** fabricación de gas y distribución de combustibles gaseosos por tuberías, no autorizada a actores económicos no estatales.
- **Numeral 24:** descontaminación y otros servicios de gestión de desechos, condicionados y sujetos a la delimitación literal de sus excepciones.

La generación eléctrica para autoconsumo mediante paneles solares no debe confundirse con operar la red nacional, prestar servicios de distribución o comercializar electricidad como negocio independiente. Tampoco la autorización para vender excedentes al SEN convierte al productor en operador de red ni le concede una licencia general para suministrar electricidad a terceros.

### 24.2. Fuentes renovables y eficiencia energética: Decreto-Ley 345/2017

El Decreto-Ley 345/2017, «Del desarrollo de las fuentes renovables y el uso eficiente de la energía», publicado en Gaceta Ordinaria No. 95 de 28/11/2019 (GOC-2019-1063-O95), promueve el uso de fuentes renovables, el autoabastecimiento y la venta de excedentes al SEN. Su artículo 15 reconoce la producción de energía por consumidores, incluido el sector residencial, y prevé la venta de excedentes bajo las condiciones del régimen eléctrico.

Esta habilitación de productor-consumidor debe leerse junto con las normas técnicas, los contratos con la Unión Eléctrica, la conexión a la red, los equipos de medición y protección, y las reglas de seguridad eléctrica. No constituye autorización general para construir y operar parques generadores comerciales, comercializar electricidad a terceros o gestionar redes.

### 24.3. Decreto 110/2024: control de portadores energéticos

El Decreto 110/2024, «Regulaciones para el Control y Uso Eficiente de los Portadores Energéticos y las Fuentes Renovables de Energía» (GOC-2024-648-O115, Gaceta Ordinaria No. 115, 26/11/2024), incluye expresamente en su ámbito a los actores económicos no estatales, entre ellos MIPYMES privadas, TCP y cooperativas no agropecuarias. Establece reglas de control y uso eficiente de portadores energéticos y fuentes renovables, así como medidas y autoridades de inspección y control, incluso en régimen de contingencia eléctrica.

**Consecuencia para PymeCore:** la gestión energética no es solo una cuestión de costos internos. Debe registrarse el consumo por portador, la asignación y control de combustibles, el cumplimiento de medidas de ahorro y contingencia, los responsables, las inspecciones y las medidas correctivas. La matriz debe evitar tratar las obligaciones del Decreto 110 como si fueran una licencia para prestar servicios energéticos a terceros.

### 24.4. Contratos fotovoltaicos y venta de energía al SEN

La Resolución 76/2025 del MINEM (GOC-2026-242-O30, Gaceta Ordinaria No. 30, 26/03/2026) contiene indicaciones a la Unión Eléctrica para elaborar contratos de potencia instalada en parques solares fotovoltaicos con personas naturales y jurídicas. Deroga la Resolución 242/2021. Su aplicación es contractual y no debe transformarse en una licencia universal de generación o comercialización.

La Resolución 179/2026 del MFP (GOC-2026-439-O66, Gaceta Ordinaria No. 66, 07/08/2026) modificó la tarifa aprobada por la Resolución 114/2026 y estableció 90 CUP/kWh para la electricidad producida con fuentes renovables y entregada al SEN por productores residenciales y no residenciales, en cualquier horario. La tarifa se refiere a energía efectivamente entregada al SEN; no equivale a un precio general de venta de electricidad entre particulares ni elimina los requisitos de conexión y contratación.

La Resolución 180/2026 del MFP, publicada en la misma Gaceta No. 66, se identifica como norma de incentivos fiscales para fuentes renovables. Debe revisarse su texto íntegro y su interacción con las reglas tributarias generales antes de calcular exenciones o beneficios para un proyecto concreto.

### 24.5. Minería: Ley 76/1994 y Decreto 222/1997

La Ley 76/1994, Ley de Minas, y su Reglamento, Decreto 222/1997, establecen el régimen de permisos y concesiones mineras. La Ley contempla concesiones de investigación geológica, explotación y procesamiento; los derechos concretos dependen del acto concesional, sus minerales, área, plazo, fase y condiciones. La existencia de una concesión de investigación no autoriza automáticamente explotación comercial, y una concesión de explotación no debe presumirse extensiva a minerales, áreas o procesos que no estén comprendidos expresamente.

La Ley 150/2022 añade un requisito ambiental transversal: su artículo 65 exige evaluación de impacto ambiental para investigación geológica, explotación y procesamiento minero, con independencia de la escala o forma de producción, directa o indirecta. El artículo 66 obliga a rehabilitar las áreas degradadas o aplicar las medidas de compensación dispuestas por la autoridad ambiental. Por tanto, el expediente minero debe contener tanto el título minero como la licencia ambiental y sus condiciones.

La actividad minera debe modelarse por fase: reconocimiento; investigación geológica/prospección; exploración; explotación; procesamiento/beneficio; transporte; almacenamiento; comercialización; cierre y rehabilitación. Cada fase debe asociarse a los derechos y autorizaciones que expresamente la cubren. No inferir que el contratista de un concesionario se convierte en titular de derechos mineros ni que un contrato privado sustituye el título otorgado por autoridad competente.

### 24.6. Actos mineros individualizados publicados en 2026

La revisión de las publicaciones del MINEM identifica en 2026 resoluciones y acuerdos particulares sobre otorgamiento, prórroga, ampliación y extinción de concesiones o permisos, entre ellos las Resoluciones 16, 17, 22, 24 y 25/2026 y acuerdos publicados en Gacetas Extraordinarias No. 49 y 76. Estos actos no crean una habilitación general para cualquier sociedad: documentan decisiones sobre titulares, minerales, áreas y plazos concretos.

PymeCore debe almacenar cada título como autorización individualizada con: titular legal; tipo de derecho; mineral o recurso; coordenadas y superficie; fase autorizada; vigencia y prórrogas; obligaciones de inversión e información; servidumbres; condiciones ambientales; plan de cierre; garantías; y causas de suspensión, extinción o caducidad. Antes de admitir una actividad minera se debe comprobar el acto concesional vigente y que la persona jurídica solicitante sea su titular o actúe bajo una relación jurídicamente válida que no implique transferencia informal del derecho.

### 24.7. Petróleo, gas y otros recursos energéticos

La sección 17 ya incorpora el Decreto-Ley 135/2026 y el Decreto 184/2026 para exploración, explotación, refinación, transporte, almacenamiento y comercialización de petróleo, gas y derivados. Este módulo no duplica su análisis, pero establece las conexiones necesarias:

- Numeral 3 del Anexo Decreto 160: admisibilidad del actor y mecanismo de concesión/asociación/inversión.
- Decreto-Ley 135/2026 y Decreto 184/2026: derechos y permisos sectoriales, registro y control minero-petrolero.
- Ley 150/2022: evaluación ambiental de actividades mineras, perforación, depósitos, refinerías, instalaciones de hidrocarburos y proyectos con impacto significativo.
- Decreto 110/2024: control de portadores energéticos y contingencias.
- Normas de seguridad industrial, transporte, almacenamiento, prevención de derrames, emisiones y cierre: habilitaciones adicionales según instalación y actividad.

No extender las reglas de petróleo y gas a generación renovable ni aplicar las autorizaciones de autoconsumo fotovoltaico a extracción, refinación o comercialización de combustibles.

### 24.8. Modelo de datos y bloqueos de PymeCore

Registrar por separado: (1) autoconsumo o actividad económica energética para terceros; (2) fuente primaria y tecnología; (3) potencia instalada y energía generada/entregada; (4) punto de conexión, contrato y medición con la empresa eléctrica; (5) licencia o autorización sectorial; (6) permisos de construcción y uso del suelo; (7) licencia ambiental y evaluación de impacto; (8) portadores energéticos consumidos y controles del Decreto 110; (9) título minero y fase autorizada; (10) mineral, área, coordenadas y plazo; (11) contratos con titular concesionario y alcance real del servicio; (12) seguridad industrial y planes de contingencia; (13) rehabilitación, cierre y garantías; y (14) inspecciones, incidentes, sanciones y vencimientos.

**Bloqueos:** (a) no confundir autoconsumo fotovoltaico con operación de red o comercialización eléctrica; (b) no reconocer venta de excedentes sin contrato y conexión conforme al régimen aplicable; (c) no aplicar la tarifa de 90 CUP/kWh a operaciones distintas de la energía entregada al SEN; (d) no iniciar investigación geológica, explotación o procesamiento minero sin los títulos y evaluación ambiental que correspondan; (e) no presumir que concesión de investigación permite explotación; (f) no extender una concesión a minerales, áreas, fases o sociedades no cubiertos; (g) bloquear fabricación de gas/distribución por tuberías cuando corresponda al numeral 22; (h) no aceptar contratos privados como sustitutos de concesiones; y (i) exigir revisión jurídica para servicios auxiliares prestados a concesionarios cuando puedan constituir ejercicio indirecto de actividad reservada.

### 24.9. Fuentes y reservas

- Decreto-Ley 345/2017, GOC-2019-1063-O95, y Resoluciones 123 y 124/2019 MINEM: https://www.directoriocubano.com/servicios/gaceta-oficial/2019/ordinaria/95/
- Decreto 110/2024, GOC-2024-648-O115: https://www.directoriocubano.com/servicios/gaceta-oficial/2024/ordinaria/115/
- Resolución 76/2025 MINEM, GOC-2026-242-O30: https://www.directoriocubano.com/servicios/gaceta-oficial/norma/goc-2026-242-o30/
- Resolución 179/2026 MFP, GOC-2026-439-O66: https://www.cibercuba.com/s/gacetaoficial/resolucion-179-de-2026-de-ministerio-de-finanzas-y-precios
- Resolución 180/2026 MFP, Gaceta Ordinaria No. 66/2026: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/ordinaria/66/
- Ley 76/1994, Ley de Minas, y Decreto 222/1997, Reglamento: https://faolex.fao.org/docs/pdf/cub43005.pdf
- Ley 150/2022, GOC-2023-771-O87: https://www.directoriocubano.com/servicios/gaceta-oficial/norma/goc-2023-771-o87/
- Actos particulares mineros de 2026: https://www.cibercuba.com/s/gacetaoficial/organismo/ministerio-de-energia-y-minas

**Pendiente antes de cerrar el módulo:** cotejar en PDF oficial la Ley 76 y el Decreto 222 con sus modificaciones; verificar el texto íntegro y vigencia de las Resoluciones 76/2025 y 180/2026; inventariar normas técnicas de conexión, seguridad eléctrica, generación distribuida, almacenamiento en baterías y comercialización; revisar las concesiones y actos particulares relevantes para cada proyecto; y cotejar integralmente las normas de hidrocarburos ya registradas en la sección 17. La revisión web de actos concesionales es un mapa de fuentes, no un registro exhaustivo ni una certificación de titularidad.


## 25. Industria manufacturera, química, materiales de construcción y sustancias peligrosas

**Corte:** 8 de diciembre de 2026. Este módulo conecta el Anexo Único del Decreto 160/2026 con la seguridad química, la protección ambiental, la salud pública y la seguridad industrial. La clasificación debe hacerse por producto, proceso, escala, instalación y actor económico; la denominación comercial de una fábrica no basta para determinar su admisibilidad.

### 25.1. Numerales relevantes del Decreto 160/2026

La sección C del Anexo Único incluye, entre otras, las siguientes actividades que requieren clasificación expresa:

- **Numeral 9 — fabricación de productos de la refinación del petróleo (1920):** no autorizada a actores económicos no estatales, por tratarse de instalación crítica y recurso estratégico; el Anexo contempla vías de inversión extranjera, asociación económica, servicios técnicos o financiamiento.
- **Numeral 10 — fabricación de sustancias químicas básicas (2011):** actividad autorizable o condicionada; requiere autorización y certificación de seguridad y ambiental.
- **Numeral 11 — fabricación de pólvoras, productos pirotécnicos, detonadores, fósforos y otros explosivos no autorizados (2029):** prohibición absoluta en los términos literales del numeral.
- **Numeral 12 — fabricación de productos farmacéuticos (2100):** actividad autorizable o condicionada, con permiso del MINSAP y de la autoridad reguladora; el texto contiene una excepción para elaboración de sustancias químicas medicinales y productos naturales, que no debe ampliarse por analogía.
- **Numeral 51 — seguridad y protección a sustancias peligrosas controladas:** no autorizada a actores económicos no estatales, con excepción expresa para empresas privadas y MIPYMES privadas en importación, almacenamiento, transporte, comercialización y empleo de sustancias de riesgo bajo y pequeñas cantidades, en instalaciones que requieran seguridad razonable o gestión prudente, previa autorización del órgano competente del MININT.

Los numerales deben aplicarse por su descripción literal y categoría. En particular, no se debe convertir el numeral 10 en una prohibición general de toda actividad que use químicos, ni convertir la excepción del numeral 51 en autorización para custodiar o prestar servicios de seguridad a sustancias de alto riesgo o cantidades no comprendidas.

La producción de materiales de construcción no queda automáticamente incluida en el numeral 10 por utilizar aditivos, resinas, pinturas o reactivos. Debe clasificarse el proceso manufacturero concreto, comprobar los numerales pertinentes del Anexo y verificar además permisos ambientales, industriales, sanitarios y de construcción. El código CNAE sirve como referencia, pero prevalece la descripción literal del Anexo.

### 25.2. Seguridad química: Decreto-Ley 309/2013

El Decreto-Ley 309/2013 «De la Seguridad Química», Gaceta Oficial Ordinaria No. 15 de 20/03/2013, se aplica a personas naturales y jurídicas nacionales o extranjeras que realicen o pretendan realizar actividades relacionadas con productos químicos peligrosos durante todo su ciclo de vida y con instalaciones que los manejan. Define el ciclo desde la obtención/fabricación hasta importación, exportación, transporte, almacenamiento, comercialización, uso, tratamiento y disposición final.

El sistema incluye el Registro Nacional de Productos Químicos Peligrosos, autorizaciones para las fases del ciclo de vida y las instalaciones, inspección estatal e información pública. Los operadores que manejen productos químicos peligrosos deben inscribirlos en el Registro conforme a los términos reglamentarios; el artículo 12 establece que la inscripción constituye autorización para realizar actividades relacionadas con esos productos y tiene naturaleza de licencia ambiental. Además, las autorizaciones específicas de los artículos 14–17 no eximen de proteger la salud y el ambiente ni de responsabilidad civil, penal o administrativa.

**Control de PymeCore:** clasificar cada sustancia mediante composición, concentración, número CAS cuando exista, propiedades de peligrosidad, cantidad máxima, estado físico, uso y fase del ciclo de vida. No inferir que un producto está exento porque se comercialice como materia prima, aditivo o producto terminado.

### 25.3. Reglamento de seguridad química y licencia ambiental

No debe parametrizarse una licencia por umbral sin verificar el texto reglamentario vigente y sus anexos. La Gaceta No. 87/2023 contiene reglas ambientales sobre productos químicos peligrosos y licencia ambiental: la documentación localizada establece, entre otros supuestos, la solicitud de licencia para el manejo de más de 30 toneladas anuales de productos químicos peligrosos, para cualquier cantidad de productos sometidos a régimen diferenciado y para determinados productos PSF sujetos a la Convención sobre Armas Químicas, con umbrales específicos de producción.

Estos umbrales son supuestos de aplicación de licencia ambiental; no son límites generales de almacenamiento seguro, no sustituyen la inscripción en el Registro Nacional ni dispensan de autorizaciones del MININT u otras autoridades. Antes de automatizar el umbral de 30 toneladas, el equipo jurídico debe confirmar en el PDF íntegro la resolución reglamentaria, sus anexos y el cronograma de aplicación vigente. La clasificación de productos bajo régimen diferenciado prevalece sobre cualquier regla basada solo en volumen.

### 25.4. Sustancias peligrosas controladas: excepción estrecha del numeral 51

El numeral 51 del Decreto 160 regula la actividad de seguridad y protección de sustancias peligrosas controladas asociadas a fabricación, importación, exportación, almacenamiento, empleo, transporte, comercio y venta pública. La actividad se declara no autorizada a actores no estatales, pero establece una excepción expresa para empresas privadas y MIPYMES privadas en ciertas operaciones sobre sustancias de riesgo bajo y pequeñas cantidades, en instalaciones que requieren nivel razonable de seguridad o gestión prudente, previa autorización del órgano competente del MININT.

Esta excepción debe modelarse con todos sus elementos acumulativos: tipo de actor permitido; operación concreta; sustancia incluida; nivel de riesgo bajo; pequeña cantidad; tipo de instalación; y autorización previa del MININT. No se extiende a cooperativas no agropecuarias ni TCP si el texto no los incluye en la excepción; tampoco habilita servicios de guardia, custodia o seguridad privada para terceros. La lista de sustancias controladas y el criterio de cantidad deben obtenerse de la autoridad competente y no deducirse por PymeCore.

### 25.5. Obligaciones ambientales y de seguridad laboral

La Ley 150/2022 se aplica a personas naturales y jurídicas en el territorio nacional y a establecimientos donde se desarrollan actividades laborales, cualquiera que sea su forma de gestión económica. Sus artículos 97–99 obligan al empleador a prevenir riesgos ambientales para trabajadores y población circundante, asegurar medios de protección, capacitación, almacenamiento y manipulación adecuados de productos peligrosos, así como control de residuos y condiciones de las instalaciones.

Los artículos 87–89 regulan los desechos peligrosos. La importación, exportación, tránsito y disposición requieren autorización previa del CITMA; los generadores deben disponer de facilidades y financiamiento para su gestión. Por tanto, una planta que genere residuos químicos peligrosos debe contar con inventario, segregación, almacenamiento seguro, trazabilidad, gestor o destino autorizado y registros de entrega; no puede asumir que el permiso para fabricar el producto incluye permiso para transportar o disponer sus residuos.

### 25.6. Materiales de construcción: clasificación por proceso y producto

Para cemento, cal, yeso, hormigón, morteros, áridos, cerámica, ladrillos, vidrio, prefabricados, pinturas, adhesivos, impermeabilizantes, aislantes y productos bituminosos, la matriz debe evaluar separadamente:

1. Extracción y suministro de materias primas minerales, que puede activar los numerales 4 o 5 del Anexo y el régimen concesional minero.
2. Molienda, trituración, clasificación, mezclado, cocción, fundición, polimerización o reacción química, que determina si existe fabricación de sustancias químicas básicas u otra actividad manufacturera.
3. Combustibles, calderas, hornos, emisiones atmosféricas, polvo, ruido, aguas residuales y residuos industriales, que activan obligaciones ambientales y de seguridad industrial.
4. Uso y almacenamiento de aditivos, solventes, catalizadores, resinas, pinturas y otros productos químicos peligrosos, sujetos al Decreto-Ley 309 y su reglamentación.
5. Ensayos, certificación de calidad, normalización y control de producto, que pueden requerir laboratorios, personal competente y acreditaciones específicas.
6. Instalación en obra y comercialización, que son actividades distintas de la fabricación y deben cruzarse con los permisos de construcción, comercio y transporte.

No se ha identificado en esta revisión una prohibición general de fabricación privada de todos los materiales de construcción. Tampoco debe interpretarse esa ausencia como exención de licencias ambientales, concesiones para materias primas, normas técnicas, requisitos de calidad o autorizaciones industriales. Cada línea de producto necesita un expediente regulatorio propio.

### 25.7. Medicamentos, explosivos y productos con régimen especial

La fabricación farmacéutica debe bloquearse hasta comprobar autorización del MINSAP y de la autoridad reguladora, además de los requisitos de buenas prácticas, registro sanitario, calidad, farmacovigilancia y control de sustancias. La excepción textual del numeral 12 debe analizarse de manera estricta y no convierte en libre la fabricación de medicamentos terminados.

El numeral 11 establece prohibición absoluta para la fabricación de los explosivos y productos allí descritos. No se deben crear reglas de admisibilidad para fabricación privada de pólvoras, detonadores, pirotecnia o explosivos por la vía de una licencia ambiental o industrial: una autorización sectorial no desplaza la prohibición del Anexo.

La fabricación de productos derivados del petróleo queda sujeta al numeral 9 y a la legislación estratégica de hidrocarburos. No se debe confundir fabricación de productos químicos básicos, fabricación farmacéutica y refinación de petróleo: cada actividad tiene una clasificación propia.

### 25.8. Datos y bloqueos del sistema

Registrar por planta y línea de producción: (1) actor y forma jurídica; (2) actividad principal y secundaria; (3) producto y composición; (4) proceso productivo y capacidad instalada; (5) sustancias peligrosas, CAS, concentración, riesgo y cantidad; (6) inscripción en Registro Nacional de Productos Químicos Peligrosos; (7) autorizaciones de ciclo de vida e instalación; (8) licencias ambientales y evaluación de impacto; (9) permisos MININT del numeral 51 cuando proceda; (10) seguridad industrial, prevención de accidentes mayores y planes de emergencia; (11) emisiones, vertimientos y residuos; (12) almacenamiento, transporte y trazabilidad; (13) certificaciones de calidad y requisitos sanitarios; (14) concesiones de materias primas; y (15) inspecciones, incidentes, medidas correctivas y vencimientos.

**Bloqueos:** (a) impedir fabricación de los productos del numeral 11; (b) bloquear fabricación de refinados de petróleo por actores no estatales conforme al numeral 9; (c) exigir autorización y certificación ambiental/seguridad para numeral 10; (d) exigir permisos MINSAP y autoridad reguladora para numeral 12; (e) aplicar la excepción del numeral 51 solo si se cumplen todos sus requisitos acumulativos y existe autorización MININT; (f) impedir manejo de químicos peligrosos sin inscripción/autorización aplicable; (g) no tratar el umbral de 30 toneladas como exención general; (h) exigir trazabilidad de residuos peligrosos y autorización de disposición; e (i) no inferir que fabricación de materiales de construcción está prohibida o permitida sin clasificar el proceso y revisar permisos.

### 25.9. Fuentes y reservas

- Decreto 160/2026, GOC-2026-412-O62, especialmente numerales 9–12 y 51 del Anexo Único: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/ordinaria/62/
- Decreto-Ley 309/2013, «De la Seguridad Química», Gaceta Ordinaria No. 15, 20/03/2013: https://faolex.fao.org/docs/pdf/cub125866.pdf
- Gaceta Ordinaria No. 15/2013, texto de DL 309: https://www.directoriocubano.com/servicios/gaceta-oficial/2013/ordinaria/15/
- Ley 150/2022, GOC-2023-771-O87, y Resoluciones CITMA 90–96/2023: https://www.directoriocubano.com/servicios/gaceta-oficial/2023/ordinaria/87/
- Gaceta No. 87/2023, PDF con Reglamento de licencia ambiental para manejo de productos químicos peligrosos: https://www.cibercuba.com/s/gacetaoficial/pdf/goc-2023-o87.pdf

**Pendiente antes de cerrar el módulo:** identificar por número, fecha y órgano emisor la resolución reglamentaria sobre licencia ambiental para productos químicos peligrosos localizada en Gaceta No. 87/2023; extraer íntegramente sus anexos, sustancias de régimen diferenciado y cronograma; verificar el Reglamento del Registro Nacional de Productos Químicos Peligrosos y sus modificaciones; cotejar las normas de seguridad industrial, almacenamiento, transporte, accidentes mayores, etiquetado y fichas de datos de seguridad; inventariar normas de calidad y certificación para materiales de construcción; y validar los numerales manufactureros restantes del Anexo contra el PDF de Gaceta No. 62. Este módulo no equivale a una licencia industrial, química, sanitaria ni ambiental.


## 26. Telecomunicaciones, software, servicios informáticos, ciberseguridad y datos

**Corte:** 8 de diciembre de 2026. Este módulo separa la prestación de servicios públicos de telecomunicaciones y la operación de infraestructura, del desarrollo de software, la programación, la integración de sistemas y otros servicios informáticos. La palabra «tecnología» o el código CNAE por sí solos no determinan la categoría jurídica: se debe identificar el servicio realmente ofrecido, la red utilizada, el cliente, el tipo de dato tratado y si se accede a sistemas o infraestructuras críticas.

### 26.1. Decreto 160/2026: numerales 37–42 y 46

- **Numeral 37 — transmisiones de radio (6010):** actividad no autorizada a actores económicos no estatales. Los servicios técnicos y de producción pueden ser habilitables cuando se autoricen.
- **Numeral 38 — programación y transmisiones de televisión (6020):** actividad no autorizada a actores económicos no estatales; los servicios técnicos y de producción pueden habilitarse cuando se autoricen.
- **Numeral 39 — servicios de telecomunicaciones e infraestructura (6110, 6120, 6130):** actividad no autorizada a actores no estatales. Incluye expresamente acceso público a Internet, conducción de señales, centros de datos que alojen plataformas de infraestructuras críticas, radiocomunicación móvil troncalizada, explotación/mantenimiento/facilitación de servicios de voz, datos, texto, sonido y video sobre infraestructura de telecomunicaciones, provisión de infraestructura, televisión por suscripción y soporte a transmisión de radiodifusión.
- **Numeral 40 — estaciones terminales satelitales, reventa y aplicaciones especializadas (6190):** actividad no autorizada a actores no estatales. Comprende explotación de estaciones terminales satelitales e instalaciones conexas, suministro o reventa de telecomunicaciones sin acuerdo previo con el operador, y aplicaciones especializadas como detección satelital, telemetría de comunicaciones y uso de estaciones de radar.
- **Numeral 41 — ciberseguridad en ámbitos expresamente enumerados (6203):** actividad no autorizada a actores no estatales cuando se trate de servicios de ciberseguridad, investigación de incidentes y análisis de redes en la red pública de telecomunicaciones o en redes privadas de los órganos y entidades públicas enumerados, el Banco Central, órganos locales del Poder Popular e infraestructuras críticas TIC; también incluye pruebas simuladas de ciberataques y técnicas de detección de vulnerabilidades («hacking ético») sobre sistemas soportados en redes públicas de telecomunicaciones.
- **Numeral 42 — agencias y servicios de información noticiosa (6391, 6399):** actividad no autorizada a actores no estatales; la prensa especializada y contenidos no noticiosos pueden ser habilitables cuando se autoricen.
- **Numeral 46 — actividades profesionales y técnicas reguladas:** actividad autorizable o condicionada a la habilitación profesional correspondiente. El texto incluye expresamente la programación entre las actividades que pueden ejercer actores económicos no estatales.

**Lectura esencial:** el numeral 46 reconoce expresamente la programación como actividad ejercible por actores no estatales, mientras que los numerales 39–41 reservan servicios específicos de telecomunicaciones, infraestructura crítica y ciberseguridad en determinados entornos. No debe ampliarse la prohibición del numeral 41 a todo desarrollo de software, mantenimiento ordinario, soporte informático, auditoría privada o capacitación, sin comprobar si el servicio concreto cae en su descripción literal. A la inversa, denominar «consultoría informática» a la operación de una red pública, reventa de conectividad o intervención en infraestructura crítica no evita el numeral 39 o 40.

### 26.2. Marco general de telecomunicaciones: Decreto-Ley 35/2021 y reglamentos

El Decreto-Ley 35/2021 «De las Telecomunicaciones, las Tecnologías de la Información y la Comunicación y el Uso del Espectro Radioeléctrico» establece el marco de planificación, instalación, operación, explotación, mantenimiento y comercialización de redes y prestación de servicios, incluida su seguridad. El Decreto 42/2021 contiene el Reglamento General de Telecomunicaciones y TIC; el Decreto 43/2021 regula el uso del espectro radioeléctrico.

Para PymeCore, separar como actividades y expedientes diferentes: (a) desarrollo de software o aplicaciones; (b) integración de software con redes o plataformas; (c) acceso a Internet como servicio público; (d) transporte/conducción de señales; (e) operación o provisión de infraestructura; (f) instalación y operación de estaciones radioeléctricas; (g) servicios satelitales; (h) reventa o comercialización de conectividad; e (i) servicios técnicos contratados por un operador habilitado.

No se debe asumir que una licencia comercial o un objeto social de informática habilita a instalar estaciones, usar frecuencias, explotar infraestructura, prestar acceso público a Internet o revender servicios. Cuando una solución se despliega sobre infraestructura de un operador, registrar el contrato, el rol de cada parte, la titularidad de equipos y red, y la autorización sectorial que cubre el servicio.

### 26.3. Software e industria cubana de programas y aplicaciones

El Decreto 359/2019 «Sobre el Desarrollo de la industria cubana de programas y aplicaciones informáticas» integra el marco de desarrollo de la industria de software. El Decreto-Ley 370/2018 «Sobre la Informatización de la Sociedad en Cuba» establece principios y obligaciones generales para el desarrollo y utilización de las TIC. Ambos deben leerse junto al Decreto 160/2026: la regulación sectorial de software no desplaza las prohibiciones expresas de telecomunicaciones, radiodifusión, noticias o ciberseguridad.

El numeral 46 del Decreto 160 incluye expresamente la programación como actividad que pueden ejercer actores no estatales, dentro del marco de habilitación profesional que resulte aplicable. En consecuencia, desarrollo a medida, programación, mantenimiento evolutivo de aplicaciones, pruebas funcionales, diseño de sistemas y consultoría de software no deben marcarse como prohibidos en bloque. Sin embargo, cada proyecto debe revisar si incorpora servicios reservados, datos personales, información oficial, infraestructura crítica, pagos, salud u otro sector regulado.

**Clasificación funcional recomendada:** desarrollo/venta de licencias; SaaS y alojamiento; hosting/centro de datos; integración; soporte y mantenimiento; administración de redes; ciberseguridad; pruebas de penetración; respuesta a incidentes; analítica; publicidad/medios; agencia noticiosa; y procesamiento de datos personales. Cada función debe registrarse por separado, incluso si se comercializa en un único paquete.

### 26.4. Ciberseguridad y seguridad de las TIC

El Decreto 360/2019 «Sobre la Seguridad de las Tecnologías de la Información y la Comunicación y la Defensa del Ciberespacio Nacional» establece el marco de seguridad de las TIC. La Resolución 105/2021 MINCOM aprueba el Modelo de Actuación Nacional para la respuesta a incidentes de ciberseguridad. El Decreto-Ley 35/2021 incorpora la seguridad de redes y servicios al marco de telecomunicaciones.

El numeral 41 del Decreto 160 es específico por el tipo de cliente/entorno y por el servicio. Antes de ofrecer monitoreo SOC, respuesta a incidentes, análisis de tráfico, auditoría de redes, pruebas de penetración, hacking ético, escaneo de vulnerabilidades o investigación forense, el sistema debe preguntar: ¿se usa red pública de telecomunicaciones? ¿el cliente es uno de los órganos/entidades expresamente enumerados? ¿se trata de infraestructura crítica TIC? ¿el trabajo incluye ataques simulados o técnicas de detección de vulnerabilidades en sistemas soportados sobre redes públicas? Si la respuesta sitúa el servicio dentro del numeral 41, bloquear la prestación por actor no estatal.

No extrapolar el numeral 41 a tareas distintas que no están descritas, como programación segura, corrección de errores, capacitación general o mantenimiento de aplicaciones empresariales privadas desconectadas de esos entornos; tampoco declarar estas tareas automáticamente exentas de cualquier otra regulación. Requieren clasificación y contrato que delimite alcance, sistemas, permisos, datos y responsabilidades.

### 26.5. Protección de datos personales: Ley 149/2022

La Ley 149/2022 «De Protección de Datos Personales» regula el tratamiento de datos personales por personas y entidades públicas y privadas, incluidos los datos contenidos en registros, ficheros, archivos y bases de datos físicos o digitales. El hecho de que un proveedor de software sea una MIPYME, TCP o cooperativa no elimina las obligaciones de protección de datos.

En cada servicio que trate datos personales, identificar quién decide los fines y medios del tratamiento y quién lo ejecuta por cuenta de otro; documentar finalidad, categorías de datos, personas afectadas, origen, destinatarios, acceso, conservación, medidas de seguridad, incidentes y ejercicio de derechos. El contrato tecnológico debe especificar instrucciones del cliente, confidencialidad, controles de acceso, subcontratación, devolución o eliminación de datos, gestión de incidentes y cooperación con el responsable.

No se debe importar automáticamente terminología, bases jurídicas, plazos o mecanismos del RGPD europeo como si fueran texto cubano. La matriz debe reflejar la Ley 149 y sus normas complementarias vigentes, cuyo inventario y cotejo integral queda pendiente. Evitar declarar que una base de datos o un servicio cloud es lícito solo porque el usuario aceptó términos contractuales.

### 26.6. Alojamiento, centros de datos y nube

El numeral 39 incluye de manera expresa la operación de centros de datos que alojen plataformas de infraestructuras críticas. No se debe extender automáticamente esa prohibición a cualquier servidor, hosting de páginas comerciales, almacenamiento de archivos o alojamiento de aplicaciones de clientes privados; pero tampoco debe inferirse que todo centro de datos es libre.

Clasificar cada instalación por: operador; ubicación física; titularidad y control de infraestructura; conectividad; clientes y sectores atendidos; criticidad de las plataformas alojadas; funciones de operación/mantenimiento; prestación de acceso o transporte de señales; y posible tratamiento de datos personales. Un proveedor de software que alquila capacidad a un tercero no necesariamente opera el centro de datos; la sustancia contractual y operativa determina la función real.

Si se aloja infraestructura crítica, presta conectividad pública, conduce señales o explota infraestructura de telecomunicaciones, activar revisión sectorial de los numerales 39 y 40 y del Decreto-Ley 35/2021. Para centros de datos generales y servicios cloud no críticos, mantener estado «pendiente de dictamen» hasta cotejar la normativa específica de licenciamiento, alojamiento y seguridad aplicable al tipo de instalación.

### 26.7. Comercio electrónico y servicios digitales

La venta por Internet de software, licencias, soporte, cursos o productos no equivale por sí sola a prestar telecomunicaciones. El Decreto-Ley 370 contiene disposiciones sobre comercio electrónico; el marco de pagos y divisas se analiza separadamente en la sección 22. Para cada plataforma, separar: titular de la tienda; proveedor del software; proveedor de hosting; operador de pagos; vendedor contractual; custodio de datos; y prestador de conectividad.

El Acuerdo 10216/2025, publicado en Gaceta Extraordinaria No. 32 de 25/02/2026, se relaciona con el comercio electrónico y el artículo 38 del Decreto-Ley 370; su texto debe cotejarse íntegramente antes de convertirlo en reglas de alta, cobro, facturación o registro. No parametrizar sus condiciones a partir de resúmenes secundarios.

### 26.8. Datos que debe capturar PymeCore y reglas de bloqueo

Por cada servicio o producto digital, registrar: (1) actor y forma jurídica; (2) actividad y CNAE; (3) descripción funcional del servicio; (4) si programa, integra, aloja, opera red o presta conectividad; (5) red pública/privada y titular del operador; (6) uso de frecuencias o terminales satelitales; (7) tipo de cliente y sector; (8) condición de infraestructura crítica; (9) si ejecuta pruebas de intrusión o investigación de incidentes; (10) datos personales tratados, rol contractual y subencargados; (11) ubicación de servidores y flujos de acceso; (12) licencias/contratos sectoriales; (13) medidas de seguridad y respuesta a incidentes; (14) propiedad intelectual y licencias de terceros; y (15) pagos, comercio electrónico y tratamiento de datos de transacción.

**Bloqueos:** (a) no autorizar a actores no estatales las actividades de los numerales 37–42 cuando su descripción se cumpla; (b) distinguir programación permitida conforme al numeral 46 de telecomunicaciones reservadas; (c) bloquear reventa de conectividad sin acuerdo previo con el operador; (d) bloquear prestación de servicios comprendidos en el numeral 41 en los entornos allí enumerados; (e) exigir revisión de espectro, estación satelital y autorizaciones de red cuando proceda; (f) no clasificar todo hosting como centro de datos de infraestructura crítica, ni todo centro de datos como libre; (g) exigir expediente de protección de datos cuando haya tratamiento de datos personales; y (h) no usar el RGPD como sustituto del derecho cubano.

### 26.9. Fuentes y reservas

- Decreto 160/2026, GOC-2026-412-O62, numerales 37–42 y 46 del Anexo Único: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/ordinaria/62/
- Decreto-Ley 35/2021, Decreto 42/2021, Decreto 43/2021 y Resoluciones MINCOM 105, 107 y 108/2021, GOC-2021-759-O92 a GOC-2021-764-O92: https://www.directoriocubano.com/servicios/gaceta-oficial/2021/ordinaria/92/
- Decreto-Ley 370/2018 y Decreto 360/2019, Gaceta Ordinaria No. 45/2019: https://www.directoriocubano.com/servicios/gaceta-oficial/2019/ordinaria/45/
- Decreto 359/2019, «Sobre el Desarrollo de la industria cubana de programas y aplicaciones informáticas»: identificado en el prontuario jurídico de la guía de digitalización del PNUD; se requiere cotejo de su Gaceta de publicación y texto íntegro antes de usarlo para reglas operativas: https://www.undp.org/sites/g/files/zskgke326/files/2024-12/pnud-cuba-guia-digitalizacion-gobierno.pdf
- Ley 149/2022, GOC-2022-832-O90: https://www.directoriocubano.com/servicios/gaceta-oficial/norma/goc-2022-832-o90/
- Acuerdo 10216/2025, GOC-2026-183-EX32: https://cuba.vlex.com/vid/diario-oficial-republica-cuba-1112550866

**Pendiente antes de cerrar el módulo:** cotejar el texto íntegro y anexos del Decreto 359/2019 y su vigencia; revisar modificaciones del DL 370, Decreto 360 y reglamentos de telecomunicaciones posteriores a 2021; verificar los procedimientos de autorización de redes, estaciones, frecuencias, terminales satelitales y proveedores; identificar la regulación específica vigente de centros de datos y servicios cloud; cotejar el Acuerdo 10216/2025 y sus normas complementarias; e inventariar normas de protección de datos, transferencias, incidentes y conservación de información. Este módulo no constituye autorización de telecomunicaciones, licencia de ciberseguridad ni dictamen de cumplimiento de datos personales.


## 27. Educación, capacitación, formación profesional, investigación y servicios científicos

**Corte:** 8 de diciembre de 2026. Este módulo distingue la enseñanza formal conducente a títulos o certificaciones reconocidas, la educación no formal, tutorías y capacitación empresarial, de la investigación científica, los ensayos, laboratorios y servicios técnicos. No debe confundirse impartir cursos o vender contenidos didácticos con operar una institución educativa reconocida por el Estado.

### 27.1. Decreto 160/2026: clasificación del Anexo Único

Los numerales del Anexo relacionados con educación, investigación y servicios profesionales deben leerse por actividad efectiva y alcance institucional. La matriz debe prestar especial atención a las descripciones relativas a:

- enseñanza y actividades de educación formal, incluidas las que requieren reconocimiento, autorización o control del MINED o del MES;
- servicios de capacitación, adiestramiento, tutorías, preparación para exámenes y enseñanza de idiomas;
- investigación y desarrollo experimental en ciencias naturales, ingeniería, ciencias sociales y humanidades;
- ensayos, análisis técnicos, certificación, laboratorios y actividades de inspección;
- servicios profesionales que exigen título, habilitación, inscripción o autorización sectorial.

No se debe atribuir a un numeral una prohibición que no aparezca literalmente en el Anexo. Antes de declarar libre una actividad educativa o científica, verificar el texto y el código CNAE exactos, así como las condiciones de habilitación que el propio numeral establezca. En particular, la prestación privada de capacitación no equivale por sí sola a emitir títulos oficiales ni a crear un centro autorizado para impartir enseñanza formal.

### 27.2. Enseñanza formal y reconocimiento oficial

La Constitución y la legislación educacional reservan al Estado la dirección y control del sistema nacional de educación. La Ley 1306/1976 de Organización del Sistema Nacional de Educación y la legislación posterior del MINED/MES regulan instituciones, niveles, planes de estudio, docentes, evaluación y títulos. La Ley 129/2019 «De Educación» constituye una referencia esencial del régimen general de educación; la Ley 1307/1976 organiza la educación superior, junto con las disposiciones posteriores que regulan el MES.

**Regla de clasificación:** separar (a) impartir educación formal dentro del sistema nacional; (b) crear o gestionar centros escolares o instituciones de educación superior; (c) impartir cursos privados no conducentes a títulos oficiales; y (d) prestar apoyo académico complementario. La autorización para una actividad de capacitación o tutoría no concede reconocimiento estatal a los estudios ni facultad para expedir títulos, grados, certificados oficiales o equivalencias.

La publicidad debe describir fielmente la naturaleza del curso y la entidad que emite cualquier certificado. Bloquear expresiones como «título oficial», «carrera reconocida», «licenciatura», «diploma estatal» o equivalentes cuando no exista autorización y reconocimiento documentalmente acreditados.

### 27.3. Capacitación empresarial, tutorías e idiomas

Los servicios de formación para empresas, capacitación en software, idiomas, habilidades laborales, preparación para pruebas, tutorías y cursos de actualización deben clasificarse según su contenido y resultado anunciado. No se debe asumir que todo curso requiere autorización del MINED o MES; tampoco que el carácter no formal exime de obligaciones generales, fiscales, laborales, de protección al consumidor, publicidad y seguridad del local.

Registrar para cada curso: entidad que lo imparte; público objetivo; programa; duración; modalidad; lugar; docente y cualificación; evaluación; certificado ofrecido; relación con profesiones reguladas; y afirmaciones comerciales. Si el curso habilita para ejercer una profesión regulada o sustituye una acreditación legal, exigir prueba de reconocimiento por la autoridad competente. Si solo acredita asistencia o aprovechamiento privado, debe identificarse como tal y no presentarse como título oficial.

### 27.4. Educación superior, posgrado e investigación universitaria

La formación de pregrado, posgrado, especialidades, maestrías y doctorados forma parte del régimen del MES y de sus instituciones autorizadas. Las instituciones extranjeras o privadas no pueden presumir reconocimiento automático de programas, títulos o créditos en Cuba. La homologación, convalidación y reconocimiento de estudios y títulos debe tramitarse ante la autoridad competente conforme al procedimiento vigente.

Las empresas pueden contratar investigación, desarrollo de software, análisis, consultoría técnica y capacitación especializada, siempre que el objeto real no sea impartir programas oficiales sin autorización ni ejecutar actos profesionales reservados. Los convenios con universidades o centros públicos deben delimitar propiedad intelectual, acceso a instalaciones, uso de datos, publicaciones, confidencialidad, financiación y responsabilidad por resultados.

### 27.5. Investigación y desarrollo (I+D)

La investigación científica no es una categoría uniforme. Diferenciar investigación básica, investigación aplicada, desarrollo experimental, consultoría, pruebas de concepto, servicios de laboratorio y actividades que utilizan recursos genéticos, biodiversidad, muestras humanas, animales, radiaciones, sustancias controladas o instalaciones especiales.

La Ley 38/1982 de Innovaciones y Racionalizaciones, el Decreto-Ley 323/2014 de las entidades de ciencia, tecnología e innovación y sus disposiciones complementarias constituyen antecedentes del sistema nacional de ciencia, tecnología e innovación. La Ley 150/2022 de Recursos Naturales y del Medio Ambiente y la normativa sanitaria, bioética, veterinaria, de bioseguridad y de protección de datos pueden imponer autorizaciones adicionales dependiendo del objeto de estudio.

No inferir que toda investigación requiere crear una entidad de ciencia y tecnología reconocida; tampoco que una empresa de software puede realizar sin permisos ensayos clínicos, investigación con seres humanos, manipulación de agentes biológicos, experimentación animal, toma de muestras clínicas o actividades en áreas protegidas.

### 27.6. Laboratorios, ensayos y certificación

Los laboratorios de ensayo, calibración, análisis clínico, inspección y certificación deben separarse de la consultoría y de la investigación. Identificar si el resultado se utiliza para emitir certificados obligatorios, dictámenes oficiales, resultados clínicos, certificaciones de producto o documentos con efectos regulatorios. La acreditación de competencia técnica bajo normas cubanas o internacionales no sustituye una licencia sectorial que sea obligatoria; a su vez, una licencia de actividad no prueba por sí sola la competencia técnica del laboratorio.

Para laboratorios clínicos y pruebas de diagnóstico, aplicar el régimen sanitario y de autorización del MINSAP. Para laboratorios ambientales, químicos, veterinarios, metrológicos o de materiales, identificar autoridad técnica, alcance acreditado, métodos, trazabilidad metrológica y requisitos de muestreo. No ofrecer «certificación oficial» si la entidad no está habilitada para emitirla.

### 27.7. Profesiones reguladas y docentes

La prestación de servicios profesionales requiere comprobar si la actividad exige título, inscripción, licencia o autorización individual. La contratación de un docente o consultor con título universitario no convierte automáticamente al proveedor en institución educativa reconocida. De igual forma, una persona con formación técnica no queda habilitada para realizar actos reservados a profesiones reguladas en salud, ingeniería, arquitectura, derecho u otras áreas.

Registrar: título y entidad expedidora; reconocimiento u homologación cuando corresponda; inscripción profesional; licencia individual; alcance permitido; vigencia; y vínculo contractual. El sistema debe separar la habilitación del individuo de la autorización del establecimiento o entidad que comercializa el servicio.

### 27.8. Datos, menores y educación digital

Las plataformas de enseñanza y tutoría que recojan nombres, imágenes, voz, calificaciones, datos de contacto, datos familiares o información de menores deben incorporar controles de protección de datos conforme a la Ley 149/2022. Identificar responsable y encargado del tratamiento, finalidad, base y alcance de la recogida, destinatarios, conservación, acceso, seguridad, publicación de imágenes y mecanismos de atención de derechos.

Para educación en línea, distinguir proveedor de contenidos, tutor, plataforma, hosting, procesador de pagos y operador de telecomunicaciones. La prestación de cursos por Internet no habilita a prestar conectividad pública, revender acceso o explotar infraestructura de telecomunicaciones reservada. Si la plataforma aloja datos de instituciones públicas o infraestructura crítica, revisar los numerales 39 y 41 del Decreto 160 y la regulación de seguridad TIC de la sección 26.

### 27.9. Datos que debe capturar PymeCore y bloqueos

Por servicio educativo/científico, registrar: (1) actor y forma jurídica; (2) actividad y CNAE; (3) enseñanza formal/no formal; (4) nivel educativo; (5) reconocimiento oficial pretendido; (6) entidad emisora del certificado; (7) plan y programa; (8) docentes y títulos; (9) profesión regulada relacionada; (10) investigación o ensayo ejecutado; (11) participantes, muestras y datos; (12) menores y datos personales; (13) laboratorio, métodos y acreditaciones; (14) uso de animales, muestras humanas, agentes biológicos, radiaciones o sustancias controladas; (15) permisos MINSAP/MINED/MES/CITMA u otra autoridad; y (16) modalidad presencial/remota y plataforma tecnológica.

**Bloqueos:** (a) no anunciar ni emitir títulos oficiales sin reconocimiento; (b) no presentar certificados privados de asistencia como títulos estatales; (c) exigir autorización sectorial cuando se imparta enseñanza formal o programa oficial; (d) bloquear actos de profesiones reguladas sin habilitación individual; (e) exigir autorización sanitaria, bioética, ambiental o de bioseguridad para investigaciones que la requieran; (f) no tratar acreditación de laboratorio como sustituto de licencia sectorial; (g) aplicar la Ley 149/2022 cuando se traten datos personales, especialmente de menores; y (h) mantener separadas enseñanza digital, hosting y servicios de telecomunicaciones.

### 27.10. Fuentes y reservas

- Decreto 160/2026, GOC-2026-412-O62, Anexo Único: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/ordinaria/62/
- Ley 129/2019 «De Educación» y disposiciones complementarias: pendiente de cotejo de publicación oficial y texto consolidado.
- Ley 1307/1976 de la Educación Superior y normas posteriores del MES: pendiente de inventario y cotejo de vigencia.
- Decreto-Ley 323/2014, de las entidades de ciencia, tecnología e innovación: pendiente de cotejo de publicación, modificaciones y régimen de autorización.
- Ley 150/2022, GOC-2023-771-O87: https://www.directoriocubano.com/servicios/gaceta-oficial/2023/ordinaria/87/
- Ley 149/2022, GOC-2022-832-O90: https://www.directoriocubano.com/servicios/gaceta-oficial/norma/goc-2022-832-o90/
- Ley 38/1982 de Innovaciones y Racionalizaciones: antecedente normativo; no usar como única base del régimen actual de I+D.

**Pendiente antes de cerrar el módulo:** cotejar el texto literal de los numerales educativos y científicos del Anexo del Decreto 160/2026 y sus códigos CNAE; verificar la vigencia, modificaciones y normas complementarias de las leyes educacionales, especialmente la Ley 129/2019; identificar el procedimiento actual de autorización y reconocimiento de instituciones, programas, títulos y certificados; completar el inventario del régimen de entidades de ciencia, tecnología e innovación; y revisar requisitos sectoriales de investigación con seres humanos, muestras, animales, agentes biológicos, radiaciones y laboratorios. Esta sección es una matriz de clasificación preliminar, no una autorización para impartir enseñanza oficial ni para realizar investigación regulada.


## 28. Turismo, alojamiento, gastronomía, recreación, cultura y actividades artísticas

**Corte:** 8 de diciembre de 2026. Este módulo distingue servicios turísticos sujetos a habilitación y registro, alojamiento, restauración y transporte turístico, de actividades culturales, artísticas y recreativas que pueden tener regímenes distintos. El nombre comercial del negocio no determina por sí solo la actividad jurídica: clasificar cada servicio, instalación, canal de venta y público atendido.

### 28.1. Decreto 160/2026: regla de lectura del Anexo

El Anexo Único del Decreto 160/2026 contiene actividades con restricciones y condiciones sectoriales. Para turismo, gastronomía, alojamiento, cultura y recreación, no se debe presumir que toda actividad de ocio está prohibida ni que toda actividad que atienda turistas queda automáticamente habilitada como servicio turístico. Deben cotejarse el numeral literal, código CNAE y categoría aplicable para cada línea.

Separar como mínimo: (a) alojamiento turístico; (b) alquiler de habitaciones o viviendas; (c) restauración y cafetería; (d) servicios de guía y excursiones; (e) agencias de viajes y operadores; (f) transporte turístico; (g) alquiler de vehículos; (h) recreación, parques y actividades deportivas; (i) espectáculos y producción artística; (j) enseñanza artística; (k) gestión de patrimonio cultural; y (l) venta de artesanía, publicaciones y productos culturales.

La autorización para una actividad no se extiende automáticamente a las demás: alojamiento no implica agencia de viajes; restaurante no implica venta mayorista; guía no implica transporte; producción artística no implica explotación de un medio de radiodifusión; y alquiler de vehículo no equivale a transportación turística.

### 28.2. Alojamiento turístico y arrendamiento

Distinguir alojamiento turístico, arrendamiento de vivienda, hospedaje de corta duración, habitaciones en vivienda particular, hostal, hotel, villa, casa de renta y otros establecimientos. El alojamiento comercial puede exigir inscripción o habilitación turística, autorización de la vivienda/local, condiciones higiénico-sanitarias, seguridad, protección contra incendios, registro de huéspedes y obligaciones tributarias.

La inscripción del inmueble o del titular en un registro no debe presumirse equivalente a licencia turística ni a autorización de obra, cambio de uso o capacidad. Verificar por separado: titularidad/uso legal del inmueble; compatibilidad urbanística; autorización de actividad; capacidad y condiciones de alojamiento; servicios incluidos; registro turístico; requisitos sanitarios; y obligaciones sobre huéspedes.

Para arrendamiento de vivienda, revisar además la legislación de vivienda y arrendamiento, sin asumir que toda renta temporal es actividad hotelera ni que la etiqueta «alquiler» excluye la normativa turística cuando el servicio ofrecido es efectivamente alojamiento turístico con prestaciones accesorias.

### 28.3. Restauración, cafeterías y servicios gastronómicos

Restaurantes, cafeterías, bares, servicios de comida preparada, catering y establecimientos gastronómicos deben analizarse junto con las secciones 14 (comercio interior), 21 (alimentos e inocuidad) y 19 (transporte y logística) de esta matriz.

Separar: preparación y expendio inmediato; elaboración para terceros; catering y banquetes; venta minorista; venta mayorista; suministro a hoteles y otros establecimientos; entrega a domicilio; y venta de bebidas alcohólicas. La autorización para elaborar y vender al consumidor final no concede automáticamente autorización para comercio mayorista, producción industrial, importación o distribución.

Requisitos transversales: licencia o habilitación comercial aplicable; licencia sanitaria; condiciones del local; manipuladores capacitados; agua potable; cadena de frío; control de plagas; trazabilidad; etiquetado cuando corresponda; gestión de residuos; y requisitos de protección contra incendios. Si se comercializan bebidas alcohólicas, comprobar el régimen específico de autorización, horarios, venta y consumo, sin inferirlo de la licencia gastronómica general.

### 28.4. Agencias, operadores, guías y excursiones

Diferenciar agencia de viajes, operador turístico, receptivo, intermediario de reservas, guía turístico, organizador de excursiones, prestador de experiencias y plataforma de comercialización. La intermediación, organización y venta de paquetes pueden exigir autorización e inscripción en el Registro Nacional de Agencias de Viajes u otros registros turísticos según el tipo de servicio.

Una plataforma que publica ofertas o procesa reservas no necesariamente es agencia de viajes; pero si organiza, combina, vende o responde contractualmente por servicios turísticos, debe evaluarse la función real y no solo su denominación tecnológica. Registrar quién contrata con el viajero, quién cobra, quién presta cada servicio, quién responde por cancelaciones y qué licencias tiene cada proveedor.

Los guías deben cumplir requisitos de acreditación o habilitación que correspondan a la modalidad y destino. No asumir que una persona que presta acompañamiento cultural o traducción queda habilitada para vender excursiones, operar como agencia o transportar pasajeros.

### 28.5. Transporte turístico y alquiler de vehículos

La Resolución 70/2026 del MINTUR regula aspectos del transporte turístico terrestre y diferencia esta actividad del alquiler de vehículos. Debe leerse junto a la Resolución 140/2024 MINTRANS y al Decreto-Ley 168 sobre Licencia de Operación de Transporte, además de la sección 19 de esta matriz.

Separar el alquiler de un vehículo sin conductor, la transportación remunerada de pasajeros, el traslado turístico, los circuitos/excursiones, el transporte de equipaje y los servicios de intermediación. La licencia para arrendar vehículos no implica habilitación para transportar turistas; la LOT y las condiciones de turismo deben verificarse según el servicio real, el vehículo, el operador y el destino.

### 28.6. Recreación, deportes, parques y actividades de aventura

Clasificar por riesgo y tipo de instalación: parques recreativos, piscinas, gimnasios, instalaciones deportivas, actividades náuticas, buceo, senderismo, escalada, excursiones de naturaleza, turismo rural y actividades de aventura. Pueden concurrir autorizaciones turísticas, ambientales, marítimas, de uso de suelo, sanitarias, de seguridad y de protección civil.

Cuando se utilicen áreas protegidas, zonas costeras, recursos hídricos, cuevas, bosques, especies silvestres o patrimonio natural, revisar la Ley 150/2022 y permisos CITMA/autoridades sectoriales. La autorización turística no sustituye permiso ambiental, concesión, autorización marítima o consentimiento del titular del área. Para actividades con riesgo físico, documentar seguros exigibles, evaluación de riesgos, personal competente, equipos certificados, protocolos de emergencia y límites de capacidad.

### 28.7. Cultura, arte, espectáculos y patrimonio

Distinguir producción artística independiente, presentación en vivo, música, teatro, danza, artes visuales, fotografía, producción audiovisual, artesanía, edición, venta de obras, enseñanza artística, gestión de espacios y explotación de patrimonio cultural. El ejercicio de una actividad artística no implica por sí mismo autorización para explotar bienes patrimoniales, organizar espectáculos en cualquier local, operar medios de comunicación o realizar actividades reservadas.

La Ley 155/2022 «De los Derechos del Autor y del Artista Intérprete» y la legislación de patrimonio cultural, museos, monumentos y protección de bienes culturales deben considerarse en la contratación, reproducción, comunicación pública, distribución y comercialización de obras. Verificar titularidad o licencias de derechos de autor, derechos conexos, imagen, música, obras audiovisuales y contenidos de terceros.

La utilización de inmuebles o bienes declarados patrimonio cultural puede exigir autorización específica para obras, uso, filmación, eventos, explotación comercial o intervención. La licencia de actividad del promotor no sustituye la autorización del titular ni la aprobación de la autoridad patrimonial.

### 28.8. Espectáculos, música y contenidos audiovisuales

Para conciertos, festivales, fiestas, eventos, proyecciones, rodajes y espectáculos, separar productor, promotor, artista, titular del local, proveedor técnico, vendedor de entradas, operador audiovisual y titular de derechos. Verificar autorización del evento, uso del local, aforo, horarios, ruido, seguridad, protección contra incendios, derechos de autor y obligaciones tributarias.

La producción de contenido audiovisual o artístico no debe confundirse con transmisión de radio/televisión o agencia noticiosa, que están sujetas a las restricciones específicas del Decreto 160. La publicación de contenido en Internet tampoco habilita a operar un servicio de telecomunicaciones ni a prestar servicios noticiosos reservados.

### 28.9. Datos y bloqueos de PymeCore

Por cada servicio turístico/cultural registrar: (1) actor y forma jurídica; (2) actividad y CNAE; (3) modalidad y público; (4) local/inmueble y uso autorizado; (5) registro/licencia turística; (6) licencia comercial y sanitaria; (7) capacidad, aforo y horarios; (8) servicios incluidos y prestadores subcontratados; (9) intermediación/paquete y responsable contractual; (10) transporte, vehículo y LOT; (11) permisos ambientales, marítimos o patrimoniales; (12) derechos de autor, intérprete e imagen; (13) seguridad, protección contra incendios y emergencias; (14) tratamiento de datos de huéspedes y clientes; (15) cobros, moneda y medios de pago; y (16) gestión de residuos y alimentos.

**Bloqueos:** (a) no equiparar alojamiento con agencia de viajes; (b) no permitir que la licencia de restaurante cubra comercio mayorista o producción industrial sin autorización; (c) separar alquiler de vehículos de transporte turístico; (d) exigir habilitación de agencia/operador cuando la función real sea intermediación u organización turística regulada; (e) no utilizar áreas protegidas o patrimonio sin autorizaciones; (f) bloquear eventos sin habilitación del local, aforo y condiciones de seguridad; (g) verificar derechos de autor y conexos; (h) no confundir producción audiovisual con radiodifusión o servicios noticiosos; y (i) exigir controles de datos personales para huéspedes y clientes.

### 28.10. Fuentes y reservas

- Decreto 160/2026, GOC-2026-412-O62, Anexo Único: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/ordinaria/62/
- Resolución 70/2026 MINTUR, Gaceta Ordinaria No. 73, 03/09/2026, transporte turístico terrestre: referencia cruzada con la sección 19; cotejar texto íntegro y anexos antes de automatizar.
- Resolución 140/2024 MINTRANS y Decreto-Ley 168, Licencia de Operación de Transporte: GOC-2024-O78; referencia cruzada con sección 19.
- Ley 150/2022, GOC-2023-771-O87: https://www.directoriocubano.com/servicios/gaceta-oficial/2023/ordinaria/87/
- Ley 155/2022, derechos del autor y del artista intérprete: texto y disposiciones complementarias pendientes de cotejo de vigencia y alcance.
- Normativa de alojamiento, agencias de viajes, guías y Registro Nacional de Agencias de Viajes: pendiente de inventario de resoluciones MINTUR vigentes y procedimientos de inscripción.
- Legislación de vivienda, patrimonio cultural, espectáculos públicos, seguridad contra incendios y derechos de autor: pendiente de cotejo integral y consolidación de modificaciones.

**Pendiente antes de cerrar el módulo:** cotejar el texto literal y códigos CNAE de los numerales del Anexo Decreto 160 que afectan alojamiento, gastronomía, agencias, recreación y cultura; inventariar resoluciones MINTUR vigentes para alojamiento, agencias, guías y registros; verificar requisitos territoriales de arrendamiento y compatibilidad urbanística; cotejar íntegramente Resolución 70/2026; confirmar Ley 155/2022 y régimen patrimonial; y completar reglas de espectáculos, alcohol, aforo, incendios y seguros. Esta sección es una matriz de clasificación, no una licencia turística, sanitaria, comercial ni patrimonial.


## 29. Servicios profesionales, jurídicos, contables, consultoría, arquitectura, ingeniería, diseño y publicidad

**Corte:** 8 de diciembre de 2026. Este módulo distingue servicios de apoyo y consultoría general de actos profesionales que requieren título, habilitación, inscripción, autorización administrativa o ejercicio a través de una entidad regulada. El objeto social, el título académico del prestador y el CNAE no sustituyen la habilitación específica que exija la legislación sectorial.

### 29.1. Regla de clasificación del Decreto 160/2026

El numeral 46 del Anexo Único incluye actividades profesionales, científicas y técnicas que pueden ejercer actores económicos no estatales, condicionadas a la habilitación profesional correspondiente cuando proceda. Su lectura no elimina las reservas de otros numerales ni autoriza a realizar actos que leyes especiales atribuyan a profesionales, entidades o registros determinados.

Clasificar por entregable y responsabilidad: asesoramiento general; informe técnico; dictamen con efectos legales; representación; firma de proyecto; certificación; auditoría; peritaje; defensa judicial; intermediación; gestión de fondos; o ejecución material de obra. Una consultoría no debe comercializarse como certificación, auditoría legal, representación o dictamen oficial si carece de habilitación.

### 29.2. Servicios jurídicos y representación

Separar información jurídica general, investigación documental, traducción jurídica, gestión administrativa y apoyo contractual de la prestación profesional de servicios de abogacía, representación procesal, defensa, asesoramiento reservado, fe pública notarial y funciones registrales.

La Ley 140/2021 «De los Tribunales de Justicia», la Ley 141/2021 «Código de Procesos», la legislación notarial y registral y las normas que regulan la Organización Nacional de Bufetes Colectivos y el ejercicio de la abogacía delimitan quién puede representar, defender, autenticar o emitir determinados instrumentos con efectos legales. No presumir que una sociedad privada de consultoría puede prestar defensa judicial o servicios notariales por incluirlos en su objeto social.

**Bloqueo:** PymeCore debe impedir que un actor sin habilitación se anuncie como bufete, abogado, notario, representante procesal o entidad autorizada para emitir documentos públicos; permitir servicios auxiliares solo si no invaden actos reservados y se describe claramente su alcance.

### 29.3. Contabilidad, auditoría y servicios tributarios

Distinguir teneduría de libros, procesamiento de nóminas, facturación, organización documental, consultoría de gestión, preparación de información financiera, auditoría independiente, certificación de estados financieros y representación ante autoridades tributarias.

La Ley 159/2022 «De la Auditoría» y sus normas complementarias regulan la actividad de auditoría y los requisitos de auditores y sociedades de auditoría. No debe presentarse una revisión contable, compilación o asesoría tributaria como auditoría independiente si no se cumplen las condiciones de habilitación, independencia y registro. La externalización de la contabilidad tampoco transfiere al proveedor la responsabilidad legal del contribuyente por declaraciones, tributos o conservación de documentos.

Registrar el alcance del encargo, normas aplicadas, independencia, profesional responsable, inscripción/autorización, responsabilidad por firma, acceso a datos y conservación. Para auditorías de entidades o sectores sujetos a reglas especiales, verificar además la autoridad supervisora y el régimen sectorial.

### 29.4. Arquitectura, ingeniería y diseño técnico

Separar diseño gráfico, diseño industrial, modelado visual, delineación, levantamientos, consultoría técnica, cálculo estructural, proyecto ejecutivo, dirección facultativa, supervisión, certificación y firma de proyectos de construcción o instalaciones.

La Ley 150/2022 ambiental, el Decreto 327/2014 del proceso inversionista, las normas de construcción y las disposiciones de vivienda y ordenamiento territorial pueden exigir licencia, autorización, proyecto aprobado, firma de profesionales competentes, dictámenes técnicos y supervisión. La habilitación del prestador no sustituye la licencia de obra ni la aprobación del proyecto.

Para arquitectura e ingeniería, registrar título, especialidad, experiencia, inscripción profesional si aplica, alcance de firma, responsabilidad técnica, seguro si resulta exigible, titular del proyecto, localización, uso y categoría de obra. No permitir que un servicio de diseño visual se anuncie como proyecto constructivo aprobado, cálculo estructural certificado o dirección técnica si no cuenta con habilitación.

### 29.5. Consultoría de gestión, economía y recursos humanos

Consultoría empresarial, planificación, organización, estudios de mercado, gestión de proyectos, selección de personal, formación corporativa y asesoramiento administrativo pueden ser servicios distintos de auditoría, intermediación financiera, asesoría jurídica reservada, agencia de empleo regulada o certificación.

La contratación de servicios de selección o gestión de personal no convierte al consultor en empleador ni le transfiere las obligaciones del empleador. Si la empresa suministra trabajadores, intermedia colocaciones, administra nóminas, maneja datos sensibles o representa a terceros, comprobar el régimen laboral, tributario y de datos aplicable.

Para consultoría económica y financiera, no confundir análisis general o planificación con captación de depósitos, concesión de crédito, intermediación de inversiones, gestión de carteras, seguros o servicios de pago, que se evalúan en la sección 22 y pueden requerir licencia del BCC u otra autoridad.

### 29.6. Publicidad, comunicación, diseño y producción de contenidos

Distinguir diseño gráfico, identidad visual, marketing, publicidad comercial, fotografía, producción audiovisual, relaciones públicas, gestión de redes y creación de contenidos, de agencia noticiosa, radiodifusión, televisión y servicios de telecomunicaciones sujetos a restricciones específicas del Decreto 160.

La publicidad debe ser veraz, identificable y no engañosa; comprobar reglas sectoriales para alimentos, medicamentos, servicios de salud, bebidas alcohólicas, servicios financieros y actividades reguladas. La autorización para diseñar o producir un anuncio no implica autorización para comercializar el producto anunciado ni para difundir noticias por canales reservados.

Verificar derechos de autor, derechos conexos, imagen, música, marcas, bases de datos, fotografías y contenidos de terceros. En campañas que recopilen datos o segmenten usuarios, aplicar la Ley 149/2022 y las obligaciones contractuales de tratamiento.

### 29.7. Servicios inmobiliarios, tasación y corretaje

Separar administración de inmuebles, mantenimiento, fotografía, publicidad de propiedades, asesoría documental, tasación, intermediación inmobiliaria y representación en compraventa o arrendamiento. La publicidad de un inmueble o la gestión de citas no equivale necesariamente a corretaje; la negociación, representación, cobro de comisiones o intermediación contractual debe analizarse bajo la legislación civil, inmobiliaria y económica aplicable.

No declarar a un actor habilitado para tasar bienes con efectos judiciales, bancarios, fiscales o administrativos sin acreditar los requisitos de perito o tasador que correspondan. La administración de un inmueble no concede derechos de propiedad, facultades notariales ni capacidad para realizar actos registrales.

### 29.8. Profesiones sanitarias y otras profesiones especialmente reguladas

Los servicios profesionales relacionados con salud, farmacia, psicología clínica, diagnóstico, rehabilitación, veterinaria, seguridad, transporte, energía, minería, ambiente y telecomunicaciones se rigen además por los módulos sectoriales respectivos. El numeral 46 no desplaza la Ley 165/2023 de Salud Pública, las licencias MINSAP, las reglas de ejercicio profesional ni las restricciones de los numerales 39–41 y otros del Decreto 160.

Si el servicio puede afectar vida, salud, seguridad estructural, patrimonio público, fondos de terceros o derechos procesales, exigir clasificación reforzada, verificación documental de profesional habilitado y revisión de la autoridad competente.

### 29.9. Datos que debe capturar PymeCore y bloqueos

Por cada servicio profesional registrar: (1) actor y forma jurídica; (2) actividad y CNAE; (3) entregable y efectos jurídicos/técnicos; (4) profesión y especialidad; (5) título, homologación e inscripción; (6) licencia/autorización individual y de entidad; (7) firma o certificación que se emite; (8) representación de terceros; (9) independencia y conflicto de interés; (10) datos y documentación a los que accede; (11) responsabilidad contractual y seguro; (12) cliente y sector regulado; (13) permisos de obra/ambiente/salud/finanzas; (14) propiedad intelectual y publicidad; y (15) subcontratistas y personal responsable.

**Bloqueos:** (a) no convertir el numeral 46 en autorización general para actos profesionales reservados; (b) no permitir defensa judicial, fe pública o representación procesal sin habilitación; (c) no anunciar auditoría independiente o certificación financiera sin requisitos legales; (d) no firmar proyectos, cálculos o dictámenes técnicos sin competencia y habilitación; (e) no confundir consultoría financiera con intermediación o actividad bancaria; (f) no confundir marketing con agencia noticiosa o radiodifusión; (g) exigir licencias sectoriales para actos sanitarios, mineros, ambientales, transporte o telecomunicaciones; y (h) aplicar protección de datos a expedientes de clientes y trabajadores.

### 29.10. Fuentes y reservas

- Decreto 160/2026, GOC-2026-412-O62, especialmente numeral 46 del Anexo Único y numerales sectoriales relacionados: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/ordinaria/62/
- Ley 159/2022 «De la Auditoría»: texto oficial y disposiciones complementarias pendientes de cotejo integral.
- Ley 140/2021 «De los Tribunales de Justicia» y Ley 141/2021 «Código de Procesos»: verificar texto vigente y reglas de representación.
- Normativa de Organización Nacional de Bufetes Colectivos, ejercicio de abogacía, notariado y registros: inventario y cotejo pendientes.
- Decreto 327/2014, proceso inversionista: https://www.directoriocubano.com/servicios/gaceta-oficial/norma/decreto-327-de-2014-de-consejo-de-ministros/
- Ley 150/2022, GOC-2023-771-O87: https://www.directoriocubano.com/servicios/gaceta-oficial/2023/ordinaria/87/
- Ley 149/2022, GOC-2022-832-O90: https://www.directoriocubano.com/servicios/gaceta-oficial/norma/goc-2022-832-o90/

**Pendiente antes de cerrar el módulo:** cotejar literalmente todos los numerales profesionales del Anexo y sus códigos CNAE; verificar texto, vigencia y reglamentos de la Ley 159/2022; completar régimen de ejercicio de abogacía, notariado, representación y tasación; identificar reglas de habilitación de arquitectura/ingeniería y firma de proyectos; inventariar normas de publicidad y servicios inmobiliarios; y confirmar los requisitos de auditoría, contabilidad y consultoría por sector. Esta sección es una matriz de clasificación, no una habilitación profesional ni una autorización para emitir certificaciones oficiales.


## 30. Servicios ambientales, residuos, reciclaje, economía circular, limpieza y saneamiento

**Corte:** 8 de diciembre de 2026. Este módulo incorpora el Decreto 180/2026, «De los Servicios Comunales», GOC-2026-668-O99, publicado en la Gaceta Oficial Ordinaria No. 99 de 1 de diciembre de 2026 y vigente desde el 8 de diciembre de 2026. La incorporación de operadores no estatales a servicios comunales debe analizarse conforme a esta norma y a la contratación municipal, sin confundirla con una habilitación general para gestionar cualquier clase de residuo.

### 30.1. Servicios comunales y participación de actores económicos

El Decreto 180/2026 reorganiza la prestación y financiación de servicios comunales. Entre las actividades descritas se incluyen limpieza de calles, recogida de desechos sólidos, mantenimiento de parques y espacios públicos, suministro de agua mediante cisternas, alumbrado público y servicios funerarios. La prestación onerosa queda vinculada a contratos económicos autorizados por el Consejo de la Administración Municipal. La norma reconoce la participación de actores económicos conforme a la legislación vigente; no equivale a una autorización automática para operar en cualquier municipio ni a una concesión nacional general.

La prestación requiere encaje con la planificación y el control municipal, el contrato autorizado, los estándares de calidad, la forma y frecuencia del servicio, los mecanismos de pago y las obligaciones sanitarias y ambientales. El Decreto contempla tarifas diferenciadas: sin subsidio para actores económicos, subsidiadas para hogares según ingresos y vulnerabilidad y acuerdos con residentes; prevé tarifas sociales o gratuidad para hogares en situación de vulnerabilidad. No establece una tarifa nacional uniforme. Los municipios deben adecuar estructuras, normas y planes en el plazo previsto por la disposición.

**Regla PymeCore:** clasificar por municipio, servicio exacto, titular del contrato, autorización municipal, territorio/ruta, usuarios, frecuencia, estándares, tarifa aprobada, moneda, mecanismo de pago, destino de residuos y subcontratistas. No habilitar el servicio solo por objeto social o por el registro como MIPYME/TCP/cooperativa.

### 30.2. Recogida, barrido y limpieza urbana

Diferenciar recogida domiciliaria y comercial de residuos sólidos comunes, barrido manual/mecánico, limpieza de espacios públicos, recogida de escombros, restos de poda, limpieza de solares, limpieza de instalaciones privadas y transporte de residuos a instalaciones de transferencia o tratamiento.

Para los servicios comunales sujetos al Decreto 180/2026, verificar contrato económico y autorización del Consejo de la Administración Municipal, así como estándares y reglas territoriales. Los servicios privados de limpieza de inmuebles o instalaciones no deben confundirse automáticamente con el servicio público comunal; determinar el lugar, el residuo, el destinatario y si se presta por encargo municipal o directamente a un cliente privado.

No asumir que el contrato de recogida autoriza por sí mismo tratamiento, clasificación industrial, almacenamiento prolongado, disposición final, exportación o importación de residuos. Cada etapa y destino debe examinarse separadamente.

### 30.3. Residuos no peligrosos, recuperación y reciclaje

La Ley 150/2022 promueve prevención y minimización de residuos, recuperación, reutilización, reciclaje, aprovechamiento económico de residuales y economía circular. Reconoce la promoción de empresas gestoras de residuos y de ingeniería ambiental. Esto respalda el desarrollo de actividades de recuperación y valorización, pero no elimina las normas técnicas, ambientales, sanitarias, de uso del suelo, transporte, almacenamiento y actividad económica aplicables.

Separar clasificación y separación en origen; recolección selectiva; acopio y almacenamiento temporal; compactación, trituración, lavado y acondicionamiento; recuperación de materiales y reciclaje; transformación industrial de material recuperado; comercialización de materias primas secundarias; compostaje y tratamiento biológico; transferencia, tratamiento y disposición final.

El acopio o reciclaje de papel, cartón, vidrio, metales, plásticos, textiles, neumáticos, residuos de construcción u orgánicos no debe recibir una clasificación universal. Verificar contaminación, composición, volumen, proceso, emisiones, vertimientos, ruido, riesgo de incendio, lixiviados, residuos secundarios, localización y destino. Si el proceso se convierte en manufactura, aplicar además la sección 25 y los numerales pertinentes del Decreto 160.

### 30.4. Desechos peligrosos y residuos especiales

Los artículos 87–89 de la Ley 150/2022 establecen el marco de clasificación y manejo de desechos peligrosos; la importación, exportación, tránsito y disposición requieren autorización previa del CITMA. Los generadores deben crear facilidades y disponer de financiamiento para su gestión; las entidades dedicadas a la disposición final tienen obligaciones adicionales, incluida la utilización de tecnologías avanzadas conforme al estado del conocimiento.

No inferir que una autorización para recoger residuos sólidos comunes cubre aceites usados, baterías, acumuladores, residuos químicos, solventes, pinturas, plaguicidas, residuos infecciosos/sanitarios, lodos contaminados, equipos con componentes peligrosos o envases con restos peligrosos. Exigir clasificación técnica, identificación del generador, compatibilidad, embalaje, etiquetado, almacenamiento, transporte, trazabilidad y destino autorizado, según la regulación específica aplicable.

Para residuos sanitarios, revisar además la Ley 165/2023 de Salud Pública y las disposiciones sanitarias específicas: los establecimientos deben disponer de planes de manejo, inventarios y controles; el manejo fuera de la entidad generadora puede requerir licencia ambiental para los residuos priorizados. No extrapolar esas reglas a todos los residuos municipales, ni tratar residuos sanitarios como residuos comunes.

### 30.5. Tratamiento, disposición final y economía circular

Separar instalaciones de transferencia, plantas de clasificación, reciclaje, compostaje, digestión, tratamiento físico-químico, incineración, rellenos sanitarios, vertederos, celdas de seguridad y disposición de desechos peligrosos. Cada instalación puede activar evaluación de impacto ambiental, licencia ambiental, compatibilidad territorial, autorizaciones hidráulicas, sanitarias, de construcción, seguridad contra incendios y controles de emisiones/vertimientos.

La licencia ambiental no debe presumirse sustituida por el contrato municipal ni por la aprobación de un proyecto de economía circular. Tampoco la condición de reciclador o recuperador autoriza a disponer residuos de terceros o gestionar desechos peligrosos.

### 30.6. Saneamiento, aguas residuales, limpieza de fosas y servicios hidráulicos

Distinguir limpieza de fosas sépticas, desobstrucción de redes interiores privadas, succión y transporte de lodos, tratamiento de aguas residuales, operación de plantas, mantenimiento de redes públicas, suministro de agua en cisternas y servicios de saneamiento comunal.

La Ley 124/2017 «De las Aguas Terrestres» y su Reglamento, Decreto 337/2017, regulan protección, conservación, uso racional, planificación y control de recursos e infraestructura hidráulica. La descarga o vertimiento, extracción/captación, intervención en cauces, conexión a redes y operación de infraestructura pública no se deducen de una licencia de limpieza o transporte. Requieren comprobar autorización y autoridad competente, parámetros de calidad, destino de lodos, permisos ambientales y condiciones municipales.

El Decreto 180/2026 incluye el suministro alternativo de agua mediante cisternas dentro de servicios comunales; no debe interpretarse como permiso general para captar agua, explotar fuentes, distribuir agua potable sin control sanitario o operar redes de acueducto. Verificar contrato/encargo municipal, origen del agua, calidad, transporte, limpieza de cisternas, trazabilidad y control sanitario.

### 30.7. Limpieza industrial, control de plagas y servicios ambientales

La limpieza de instalaciones, desinfección, control de vectores y plagas, monitoreo ambiental, consultoría, muestreo, laboratorio, remediación de suelos, restauración ecológica y operación de equipos anticontaminación son actividades distintas. Verificar sustancias empleadas, exposición de trabajadores, licencias sanitarias, seguridad química, registro de productos, gestión de envases y residuos, uso de biocidas/plaguicidas, autorizaciones ambientales y alcance de acreditación de laboratorios.

La consultoría o el muestreo no equivalen a certificación oficial, inspección estatal ni aprobación de cumplimiento ambiental. La limpieza de un sitio contaminado no autoriza la manipulación o disposición de los residuos peligrosos generados.

### 30.8. Reglas de decisión y bloqueos

1. **Residuo común municipal:** admitir evaluación de servicio privado/comunal conforme al Decreto 180/2026, sujeto a contrato económico y autorización municipal, requisitos sanitarios y ambientales.
2. **Residuo comercial/industrial no peligroso:** identificar generador, clasificación, transporte, almacenamiento, tratamiento y destino; verificar requisitos ambientales y territoriales.
3. **Residuo peligroso:** bloquear contratación/operación hasta acreditar clasificación, autorizaciones y trazabilidad exigibles; aplicar artículos 87–89 de Ley 150.
4. **Importación, exportación o tránsito de desechos peligrosos:** bloquear sin autorización previa del CITMA.
5. **Tratamiento o disposición final:** exigir evaluación de instalación y licencia ambiental, permisos sectoriales y controles operativos aplicables.
6. **Aguas residuales y lodos:** no equiparar limpieza/aspiración con autorización de vertimiento o tratamiento.
7. **Agua en cisternas:** exigir origen autorizado, calidad sanitaria, contrato o habilitación territorial y controles de transporte/almacenamiento.
8. **Reciclaje y valorización:** evaluar el proceso real y el producto resultante; si existe transformación manufacturera, aplicar también sección 25.
9. **Servicios comunales:** el objeto social no reemplaza autorización contractual municipal ni la aprobación local de estándares y tarifas.
10. **Servicios ambientales profesionales:** la consultoría no sustituye certificación, inspección, licencia ambiental ni acto de autoridad.

### 30.9. Datos que debe capturar PymeCore

Actor y forma jurídica; servicio y CNAE; municipio y área de operación; modalidad pública/comunal o privada; entidad contratante; autorización del Consejo de la Administración Municipal; contrato y vigencia; frecuencia y estándares; tipo/código de residuo; origen y generador; peligrosidad y composición; cantidades y unidades; segregación y embalaje; vehículos y rutas; instalaciones y capacidad; almacenamiento máximo; tratamiento y tecnología; destino final y receptor autorizado; licencias ambientales/sanitarias/hidráulicas; permisos de construcción y uso del suelo; emisiones, vertimientos, lixiviados y ruido; trabajadores y seguridad; subcontratistas; tarifas y régimen de subsidio; trazabilidad y comprobantes de entrega.

### 30.10. Fuentes y reservas documentales

- Decreto 180/2026 «De los Servicios Comunales», GOC-2026-668-O99, Gaceta Oficial Ordinaria No. 99, 1 de diciembre de 2026: https://www.directoriocubano.com/servicios/gaceta-oficial/norma/goc-2026-668-o99/
- Ley 150/2022 «Del Sistema de los Recursos Naturales y el Medio Ambiente», GOC-2023-771-O87, especialmente artículos 11, 73 y 87–89: https://www.directoriocubano.com/servicios/gaceta-oficial/norma/goc-2023-771-o87/
- Ley 124/2017 «De las Aguas Terrestres» y Decreto 337/2017, GOC-2017-716-EX51: https://faolex.fao.org/docs/pdf/cub184134.pdf
- Ley 165/2023 «De la Salud Pública», GOC-2026-122-O9, reglas sobre residuos sólidos y sanitarios, planes de manejo e inventarios: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/ordinaria/9/
- Decreto 160/2026, GOC-2026-412-O62, Anexo Único, numerales de actividades ambientales, residuos y servicios comunales: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/ordinaria/62/

**Reservas:** se identificó la ficha de publicación del Decreto 180/2026 y referencias coincidentes a sus artículos y vigencia; antes de parametrizar cada requisito deberá cotejarse el PDF íntegro de Gaceta No. 99, especialmente definiciones, sujetos, alcance de servicios, régimen contractual, disposiciones transitorias y anexos. También queda pendiente inventariar normas complementarias de residuos no peligrosos, residuos especiales, transporte y almacenamiento, licencias ambientales, saneamiento y vertimientos, tarifas y procedimientos municipales. No se presume una autorización general para todas las operaciones de residuos ni una tarifa municipal ya aprobada por el solo hecho de la entrada en vigor del Decreto 180.


### 30.11. Aclaración de jerarquía y concordancia con los numerales 23 y 24 del Decreto 160/2026

La lectura literal del Anexo Único del Decreto 160/2026 es determinante para clasificar estas actividades:

- **Numeral 23 — recogida y manejo de desechos peligrosos (CNAE 3812, 3822):** actividad no autorizada a los actores económicos no estatales. El Decreto 180/2026 sobre servicios comunales no debe interpretarse como derogación tácita ni como excepción general a esta reserva. No habilitar a un actor no estatal para recoger o manejar desechos peligrosos por el solo hecho de obtener un contrato municipal de recogida de residuos comunes.
- **Numeral 24 — descontaminación y otros servicios de gestión de desechos (CNAE 3900):** actividad autorizable o condicionada, requiere autorización y certificación ambiental. El propio Anexo dispone expresamente que la gestión de residuos sólidos urbanos, plásticos y aprovechables puede ser ejercida por actores económicos no estatales.

Esta regla especial del numeral 24 debe reflejarse en la decisión de PymeCore: la gestión de residuos sólidos urbanos, plásticos y aprovechables no se clasifica como prohibida en general; debe comprobarse la autorización y certificación ambiental exigidas y las demás condiciones del proceso concreto. La excepción expresa no se extiende a desechos peligrosos del numeral 23, ni autoriza automáticamente instalaciones de tratamiento, disposición final, importación/exportación, vertimientos o transporte de sustancias peligrosas.

El Decreto 180/2026 regula el marco de prestación de servicios comunales y sus contratos económicos municipales; el numeral 24 del Decreto 160/2026 delimita la actividad económica y sus condiciones ambientales. Son controles acumulativos cuando ambos regímenes resultan aplicables: **clasificación de actividad + habilitación ambiental + contrato/autorización municipal**, sin que uno sustituya al otro.

**Corrección de implementación:** en las reglas de decisión de esta sección, interpretar «residuo común municipal» en armonía con la autorización expresa del numeral 24 para residuos sólidos urbanos, plásticos y aprovechables; mantener bloqueo del numeral 23 para desechos peligrosos y no extender el régimen de servicios comunales a residuos peligrosos. El código CNAE 3900 no debe tratarse como una autorización indivisible para todas las operaciones: clasificar por actividad real, tipo de residuo y etapa de gestión.

Fuente literal: Decreto 160/2026, GOC-2026-412-O62, Anexo Único, numerales 23 y 24: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/ordinaria/62/ . La ficha de la edición reproduce expresamente ambas reglas y los CNAE correspondientes.
