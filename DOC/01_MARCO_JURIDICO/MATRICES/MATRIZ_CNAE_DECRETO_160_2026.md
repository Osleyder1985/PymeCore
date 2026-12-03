# Matriz preliminar de correspondencia CNAE y Decreto 160/2026

- **Proyecto:** PymeCore
- **Fecha de elaboración:** 3 de diciembre de 2026
- **Estado:** Matriz de trabajo; requiere cotejo final con los originales oficiales y validación por las autoridades sectoriales.
- **Fuente CNAE del proyecto:** `DOC/13_EXTRACCION_DOCUMENTAL/CNAE_EXTRAIDO/CNAE PRELIMINAR.csv`, extraído del libro `CNAE.xlsx`.
- **Advertencia:** El libro CNAE del repositorio está identificado como «VERSIÓN DE TRABAJO» y «CNAE PRELIMINAR». Los códigos y nombres se reproducen de esa extracción; no se certifica que sea la versión oficial vigente.

## 1. Criterio jurídico aplicado

El Decreto 160/2026 dispone:

- **Artículo 3.1 y 3.2:** los actores económicos no estatales pueden ejercer actividades lícitas, salvo las identificadas como no autorizadas o condicionadas en el Anexo Único; las no incluidas se consideran permitidas, sin perjuicio de licencias, certificaciones y límites sectoriales.
- **Artículo 4:** distingue prohibición absoluta, no autorizada a actores no estatales, no autorizada a trabajadores por cuenta propia (admisible para MiPymes privadas) y autorizable/condicionada.
- **Artículo 5.1 y 5.2:** la interpretación del Anexo es literal, sin analogía ni extensión; la descripción del Anexo prevalece sobre el código CNAE, que sirve de referencia estadística e interpretativa.
- **Anexo Único, numeral 25:** el comercio mayorista de los productos autorizados en la sección F no está autorizado a trabajadores por cuenta propia. La prohibición no se formula contra las MiPymes privadas. La venta de armas de fuego, neumáticas, accesorios y municiones es prohibición absoluta; otros productos restringidos —incluidos medios de transporte, metales y minerales y productos restringidos de salud— quedan sujetos a las normas especiales.
- **Anexo Único, numeral 26:** la venta mayorista de tabaco torcido y en rama no está autorizada a actores económicos no estatales.
- **Anexo Único, numeral 29:** la explotación de terminales, estaciones ferroviarias, carreteras, peajes, puentes y túneles (5221) puede ejercerse por MiPymes privadas mediante concesión, arrendamiento u otros derechos sobre activos estatales.
- **Anexo Único, numeral 32:** los servicios transitarios, agentes de aduanas y de buques y documentos de transporte (5229) no están autorizados a actores económicos no estatales.
- **Anexo Único, numeral 21:** la generación de energía con fuentes renovables y su comercialización puede ser ejercida por actores no estatales; la gestión de la red nacional está restringida y sometida a las condiciones allí indicadas.

**Significado de los estados de esta matriz:**

- **Permitida en principio:** no se identifica la actividad literal en el Anexo Único; se mantienen los permisos, licencias y requisitos sectoriales.
- **Condicionada / autorización sectorial:** el Anexo menciona expresamente la actividad o el producto, o su ejercicio depende de una habilitación especial.
- **No autorizada:** el Anexo excluye expresamente la actividad de los actores económicos no estatales.
- **Pendiente de delimitación:** el código CNAE agrupa varias operaciones y solo una parte de ellas está expresamente restringida; debe separarse la actividad literal antes de concluir.

Esta matriz evalúa una **MiPyme privada**, no un trabajador por cuenta propia. No convierte una clasificación CNAE en autorización administrativa.

## 2. Comercio mayorista

