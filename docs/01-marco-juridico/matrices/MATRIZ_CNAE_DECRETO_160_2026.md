# Matriz preliminar de correspondencia CNAE y Decreto 160/2026

- **Proyecto:** PymeCore
- **Fecha de elaboración:** 3 de diciembre de 2026
- **Estado:** Matriz de trabajo; requiere cotejo final con los originales oficiales y validación por las autoridades sectoriales.
- **Fuente CNAE del proyecto:** `docs/13-extraccion-documental/cnae-extraido/CNAE PRELIMINAR.csv`, extraído del libro `CNAE.xlsx`.
- **Advertencia:** El libro CNAE del repositorio está identificado como «VERSIÓN DE TRABAJO» y «CNAE PRELIMINAR». Los códigos y nombres se reproducen de esa extracción; no se certifica que sea la versión oficial vigente.

> **Control de códigos retirados:** los códigos 4642–4647 no aparecen como registros de nivel Clase en el CNAE preliminar consultado y fueron retirados del catálogo activo por decisión del promotor. No deben tratarse como actividades seleccionadas ni como códigos confirmados. El registro histórico de la comprobación y del retiro se conserva en [ALERTA_CODIGOS_4642_4647.md](../clasificaciones/cnae/ALERTA_CODIGOS_4642_4647.md). La selección empresarial documental activa comprende 29 códigos, conforme a la decisión del promotor del 3 de diciembre de 2026, según el registro [SELECCION_EMPRESARIAL_CNAE_PYMECORE.md](../clasificaciones/cnae/SELECCION_EMPRESARIAL_CNAE_PYMECORE.md). El catálogo de referencia contiene 39 códigos; siete están excluidos y tres permanecen fuera de la selección (5310 y 4620 no incorporados; 7710 en reserva jurídica).

## 1. Criterio jurídico aplicado

El Decreto 160/2026 dispone:

- **Artículo 3.1 y 3.2:** los actores económicos no estatales pueden ejercer actividades lícitas, salvo las identificadas como no autorizadas o condicionadas en el Anexo Único; las no incluidas se consideran permitidas, sin perjuicio de licencias, certificaciones y límites sectoriales.
- **Artículo 4:** distingue prohibición absoluta, no autorizada a actores no estatales, no autorizada a trabajadores por cuenta propia (admisible para MiPymes privadas) y autorizable/condicionada.
- **Artículo 5.1 y 5.2:** la interpretación del Anexo es literal, sin analogía ni extensión; la descripción del Anexo prevalece sobre el código CNAE, que sirve de referencia estadística e interpretativa.
- **Anexo Único, numeral 25:** el comercio mayorista de los productos autorizados en la sección F no está autorizado a trabajadores por cuenta propia. La prohibición no se formula contra las MiPymes privadas. La venta de armas de fuego, neumáticas, accesorios y municiones es prohibición absoluta; otros productos restringidos —incluidos medios de transporte, metales y minerales y productos restringidos de salud— quedan sujetos a las normas especiales. El numeral no habilita automáticamente todos los productos ni sustituye sus autorizaciones sectoriales.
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
| 4661 | Venta al por mayor de combustibles sólidos, líquidos y gaseosos y productos conexos | Combustibles, si se pretendieran comercializar | El código no aparece citado expresamente en el Anexo Único del Decreto 160; la comercialización de combustibles queda sometida a su normativa sectorial especial. No concluir que está habilitada por el silencio del Anexo ni iniciar operaciones sin confirmar autorización, canal de suministro y licencia aplicables. |
| 4662 | Venta al por mayor de metales y minerales metalíferos | Metales y minerales | Condicionada / autorización sectorial; el numeral 25 remite los metales y minerales a las normas especiales. |
| 4663 | Venta al por mayor de materiales de construcción, artículos de ferretería y equipo y materiales de fontanería y calefacción | Ferretería, materiales de construcción, fontanería y calefacción | Permitida en principio; verificar mercancías controladas y requisitos técnicos. |
| 4669 | Venta al por mayor de desperdicios, desechos, chatarra y otros productos n.c.p. | No es una línea central declarada; podría abarcar mercancías no previstas | Pendiente de delimitación por producto; gestión de desechos peligrosos está restringida por el numeral 23 y la gestión de determinados residuos exige habilitación ambiental (num. 24). |
| 4690 | Venta al por mayor no especializada | Distribución mayorista de mercancías variadas | Permitida en principio para mercancías autorizadas; no neutraliza las restricciones específicas por producto. |