| Código | Denominación CNAE del archivo del proyecto | Relación con el proyecto | Lectura del Decreto 160/2026 para MiPyme privada |
|---|---|---|---|
| 4610 | Venta al por mayor a cambio de una retribución o por contrata | Intermediación/comisión comercial mayorista | Permitida en principio; revisar límites de intermediación y contratos. |
| 4620 | Venta al por mayor de materias primas agropecuarias y animales vivos | Abastecimiento agropecuario, si se incorpora | Permitida en principio; productos y actividades agropecuarias pueden tener controles específicos. |
| 4630 | Venta al por mayor de alimentos, bebidas y tabaco | Alimentos y bebidas; productos de tabaco | Pendiente de delimitación: el tabaco torcido y en rama está no autorizado (Anexo, num. 26); el resto queda sujeto a las normas específicas de cada producto. |
| 4641 | Venta al por mayor de productos textiles, prendas de vestir y calzado | Ropa, confecciones y calzado | Permitida en principio. |
| 4649 | Venta al por mayor de otros enseres domésticos | Muebles, aparatos domésticos, electrónica de consumo, iluminación y bicicletas y sus partes, según notas de clase | Permitida en principio; comprobar las restricciones particulares de cada mercancía. |
| 4651 | Venta al por mayor de ordenadores, equipo periférico y programas informáticos | Computadoras, impresoras, periféricos y programas | Permitida en principio; no comprende servicios de telecomunicaciones reservados. |
| 4652 | Venta al por mayor de equipo, partes y piezas electrónicos y de telecomunicaciones | Componentes electrónicos, telefonía y equipos de comunicaciones | Pendiente de delimitación: la venta de equipos y piezas no equivale a operar redes o prestar servicios de telecomunicaciones, actividades restringidas en los numerales 39 y 40. |
| 4653 | Venta al por mayor de maquinaria, equipo y materiales agropecuarios | Equipos y materiales agropecuarios, si se incorporan | Permitida en principio; verificar controles de productos específicos. |
| 4659 | Venta al por mayor de otros tipos de maquinaria y equipo | Equipos eléctricos, motores, transformadores, maquinaria y equipos varios; posible encaje de inversores y otros equipos energéticos | Permitida en principio; separar comercialización de generación, transmisión y distribución de energía. |
| 4661 | Venta al por mayor de combustibles sólidos, líquidos y gaseosos y productos conexos | Combustibles, si se pretendieran comercializar | Condicionada / autorización sectorial; no incluir como actividad disponible sin comprobar el régimen especial de combustibles y servicentros. |
| 4662 | Venta al por mayor de metales y minerales metalíferos | Metales y minerales | Condicionada / autorización sectorial; el numeral 25 remite los metales y minerales a las normas especiales. |
| 4663 | Venta al por mayor de materiales de construcción, artículos de ferretería y equipo y materiales de fontanería y calefacción | Ferretería, materiales de construcción, fontanería y calefacción | Permitida en principio; verificar mercancías controladas y requisitos técnicos. |
| 4669 | Venta al por mayor de desperdicios, desechos, chatarra y otros productos n.c.p. | No es una línea central declarada; podría abarcar mercancías no previstas | Pendiente de delimitación por producto; gestión de desechos peligrosos está restringida por el numeral 23 y la gestión de determinados residuos exige habilitación ambiental (num. 24). |
| 4690 | Venta al por mayor no especializada | Distribución mayorista de mercancías variadas | Permitida en principio para mercancías autorizadas; no neutraliza las restricciones específicas por producto. |

## 3. Comercio minorista