## 3. Comercio minorista

**Criterio adoptado para PymeCore:** se excluyen en general los códigos minoristas de comercios especializados, pero se incorpora expresamente la excepción 4774 (venta al por menor de artículos de segunda mano). Se conservan las modalidades no especializadas (4711 y 4719) y los puestos y mercados (4781, 4782 y 4789). Los códigos 4791 y 4799 se excluyen por decisión del promotor. La exclusión es una decisión de alcance del proyecto, no una declaración de prohibición legal.

| Código | Denominación CNAE del archivo del proyecto | Relación con el proyecto | Lectura del Decreto 160/2026 para MiPyme privada |
|---|---|---|---|
| 4711 | Venta al por menor en comercios no especializados con predominio de la venta de alimentos, bebidas o tabaco | Tienda general con predominio de alimentos, bebidas o tabaco | Permitida en principio; productos de tabaco y bebidas alcohólicas requieren comprobar sus normas específicas. |
| 4719 | Otras actividades de venta al por menor en comercios no especializados | Tienda de surtido amplio sin predominio alimentario | Permitida en principio para productos autorizados. |
| 4781 | Venta al por menor de alimentos, bebidas y tabaco en puestos de venta y mercados | Venta de alimentos, bebidas y tabaco en mercados/puestos | Permitida en principio; comprobar las condiciones específicas para tabaco y bebidas alcohólicas. |
| 4782 | Venta al por menor de productos textiles, prendas de vestir y calzado en puestos de venta y mercados | Ropa y calzado en puestos/mercados | Permitida en principio. |
| 4789 | Venta al por menor de otros productos en puestos de venta y mercados | Otros productos en puestos/mercados | Permitida en principio para productos autorizados. |
| 4774 | Venta al por menor de artículos de segunda mano | Venta minorista de artículos usados; excepción expresa al criterio general de excluir comercios especializados | Incorporada por decisión del promotor; verificar procedencia, trazabilidad y restricciones según el tipo de artículo. |

**Nota sobre tabaco:** la extracción CNAE del proyecto no permitió verificar una clase independiente 4723. No se incorpora ese código a la matriz como código confirmado. La restricción expresa del numeral 26 se refiere a la venta mayorista de tabaco torcido y en rama; no debe ampliarse automáticamente a toda venta minorista de cualquier producto de tabaco sin localizar la norma sectorial aplicable.

## 4. Vehículos, motocicletas, bicicletas y repuestos

| Código | Denominación CNAE del archivo del proyecto | Relación con el proyecto | Lectura del Decreto 160/2026 para MiPyme privada |
|---|---|---|---|
| 4510 | Venta de vehículos automotores | Venta mayorista y minorista de automóviles, camiones y otros vehículos automotores | Condicionada / autorización sectorial: el numeral 25 incluye los medios de transporte entre los productos sujetos a normas especiales. |
| 4520 | Mantenimiento y reparación de vehículos automotores | Mantenimiento y reparación de automóviles y otros vehículos automotores | Requiere Licencia de Operación de Transporte y comprobante para el taller de mantenimiento y reparación de medios de transporte automotor, conforme a la Res. 140/2024; además, requisitos técnicos, ambientales y de seguridad. |
| 4530 | Venta de partes, piezas y accesorios para vehículos automotores | Repuestos, motores, transmisiones, baterías, neumáticos y accesorios de automóviles | Pendiente de delimitación: la clase abarca repuestos de vehículos; comprobar si alguna pieza o mercancía tiene control especial. |
| 4540 | Venta, mantenimiento y reparación de motocicletas y sus partes, piezas y accesorios | Motocicletas, ciclomotores, piezas y mantenimiento/reparación | Condicionada / autorización sectorial para comercialización de motocicletas como medios de transporte; mantenimiento y reparación deben verificarse por separado. |
| 4649 | Venta al por mayor de otros enseres domésticos | La nota de clase incluye bicicletas y sus partes, piezas y accesorios | Permitida en principio para bicicletas y sus partes, conforme a la nota de clase. |
| 4763 | Venta al por menor de equipo de deporte en comercios especializados | La nota de exclusiones del archivo remite aquí la venta minorista de bicicletas y sus partes; se conserva solo como referencia de clasificación, no como actividad seleccionada | **Excluida de la selección de PymeCore** por corresponder a comercio minorista especializado; confirmar la nota de clase en el CNAE oficial definitivo. |

## 5. Transporte de pasajeros y mercancías

| Código | Denominación CNAE del archivo del proyecto | Relación con el proyecto | Lectura del Decreto 160/2026 para MiPyme privada |
|---|---|---|---|
| 4923 | Transporte de carga por carretera | Transporte de mercancías propias o de terceros por carretera | La prestación remunerada de transporte de carga a terceros requiere Licencia de Operación de Transporte conforme al DL 168 y la Res. 140/2024 del MITRANS; delimitar medios, carga, rutas, alcance y modalidad. |

## 6. Almacenamiento, logística, manipulación y distribución

| Código | Denominación CNAE del archivo del proyecto | Relación con el proyecto | Lectura del Decreto 160/2026 para MiPyme privada |
|---|---|---|---|
| 5210 | Almacenamiento y depósito | Almacenes propios, depósitos, cámaras frigoríficas y conservación de mercancías | No aparece expresamente en el Anexo Único; permitido en principio, sujeto a condiciones sanitarias, ambientales, de seguridad y de almacenamiento según mercancía. |
| 5224 | Manipulación de carga | Carga, descarga, estiba y desestiba | Condicionada al tipo de servicio, carga, equipos y recinto. Si constituye servicio auxiliar o conexo del transporte, verificar licencia o consulta al MITRANS; no habilita terminales, puertos ni recintos aduaneros. |
| 5320 | Actividades de mensajería | Recogida, clasificación, transporte y entrega de paquetes; entregas a domicilio | La mensajería rápida y otros servicios postales no básicos requieren licencia operativa conforme al DL 30/2021; el servicio postal universal (5310) está reservado al Operador Designado. |

## 7. Instalación, mantenimiento y reparación técnica

| Código | Denominación CNAE del archivo del proyecto | Relación con el proyecto | Lectura del Decreto 160/2026 para MiPyme privada |
|---|---|---|---|
| 4321 | Instalaciones eléctricas | Instalaciones eléctricas, sistemas, cableado y conexión de equipos | No aparece expresamente en el Anexo Único para la instalación eléctrica ordinaria; permitida en principio, sujeta a certificación y requisitos técnicos. |
| 4322 | Instalaciones de fontanería y aire acondicionado | Instalación, mantenimiento y reparación de climatización, ventilación y aire acondicionado; incluye colectores solares no eléctricos según notas de clase | Condicionada a delimitar trabajos y comprobar habilitación del personal, normas técnicas, seguridad, ambiente, construcción y manejo de refrigerantes o gases cuando corresponda. |
| 4329 | Otras instalaciones de obras de construcción | Otras instalaciones técnicas incorporadas a edificios | Condicionada a identificar los trabajos concretos y verificar normas de construcción, seguridad, certificación, permisos del inmueble y habilitación profesional. |