| Código | Denominación CNAE del archivo del proyecto | Relación con el proyecto | Lectura del Decreto 160/2026 para MiPyme privada |
|---|---|---|---|
| 4711 | Venta al por menor en comercios no especializados con predominio de la venta de alimentos, bebidas o tabaco | Tienda general con predominio de alimentos, bebidas o tabaco | Permitida en principio; productos de tabaco y bebidas alcohólicas requieren comprobar sus normas específicas. |
| 4719 | Otras actividades de venta al por menor en comercios no especializados | Tienda de surtido amplio sin predominio alimentario | Permitida en principio para productos autorizados. |
| 4721 | Venta al por menor de alimentos en comercios especializados | Tienda especializada de alimentos | Permitida en principio; sujeta a requisitos sanitarios, almacenamiento, conservación y trazabilidad. |
| 4722 | Venta al por menor de bebidas en comercios especializados | Tienda especializada de bebidas | Permitida en principio; bebidas alcohólicas sujetas a régimen específico. |
| 4730 | Venta al por menor de combustibles para vehículos automotores en comercios especializados | Combustibles para vehículos | Condicionada / autorización sectorial; el numeral 27 regula transporte por tuberías y explotación de gasolineras, además de las normas especiales de servicentros. |
| 4741 | Venta al por menor de ordenadores, equipo periférico, programas informáticos y equipo de telecomunicaciones en comercios especializados | Computadoras, impresoras, periféricos y telefonía | Permitida en principio; no habilita servicios de telecomunicaciones. |
| 4742 | Venta al por menor de equipo de sonido y de video en comercios especializados | Electrónica de consumo, audio y vídeo | Permitida en principio. |
| 4751 | Venta al por menor de productos textiles en comercios especializados | Textiles y telas | Permitida en principio. |
| 4752 | Venta al por menor de artículos de ferretería, pinturas y productos de vidrio en comercios especializados | Ferretería, pinturas, vidrio y materiales de construcción | Permitida en principio; revisar productos sujetos a control. |
| 4753 | Venta al por menor de tapices, alfombras y cubrimientos para paredes y pisos en comercios especializados | Revestimientos y artículos para el hogar | Permitida en principio. |
| 4759 | Venta al por menor de aparatos eléctricos de uso doméstico, muebles, equipo de iluminación y otros enseres domésticos en comercios especializados | Electrodomésticos, muebles, iluminación y hogar | Permitida en principio. |
| 4763 | Venta al por menor de equipo de deporte en comercios especializados | El archivo remite a esta clase la venta minorista de bicicletas y sus piezas; confirmar alcance en las notas de clase | Permitida en principio; confirmar clasificación de bicicletas en la versión oficial definitiva. |
| 4771 | Venta al por menor de prendas de vestir, calzado y artículos de cuero en comercios especializados | Ropa, calzado, confecciones y accesorios | Permitida en principio. |
| 4773 | Venta al por menor de otros productos nuevos en comercios especializados | Otros artículos nuevos de uso personal, doméstico y comercial | Permitida en principio para mercancías autorizadas; no incluye automáticamente mercancías restringidas. |
| 4781 | Venta al por menor de alimentos, bebidas y tabaco en puestos de venta y mercados | Venta de alimentos, bebidas y tabaco en mercados/puestos | Permitida en principio; comprobar las condiciones específicas para tabaco y bebidas alcohólicas. |
| 4782 | Venta al por menor de productos textiles, prendas de vestir y calzado en puestos de venta y mercados | Ropa y calzado en puestos/mercados | Permitida en principio. |
| 4789 | Venta al por menor de otros productos en puestos de venta y mercados | Otros productos en puestos/mercados | Permitida en principio para productos autorizados. |
| 4791 | Venta al por menor por correo y por Internet | Comercio electrónico y pedidos digitales con entrega física | Permitida en principio; requiere cumplir las reglas comerciales, de protección al consumidor, facturación y registro aplicables. |
| 4799 | Otras actividades de venta al por menor no realizadas en comercios, puestos de venta o mercados | Otras modalidades de venta minorista | Permitida en principio para productos autorizados; precisar modalidad concreta. |

**Nota sobre tabaco:** la extracción CNAE del proyecto no permitió verificar una clase independiente 4723. No se incorpora ese código a la matriz como código confirmado. La restricción expresa del numeral 26 se refiere a la venta mayorista de tabaco torcido y en rama; no debe ampliarse automáticamente a toda venta minorista de cualquier producto de tabaco sin localizar la norma sectorial aplicable.

## 4. Vehículos, motocicletas, bicicletas y repuestos

| Código | Denominación CNAE del archivo del proyecto | Relación con el proyecto | Lectura del Decreto 160/2026 para MiPyme privada |
|---|---|---|---|
| 4510 | Venta de vehículos automotores | Venta mayorista y minorista de automóviles, camiones y otros vehículos automotores | Condicionada / autorización sectorial: el numeral 25 incluye los medios de transporte entre los productos sujetos a normas especiales. |
| 4530 | Venta de partes, piezas y accesorios para vehículos automotores | Repuestos, motores, transmisiones, baterías, neumáticos y accesorios de automóviles | Pendiente de delimitación: la clase abarca repuestos de vehículos; comprobar si alguna pieza o mercancía tiene control especial. |
| 4540 | Venta, mantenimiento y reparación de motocicletas y sus partes, piezas y accesorios | Motocicletas, ciclomotores, piezas y mantenimiento/reparación | Condicionada / autorización sectorial para comercialización de motocicletas como medios de transporte; mantenimiento y reparación deben verificarse por separado. |
| 4649 | Venta al por mayor de otros enseres domésticos | La nota de clase incluye bicicletas y sus partes, piezas y accesorios | Permitida en principio para bicicletas y sus partes, conforme a la nota de clase. |
| 4763 | Venta al por menor de equipo de deporte en comercios especializados | La nota de exclusiones del archivo remite aquí la venta minorista de bicicletas y sus partes | Permitida en principio; confirmar la nota de clase en el CNAE oficial definitivo. |