**Observación sobre la extracción:** en algunas filas del CSV, la columna de código y la columna de agrupación aparecen desalineadas (por ejemplo, códigos 9512 y 9522–9529). La denominación se ha asociado al código de actividad de cuatro dígitos de la columna «CODIGO», no al campo de agrupación. Este punto debe corregirse y cotejarse en la extracción antes de generar un catálogo definitivo.

## 8. Energía solar y sistemas de energía

| Código | Denominación CNAE del archivo del proyecto | Relación con el proyecto | Lectura del Decreto 160/2026 para MiPyme privada |
|---|---|---|---|
| 4659 | Venta al por mayor de otros tipos de maquinaria y equipo | Posible clasificación de inversores, equipos y maquinaria energética | Permitida en principio para la venta de equipos; comprobar clasificación específica de cada producto. |
| 4652 | Venta al por mayor de equipo, partes y piezas electrónicos y de telecomunicaciones | Componentes electrónicos de sistemas energéticos | Permitida en principio para mercancías; no autoriza servicios de telecomunicaciones. |
| 4321 | Instalaciones eléctricas | Instalación y conexión de paneles fotovoltaicos y sistemas eléctricos | Permitida en principio para instalación eléctrica ordinaria, sujeta a requisitos técnicos. |
| 4322 | Instalaciones de fontanería y aire acondicionado | Instalación de colectores solares térmicos no eléctricos, según notas CNAE | Permitida en principio para esa instalación, sujeta a requisitos técnicos. |


## 9. Códigos excluidos por decisión del promotor

En la actualización de 3 de diciembre de 2026, el promotor decidió retirar del catálogo de actividades de PymeCore los siguientes códigos CNAE. No forman parte de la selección empresarial actual; su exclusión responde al alcance elegido y no constituye, por sí sola, una declaración de prohibición legal:

| Código | Actividad retirada del catálogo |
|---|---|
| 4791 | Venta al por menor por correo y por Internet |
| 4799 | Otras actividades de venta al por menor no realizadas en comercios, puestos de venta o mercados |
| 4921 | Transporte urbano y suburbano de pasajeros por vía terrestre |
| 4922 | Otras actividades de transporte de pasajeros por vía terrestre |
| 5221 | Actividades de servicios vinculadas al transporte terrestre |
| 5229 | Otras actividades de apoyo al transporte |
| 3312 | Reparación de maquinaria |
| 3313 | Reparación de equipo electrónico y óptico |
| 3314 | Reparación de equipo eléctrico |
| 3315 | Reparación de equipo de transporte, excepto vehículos automotores |
| 3319 | Reparación de otros tipos de equipo |
| 3320 | Instalación de maquinaria y equipo industriales |
| 9511 | Reparación de ordenadores y equipo periférico |
| 9512 | Reparación de equipo de comunicaciones |
| 9521 | Reparación de aparatos electrónicos de consumo |
| 9522 | Reparación de aparatos de uso doméstico y equipo doméstico y de jardinería |
| 9524 | Reparación de muebles y accesorios domésticos |
| 9529 | Reparación de otros efectos personales y enseres domésticos |
| 3510 | Generación, transmisión y distribución de energía eléctrica |

La exclusión de 3510 no elimina del catálogo la comercialización de equipos solares, inversores, baterías ni las actividades de instalación eléctrica que se mantengan en otras clases CNAE. Del mismo modo, retirar las clases de reparación no elimina automáticamente las actividades de instalación que continúan incluidas en el catálogo, como 4321, 4322 y 4329.

---
## 10. Conclusiones provisionales para la MiPyme

1. La mayor parte de las actividades comerciales ordinarias que se han definido no aparece prohibida de forma general en el Anexo Único del Decreto 160/2026. Se consideran permitidas en principio por el artículo 3.2, sin perjuicio de licencias, requisitos técnicos y controles de mercancías.
2. La MiPyme privada debe distinguirse de los trabajadores por cuenta propia: la limitación general del numeral 25 al comercio mayorista se formula para trabajadores por cuenta propia, no para MiPymes privadas.
3. La venta mayorista de tabaco torcido y en rama sí está expresamente no autorizada a actores económicos no estatales (numeral 26).
4. La comercialización de medios de transporte, metales, minerales, combustibles y otros productos restringidos debe someterse a las normas especiales correspondientes (numeral 25 y disposiciones sectoriales).
5. Los servicios transitarios, agentes de aduanas y de buques y documentos de transporte están expresamente no autorizados a actores económicos no estatales (numeral 32). No debe descartarse automáticamente toda actividad logística de 5229 sin separar las operaciones.
7. El transporte terrestre de pasajeros y carga, el almacenamiento, la manipulación de carga y la mensajería no aparecen expresamente en el Anexo Único revisado; eso no elimina la necesidad de licencias y autorizaciones sectoriales.
8. La selección minorista de PymeCore conserva 4711, 4719, 4781, 4782 y 4789 y añade 4774 como excepción expresa al criterio general de excluir comercios especializados; 4791 y 4799 permanecen excluidos.
9. La venta de equipos solares no equivale a generar y comercializar electricidad. La generación renovable tiene previsión propia en el numeral 21.


## 11. Verificaciones pendientes antes de cerrar el objeto social

- Obtener/cotejar la versión oficial vigente del Clasificador Nacional de Actividades Económicas y corregir la extracción CSV.
- Comprobar en el original de la Gaceta Oficial No. 62/2026 el texto íntegro y la paginación del Decreto 160/2026 y su Anexo Único.
- Revisar las normas sectoriales para comercio de alimentos, bebidas alcohólicas, tabaco, combustibles, vehículos y repuestos.
- Revisar los permisos de transporte de pasajeros y carga, almacenamiento, manipulación de mercancías y mensajería.
- Revisar el Registro Central Comercial y la licencia de cada establecimiento físico o virtual conforme al Decreto 168/2026 y las disposiciones complementarias.
- Revisar las normas técnicas, sanitarias, ambientales, eléctricas, de construcción y de seguridad aplicables a cada servicio de instalación y reparación.

## 12. Fuentes normativas y documentales

- **Decreto-Ley 88/2024, texto anotado y concordado:** Gaceta Oficial Especial No. 12/2026, GOC-2026-496-ES12; leer junto con el Decreto-Ley 133/2026.
- **Decreto-Ley 133/2026:** Gaceta Oficial Ordinaria No. 71/2026, GOC-2026-475-O71; modifica el régimen de constitución y funcionamiento de las MiPymes.
- **Decisión de alcance comercial de PymeCore (3 de diciembre de 2026):** se excluyen en general los códigos minoristas de comercios especializados: 4721, 4722, 4730, 4741, 4742, 4751, 4752, 4753, 4759, 4763, 4771 y 4773; se incorpora expresamente 4774 como excepción. Se conservan 4711, 4719, 4781, 4782 y 4789; 4791 y 4799 quedan excluidos por decisión del promotor. También se excluyen 4921 y 4922; se conserva 4923 para transporte de carga.
- **Decreto 160/2026**, Consejo de Ministros, Gaceta Oficial No. 62 Ordinaria, 28 de julio de 2026, GOC-2026-412-O62; especialmente arts. 3, 4 y 5 y Anexo Único, numerales 21, 23–27, 29, 32 y 33.
- **Decreto 167/2026**, Consejo de Ministros, Gaceta Oficial No. 69 Ordinaria, 28 de agosto de 2026, GOC-2026-467-O69; regulación del comercio interior mayorista y minorista.
- **Decreto 168/2026**, Consejo de Ministros, Gaceta Oficial No. 69 Ordinaria, 28 de agosto de 2026, GOC-2026-468-O69; Registro Central Comercial.
- **Resoluciones 15, 23 y 24/2026 del MINCIN**, Gaceta Oficial No. 69 Ordinaria; flexibilización del comercio mayorista, clasificador de establecimientos comerciales y requisitos técnicos para actividades comerciales.
- Libro CNAE.xlsx del repositorio PymeCore y su extracción preliminar CSV, ambos sujetos a verificación por su carácter de versión de trabajo.