## 5. Transporte de pasajeros y mercancías

| Código | Denominación CNAE del archivo del proyecto | Relación con el proyecto | Lectura del Decreto 160/2026 para MiPyme privada |
|---|---|---|---|
| 4921 | Transporte urbano y suburbano de pasajeros por vía terrestre | Transporte de pasajeros en rutas urbanas/suburbanas | No aparece expresamente en el Anexo Único del Decreto 160; permitido en principio, sujeto a licencias, rutas, vehículos y autorizaciones del transporte. |
| 4922 | Otras actividades de transporte de pasajeros por vía terrestre | Taxis, autobuses, excursiones, transporte contratado y escolar/empresarial | No aparece expresamente en el Anexo Único; permitido en principio, sujeto a habilitaciones sectoriales. |
| 4923 | Transporte de carga por carretera | Transporte de mercancías propias o de terceros por carretera | No aparece expresamente en el Anexo Único; permitido en principio, sujeto a autorizaciones, requisitos de vehículos, carga y operación. Distinguir transporte propio de servicio a terceros. |

## 6. Almacenamiento, logística, manipulación y distribución

| Código | Denominación CNAE del archivo del proyecto | Relación con el proyecto | Lectura del Decreto 160/2026 para MiPyme privada |
|---|---|---|---|
| 5210 | Almacenamiento y depósito | Almacenes propios, depósitos, cámaras frigoríficas y conservación de mercancías | No aparece expresamente en el Anexo Único; permitido en principio, sujeto a condiciones sanitarias, ambientales, de seguridad y de almacenamiento según mercancía. |
| 5221 | Actividades de servicios vinculadas al transporte terrestre | Servicios en terminales, estaciones y otras instalaciones terrestres | Condicionada: el numeral 29 exige, para explotación de terminales, estaciones, carreteras, peajes, puentes y túneles, concesión, arrendamiento u otro derecho sobre activos estatales. No todas las actividades de la clase son necesariamente explotación de esas infraestructuras. |
| 5224 | Manipulación de carga | Carga, descarga, estiba y desestiba | No aparece expresamente en el Anexo Único; permitida en principio, sujeta a seguridad laboral y reglas del lugar/mercancía. |
| 5229 | Otras actividades de apoyo al transporte | Coordinación logística, transitarios, gestión de envíos y documentación de transporte | No autorizada en el alcance literal del numeral 32 para servicios transitarios, agentes de aduanas y de buques y documentos de transporte. El código es amplio: separar planificación y apoyo logístico ordinario de los servicios expresamente reservados antes de concluir sobre cada subactividad. |
| 5320 | Actividades de mensajería | Recogida, clasificación, transporte y entrega de paquetes; entregas a domicilio | No aparece expresamente en el Anexo Único. El numeral 33 reserva el servicio postal universal (5310), que no debe confundirse automáticamente con mensajería (5320). Permitida en principio, sujeta a las reglas sectoriales. |

## 7. Instalación, mantenimiento y reparación técnica