## 13. Registro histórico de ampliaciones y depuración

En una selección preliminar del 3 de diciembre de 2026 se propuso añadir 4642, 4643, 4644, 4645, 4646 y 4647, junto con 4653, 4661 y 4774. El cotejo posterior del archivo CNAE preliminar mostró que 4642–4647 no aparecen como registros de nivel Clase. Por decisión del promotor, esos seis códigos quedaron retirados y no forman parte de la selección vigente. Se conserva el detalle únicamente para trazabilidad en [ALERTA_CODIGOS_4642_4647.md](../clasificaciones/cnae/ALERTA_CODIGOS_4642_4647.md).

De aquella ampliación se mantienen en la selección activa únicamente los códigos que sí constan como clases en el CNAE preliminar y fueron incorporados al catálogo: 4653, 4661 y 4774. Sus condiciones jurídicas y sectoriales se analizan en las secciones correspondientes de esta matriz y del informe jurídico.


## 14. Catálogo empresarial consolidado y conteo corregido

La selección empresarial vigente de PymeCore comprende **29 códigos CNAE** que aparecen como registros de nivel `Clase` en el archivo CNAE preliminar, según la decisión expresa del promotor del 3 de diciembre de 2026:

| Bloque | Códigos seleccionados | Cantidad |
|---|---|---:|
| Comercio al por mayor e intermediación | 4610, 4630, 4641, 4649, 4651, 4652, 4653, 4659, 4661, 4663, 4690 | 11 |
| Comercio al por menor | 4711, 4719, 4774, 4781, 4782, 4789 | 6 |
| Vehículos y motocicletas | 4510, 4520, 4530, 4540 | 4 |
| Transporte terrestre de carga | 4923 | 1 |
| Almacenamiento y logística | 5210, 5224, 5320 | 3 |
| Instalaciones técnicas | 4321, 4322, 4329 | 3 |
| Alquiler de maquinaria y equipos | 7730 | 1 |
| **Total** | **29 códigos únicos** | **29** |

**Alquiler y arrendamiento:** el código **7730 — ALQUILER Y ARRENDAMIENTO DE OTROS TIPOS DE MAQUINARIA, EQUIPO Y BIENES TANGIBLES** se incorpora a la selección. Su ejecución exige definir las familias de equipos, verificar condiciones de seguridad, certificaciones, mantenimiento, seguros y requisitos específicos según el bien. El código **7710 — ALQUILER Y ARRENDAMIENTO DE VEHÍCULOS AUTOMOTORES** permanece fuera de la selección y en reserva jurídica hasta obtener confirmación sectorial escrita.

### Reglas de lectura y reservas

- 4774 es una excepción expresa a la exclusión general de comercios minoristas especializados.
- 4610, 4520 y 7730 se incorporaron a la selección por decisión expresa del promotor; su inclusión no sustituye la validación jurídica ni las licencias correspondientes.
- 7730 se limita al alquiler y arrendamiento de maquinaria, equipo y bienes tangibles; antes de operar deben definirse las familias de equipos y comprobarse las condiciones de seguridad, mantenimiento, certificación y seguros.
- 7710 permanece en reserva jurídica y fuera de la selección activa hasta obtener confirmación sectorial escrita.
- 4653 se selecciona para comercialización de maquinaria, equipos y materiales agropecuarios, no para producción o servicios agropecuarios.
- 4661 se mantiene con reserva y no habilita por sí solo la comercialización de combustibles.
- 4540 comprende venta, mantenimiento y reparación de motocicletas; la prestación de los servicios incluidos en la clase debe comprobarse separadamente.
- 4923 es transporte de carga; 4921 y 4922 están excluidos.
- Las clases generales de reparación retiradas continúan fuera de la selección.
- 3510 permanece excluido; la comercialización e instalación de equipos solares no equivale a generación o distribución de electricidad.
- 4642–4647 están retirados del catálogo activo y solo aparecen en el registro histórico de la depuración.

**Control de consistencia:** este apartado resume la selección empresarial vigente. Las tablas analíticas anteriores pueden contener códigos de referencia o excluidos para explicar la clasificación y el marco jurídico; su mera aparición no los convierte en actividades seleccionadas. Las denominaciones se basan en el CNAE preliminar del repositorio y requieren cotejo con la nomenclatura oficial vigente.


## 15. Actualización jurídica transversal: régimen comercial de 2026

La evaluación de las actividades comerciales debe complementarse con las normas publicadas en la Gaceta Ordinaria 69/2026:

- **Decreto 167/2026, GOC-2026-467-O69:** regula el comercio interior mayorista y minorista. Se aplica a personas naturales y jurídicas (art. 2); exige que el comercio sea ejercido por comercializadores debidamente autorizados (art. 6), que se cumpla el clasificador de establecimientos (art. 9) y establece obligaciones de protección al consumidor, garantías, información, calidad, quejas y controles (art. 16).
- **Decreto 168/2026, GOC-2026-468-O69:** actualiza la organización y funcionamiento del Registro Central Comercial. La inclusión de una actividad en el objeto social no sustituye la inscripción/licencia comercial del establecimiento o espacio comercial correspondiente.
- **Resolución 15/2026 MINCIN, GOC-2026-470-O69:** deroga expresamente las Resoluciones 56/2024 y 18/2025. No deben citarse como régimen vigente de comercio mayorista.
- **Resolución 23/2026 MINCIN, GOC-2026-471-O69:** aprueba el clasificador de establecimientos comerciales; la tipología del establecimiento debe determinarse por la actividad y los grupos de productos, no solo por el código CNAE.
- **Resolución 24/2026 MINCIN, GOC-2026-472-O69:** exige canales de pago electrónico, permisos y licencias, correspondencia con el objeto social, identificador visual (con excepción para determinados puntos de venta), instrumentos de medición certificados y condiciones para comprobar bienes. Para comercio mayorista exige almacén propio o contratado categorizado al menos con primer nivel tecnológico. Para comercio minorista establece requisitos adicionales de información al consumidor y manipulación de gases refrigerantes cuando corresponda.

**Efecto práctico:** todas las actividades comerciales 4630, 4641, 4649, 4651, 4652, 4653, 4661, 4663, 4690, 4711, 4719, 4774, 4781, 4782 y 4789 deben evaluarse también bajo el régimen de licencia comercial, establecimiento y requisitos técnicos. El Decreto 160 no sustituye este régimen.

## 16. Advertencia reforzada sobre vehículos y motocicletas

La evaluación anterior de 4510 y 4540 como actividades condicionadas por normas especiales debe considerarse reforzada por el marco específico de vehículos publicado en la Gaceta Ordinaria 65/2026:

- Decreto 163/2026, sobre transmisión de propiedad, comercialización e importación de vehículos de motor, remolques y semirremolques.
- Resolución 104/2026 del MINCEX, sobre entidades autorizadas para importar y comercializar vehículos y componentes.
- Resolución 17/2026 del MINCIN, que identifica entidades autorizadas para comercializar vehículos y determinados componentes; asigna también la comercialización de ciclomotores, motocicletas y triciclos a entidades expresamente identificadas.
- Resolución 52/2026 del MITRANS, sobre regulaciones complementarias de comercialización, importación, fabricación, ensamblaje y desarme.

Por ello, **4510 y 4540 no deben considerarse actividades abiertas a cualquier MiPyme por la sola inclusión en el CNAE o en el objeto social**. Mantenerlas en el historial de selección, pero bloquear su incorporación al plan operativo hasta acreditar autorización sectorial expresa o una modalidad contractual legalmente habilitada. Para 4530, clasificar los repuestos por producto y distinguir piezas ordinarias de motores, bloques, carrocerías, cabinas, chasis, cuadros de motocicletas y otros componentes regulados.