| Código | Denominación CNAE del archivo del proyecto | Relación con el proyecto | Lectura del Decreto 160/2026 para MiPyme privada |
|---|---|---|---|
| 3312 | Reparación de maquinaria | Mantenimiento y reparación de maquinaria y equipo comercial/industrial; incluye refrigeración comercial en las notas de clase | No aparece expresamente en el Anexo Único para el alcance descrito; permitido en principio, salvo equipos/sectores sometidos a regulación especial. |
| 3313 | Reparación de equipo electrónico y óptico | Reparación de equipos electrónicos y de medición especializados | Permitida en principio para equipos no reservados; comprobar habilitaciones técnicas de equipos regulados. |
| 3314 | Reparación de equipo eléctrico | Motores, transformadores, baterías, generadores y equipos eléctricos | Permitida en principio; distinguir reparación de equipos de la operación de redes eléctricas reservadas. |
| 3315 | Reparación de equipo de transporte, excepto vehículos automotores | Reparación de equipos de transporte distintos de vehículos automotores | Permitida en principio, sujeta a habilitaciones específicas del equipo. |
| 3319 | Reparación de otros tipos de equipo | Reparaciones de equipos no clasificados en otras clases | Permitida en principio dentro de su alcance real; excluir armas y equipos sometidos a prohibición o control. |
| 3320 | Instalación de maquinaria y equipo industriales | Montaje e instalación especializada de maquinaria y equipos industriales | Permitida en principio; la instalación integrada a edificios puede corresponder a clases de construcción y requerir habilitaciones adicionales. |
| 4321 | Instalaciones eléctricas | Instalaciones eléctricas, sistemas, cableado y conexión de equipos | No aparece expresamente en el Anexo Único para la instalación eléctrica ordinaria; permitida en principio, sujeta a certificación y requisitos técnicos. |
| 4322 | Instalaciones de fontanería y aire acondicionado | Instalación, mantenimiento y reparación de climatización, ventilación y aire acondicionado; incluye colectores solares no eléctricos según notas de clase | No aparece expresamente en el Anexo Único para las operaciones descritas; permitida en principio, sujeta a habilitaciones técnicas. |
| 4329 | Otras instalaciones de obras de construcción | Otras instalaciones técnicas incorporadas a edificios | Permitida en principio para actividades lícitas; definir el servicio concreto y comprobar requisitos de construcción. |
| 9511 | Reparación de ordenadores y equipo periférico | Computadoras, portátiles, impresoras, pantallas y periféricos | Permitida en principio. |
| 9512 | Reparación de equipo de comunicaciones | Teléfonos, celulares, módems y equipos de comunicación | Permitida en principio para reparación de equipos; no autoriza operar redes ni prestar servicios públicos de telecomunicaciones, restringidos en los numerales 39 y 40. |
| 9521 | Reparación de aparatos electrónicos de consumo | Televisores, radios, reproductores y electrónica doméstica | Permitida en principio. |
| 9522 | Reparación de aparatos de uso doméstico y equipo doméstico y de jardinería | Refrigeradores, cocinas, lavadoras, secadoras y aires acondicionados domésticos | Permitida en principio; los sistemas centrales de aire acondicionado se remiten a 4322. |
| 9524 | Reparación de muebles y accesorios domésticos | Reparación, restauración y montaje de muebles | Permitida en principio. |
| 9529 | Reparación de otros efectos personales y enseres domésticos | Reparación de bicicletas y otros efectos personales | Permitida en principio dentro del alcance de la clase. |

**Observación sobre la extracción:** en algunas filas del CSV, la columna de código y la columna de agrupación aparecen desalineadas (por ejemplo, códigos 9512 y 9522–9529). La denominación se ha asociado al código de actividad de cuatro dígitos de la columna «CODIGO», no al campo de agrupación. Este punto debe corregirse y cotejarse en la extracción antes de generar un catálogo definitivo.

## 8. Energía solar y sistemas de energía

| Código | Denominación CNAE del archivo del proyecto | Relación con el proyecto | Lectura del Decreto 160/2026 para MiPyme privada |
|---|---|---|---|
| 4659 | Venta al por mayor de otros tipos de maquinaria y equipo | Posible clasificación de inversores, equipos y maquinaria energética | Permitida en principio para la venta de equipos; comprobar clasificación específica de cada producto. |
| 4652 | Venta al por mayor de equipo, partes y piezas electrónicos y de telecomunicaciones | Componentes electrónicos de sistemas energéticos | Permitida en principio para mercancías; no autoriza servicios de telecomunicaciones. |
| 4759 | Venta al por menor de aparatos eléctricos de uso doméstico, muebles, equipo de iluminación y otros enseres domésticos en comercios especializados | Posible encaje minorista de ciertos equipos eléctricos y domésticos | Permitida en principio; confirmar clasificación por producto. |
| 4773 | Venta al por menor de otros productos nuevos en comercios especializados | Posible encaje residual de equipos no clasificados en otra clase | Pendiente de delimitación por producto. |
| 4321 | Instalaciones eléctricas | Instalación y conexión de paneles fotovoltaicos y sistemas eléctricos | Permitida en principio para instalación eléctrica ordinaria, sujeta a requisitos técnicos. |
| 4322 | Instalaciones de fontanería y aire acondicionado | Instalación de colectores solares térmicos no eléctricos, según notas CNAE | Permitida en principio para esa instalación, sujeta a requisitos técnicos. |
| 3510 | Generación, transmisión y distribución de energía eléctrica | Generación y comercialización de electricidad con fuentes renovables, si se pretende vender energía y no solo equipos | Condicionada: el numeral 21 permite la generación con fuentes renovables y su comercialización por actores no estatales, pero no la gestión de la red nacional salvo los supuestos previstos. Este código no debe confundirse con venta/instalación de equipos. |