## 17. Estado de la validación sectorial

El detalle consolidado y vigente de los 29 códigos, con su clasificación preliminar y las consultas necesarias, se desarrolla en [Revisión jurídica individual de las 29 actividades seleccionadas](../clasificaciones/cnae/REVISION_JURIDICA_29_ACTIVIDADES_PYMECORE.md). El [Informe de validación jurídica preliminar del catálogo CNAE](../clasificaciones/cnae/INFORME_VALIDACION_JURIDICA_CATALOGO_CNAE.md) se conserva como antecedente de la primera revisión.

Esta matriz continúa siendo una herramienta de cribado. No es una licencia, autorización sectorial ni dictamen jurídico. El estado «permitida en principio» significa únicamente que no se ha identificado una prohibición literal aplicable en el Anexo del Decreto 160; no exime de los requisitos comerciales, técnicos, sanitarios, de transporte, ambientales, aduaneros o de otra naturaleza.


## 18. Resultado de revisión sectorial complementaria

El detalle de requisitos de transporte, logística, mensajería e instalaciones está en [REVISION_SECTORIAL_LOGISTICA_TRANSPORTE_INSTALACIONES.md](../clasificaciones/cnae/REVISION_SECTORIAL_LOGISTICA_TRANSPORTE_INSTALACIONES.md).

| Código | Resultado de revisión complementaria |
|---|---|
| 4923 | Transporte remunerado de carga a terceros sujeto a Licencia de Operación de Transporte (DL 168 y Res. 140/2024); agencias de carga autorizadas y contrato territorial cuando corresponda. |
| 5210 | Almacén propio o contratado para comercio mayorista categorizado al menos con primer nivel tecnológico (Res. 24/2026); depósito a terceros y depósitos especiales requieren análisis separado. |
| 5224 | Manipulación ordinaria condicionada por carga, equipos, seguridad y recinto; no habilita operaciones portuarias/aeroportuarias o aduaneras especiales. |
| 5320 | La mensajería rápida y los envíos postales no básicos requieren licencia operativa conforme al DL 30/2021; el servicio postal universal (5310) está reservado al Operador Designado. |
| 4321 | Candidata condicionada a alcance técnico, calificación, normas eléctricas, permisos y pruebas. |
| 4322 | Candidata condicionada a requisitos de climatización, refrigerantes, seguridad y normas técnicas. |
| 4329 | Condicionada a delimitar cada instalación concreta y confirmar requisitos de construcción, seguridad, certificación y permisos del inmueble. |
| 4510, 4540 | Bloqueadas para operación comercial ordinaria de MiPyme sin autorización expresa; régimen nominal de comercializadoras bajo Decreto 163/2026 y Res. 104/2026 y 17/2026. |
| 4530 | El art. 27.1 del Decreto 163/2026 exige autorización MINCEX/MINCIN para importación y comercialización de partes/piezas automotoras comprendidas. Delimitar accesorios ajenos a ese alcance. |

| 4520 | La reparación y mantenimiento de medios de transporte requiere Licencia de Operación de Transporte y comprobante para el taller, según Res. 140/2024. |
| 4610 | Intermediación comercial comprendida en el Decreto 167/2026; requiere delimitar contratos y tramitar licencia comercial correspondiente, sin invadir servicios transitarios, aduaneros o de agentes de buques. |
| 4661 | Pendiente de criterio escrito del organismo sectorial: el silencio del Anexo del Decreto 160/2026 no habilita la comercialización de combustibles. |
| 7730 | Permitida en principio para maquinaria y bienes tangibles no reservados; definir equipos y requisitos de seguridad, inspección, mantenimiento y seguro. Excluir vehículos de transporte (7710). |

La Gaceta 65/2026 se registra en docs/01-marco-juridico/gacetas-oficiales/2026/GOC_2026_O65_FICHA.md. El PDF oficial original no está aún archivado en el repositorio.