## 9. Conclusiones provisionales para la MiPyme

1. La mayor parte de las actividades comerciales ordinarias que se han definido no aparece prohibida de forma general en el Anexo Único del Decreto 160/2026. Se consideran permitidas en principio por el artículo 3.2, sin perjuicio de licencias, requisitos técnicos y controles de mercancías.
2. La MiPyme privada debe distinguirse de los trabajadores por cuenta propia: la limitación general del numeral 25 al comercio mayorista se formula para trabajadores por cuenta propia, no para MiPymes privadas.
3. La venta mayorista de tabaco torcido y en rama sí está expresamente no autorizada a actores económicos no estatales (numeral 26).
4. La comercialización de medios de transporte, metales, minerales, combustibles y otros productos restringidos debe someterse a las normas especiales correspondientes (numeral 25 y disposiciones sectoriales).
5. Los servicios transitarios, agentes de aduanas y de buques y documentos de transporte están expresamente no autorizados a actores económicos no estatales (numeral 32). No debe descartarse automáticamente toda actividad logística de 5229 sin separar las operaciones.
6. La explotación de terminales e infraestructuras de transporte de la clase 5221 puede requerir concesión, arrendamiento u otro derecho sobre activos estatales (numeral 29).
7. El transporte terrestre de pasajeros y carga, el almacenamiento, la manipulación de carga y la mensajería no aparecen expresamente en el Anexo Único revisado; eso no elimina la necesidad de licencias y autorizaciones sectoriales.
8. La venta de equipos solares no equivale a generar y comercializar electricidad. La generación renovable tiene previsión propia en el numeral 21.
9. Ningún código de esta matriz debe copiarse directamente al objeto social sin cotejar el CNAE oficial vigente, la descripción literal de la actividad y las normas sectoriales.

## 10. Verificaciones pendientes antes de cerrar el objeto social

- Obtener/cotejar la versión oficial vigente del Clasificador Nacional de Actividades Económicas y corregir la extracción CSV.
- Comprobar en el original de la Gaceta Oficial No. 62/2026 el texto íntegro y la paginación del Decreto 160/2026 y su Anexo Único.
- Revisar las normas sectoriales para comercio de alimentos, bebidas alcohólicas, tabaco, combustibles, vehículos y repuestos.
- Revisar los permisos de transporte de pasajeros y carga, almacenamiento, manipulación de mercancías y mensajería.
- Delimitar qué servicios de 5229 se pretenden realizar, excluyendo los transitarios, agentes de aduanas/buques y documentos de transporte expresamente no autorizados.
- Revisar el Registro Central Comercial y la licencia de cada establecimiento físico o virtual conforme al Decreto 168/2026 y las disposiciones complementarias.
- Revisar las normas técnicas, sanitarias, ambientales, eléctricas, de construcción y de seguridad aplicables a cada servicio de instalación y reparación.

## 11. Fuentes normativas y documentales

- **Decreto 160/2026**, Consejo de Ministros, Gaceta Oficial No. 62 Ordinaria, 28 de julio de 2026, GOC-2026-412-O62; especialmente arts. 3, 4 y 5 y Anexo Único, numerales 21, 23–27, 29, 32 y 33.
- **Decreto 167/2026**, Consejo de Ministros, Gaceta Oficial No. 69 Ordinaria, 28 de agosto de 2026, GOC-2026-467-O69; regulación del comercio interior mayorista y minorista.
- **Decreto 168/2026**, Consejo de Ministros, Gaceta Oficial No. 69 Ordinaria, 28 de agosto de 2026, GOC-2026-468-O69; Registro Central Comercial.
- **Resoluciones 15, 23 y 24/2026 del MINCIN**, Gaceta Oficial No. 69 Ordinaria; flexibilización del comercio mayorista, clasificador de establecimientos comerciales y requisitos técnicos para actividades comerciales.
- Libro CNAE.xlsx del repositorio PymeCore y su extracción preliminar CSV, ambos sujetos a verificación por su carácter de versión de trabajo.
