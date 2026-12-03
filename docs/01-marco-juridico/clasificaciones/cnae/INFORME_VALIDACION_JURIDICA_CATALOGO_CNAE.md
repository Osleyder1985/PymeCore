# Informe de validación jurídica preliminar del catálogo CNAE

- **Proyecto:** PymeCore
- **Fecha de revisión:** 3 de diciembre de 2026
- **Estado:** revisión jurídica preliminar; no constituye dictamen ni autorización administrativa.
- **Universo examinado originalmente:** 26 códigos de clase presentes en el CSV CNAE preliminar del repositorio. **Este informe es antecedente**; la selección empresarial fue ampliada a 29 códigos el 3 de diciembre de 2026.
- **Códigos retirados del catálogo activo:** 4642, 4643, 4644, 4645, 4646 y 4647, por no aparecer como registros de nivel Clase en el CNAE preliminar consultado.
- **Norma marco:** Decreto 160/2026, GOC-2026-412-O62, y marco comercial actualizado por Decreto 167/2026 y Decreto 168/2026, ambos publicados en GOC-2026-467-O69 y GOC-2026-468-O69, respectivamente.

> **Regla fundamental:** que un código aparezca en el CNAE preliminar o que una actividad no esté expresamente mencionada en el Anexo del Decreto 160/2026 no significa que exista licencia para ejercerla. El artículo 3 del Decreto 160 mantiene la exigencia de permisos, licencias, certificaciones y límites sectoriales; su artículo 5 ordena interpretar literalmente el Anexo y da prevalencia a la descripción de la actividad sobre el código CNAE.

**Actualización de alcance:** para el estado jurídico individual de los 29 códigos actualmente seleccionados, prevalece el documento [Revisión jurídica individual de las 29 actividades seleccionadas](REVISION_JURIDICA_29_ACTIVIDADES_PYMECORE.md), que amplía y precisa este análisis. Este informe se conserva como antecedente documental de la primera revisión.

## 1. Marco jurídico transversal para el catálogo comercial

### 1.1. Decreto 160/2026: admisibilidad de la actividad

Para cada operación debe leerse la descripción concreta del Anexo Único, no solo el número CNAE. La matriz existente identifica las restricciones expresas conocidas, entre ellas:

- Numeral 25: el comercio mayorista de los productos autorizados en la sección F no está autorizado a trabajadores por cuenta propia. Esta limitación no se extiende automáticamente a las MiPymes privadas. El mismo numeral remite determinados productos —incluidos medios de transporte, metales y minerales y productos restringidos de salud— a sus regulaciones especiales.
- Numeral 26: la venta mayorista de tabaco torcido y en rama no está autorizada a actores económicos no estatales.
- Numeral 21: diferencia la generación con fuentes renovables y su comercialización de la gestión de la red nacional y otras operaciones energéticas restringidas.
- Numerales 32, 39 y 40: contienen restricciones para actividades específicas de apoyo al transporte y telecomunicaciones; no deben extenderse por analogía a la simple venta de equipos o a la mensajería.

La admisibilidad bajo el Decreto 160 es solo una primera capa. Debe comprobarse además la normativa sectorial.

### 1.2. Decreto 167/2026: comercio interior

El Decreto 167 se aplica a personas naturales y jurídicas que realizan comercio interior (art. 2). Define la actividad comercial incluyendo compra, venta, distribución e intermediación habitual con ánimo de lucro. Dispone que el comercio se ejerce por comercializadores debidamente autorizados (art. 6), que deben cumplir el clasificador de establecimientos (art. 9) y las obligaciones de protección al consumidor, garantías, información, calidad, quejas y controles (arts. 7 y 16).

El Decreto distingue el comercio mayorista (art. 17) del minorista (art. 22). El mayorista abastece a personas naturales, jurídicas y entidades para aprovisionamiento, transformación o reventa; el minorista se dirige al consumidor final sin reventa ni transformación destinada al mercado.

### 1.3. Resolución 15/2026 del MINCIN: comercio mayorista

La Resolución 15/2026 derogó las Resoluciones 56/2024 y 18/2025. Por tanto, no deben seguirse usando estas dos disposiciones derogadas como si fueran el régimen vigente de autorización mayorista. La derogación no elimina la necesidad de licencia comercial ni las restricciones del Decreto 160, los requisitos técnicos o las normas especiales de productos.

### 1.4. Decreto 168/2026 y Registro Central Comercial

El Decreto 168/2026 actualiza la organización y funcionamiento del Registro Central Comercial. Para PymeCore, la consecuencia operativa es que no basta con incluir la actividad en el objeto social: se debe tramitar la inscripción/licencia comercial del establecimiento o espacio comercial que corresponda, incluyendo los espacios virtuales cuando sean establecimientos comerciales conforme a la definición aplicable. La licencia y el asiento registral deben corresponder con las actividades realmente ejercidas.

### 1.5. Resoluciones 23 y 24/2026 del MINCIN

La Resolución 23/2026 aprueba el clasificador actualizado de establecimientos comerciales. La tipología se determina por la actividad, los grupos de productos, la calidad y el confort; el código CNAE no sustituye esa clasificación.

La Resolución 24/2026 establece requisitos generales para comercio mayorista y minorista:
- canales de pago electrónico accesibles a consumidores y clientes;
- permisos y licencias que exija la legislación;
- correspondencia de la actividad con el objeto social;
- identificador visual del establecimiento, con la excepción prevista para puntos de venta que no constituyan establecimientos;
- instrumentos de medición certificados cuando corresponda;
- condiciones para comprobar equipos y bienes antes de su comercialización.

Además:
- el almacén propio o contratado usado para comercio mayorista debe estar previamente categorizado, al menos con el primer nivel tecnológico;
- el comercio minorista debe informar productos, precios y unidades de medida; cumplir las condiciones de manipulación de gases refrigerantes cuando preste servicios de refrigeración y clima; y mantener limpios y desinfectados los utensilios y materiales que entren en contacto con consumidores;
- la licencia puede ser objeto de comprobación posterior y revocación si no se cumplen los requisitos declarados.

## 2. Evaluación por códigos presentes en la extracción

Los estados siguientes califican el riesgo jurídico y la necesidad de validación adicional, no sustituyen una resolución individual de la autoridad.

| Código | Actividad de referencia en el CSV preliminar | Evaluación para MiPyme privada | Condición o comprobación previa |
|---|---|---|---|
| 4630 | Comercio mayorista de alimentos, bebidas y tabaco | **Admisible en principio, con restricciones por producto** | Licencia mayorista y almacén categorizado; requisitos sanitarios y de conservación por alimentos; verificar régimen de bebidas alcohólicas y productos de tabaco. No comercializar al por mayor tabaco torcido ni en rama por la restricción expresa del numeral 26 del Anexo del Decreto 160. |
| 4641 | Comercio mayorista de textiles, prendas de vestir y calzado | **Admisible en principio** | Licencia comercial mayorista, almacén categorizado, trazabilidad y cumplimiento de reglas de etiquetado, calidad y protección al consumidor. La denominación debe cotejarse con el nomenclador oficial ONEI. |
| 4649 | Comercio mayorista de otros enseres domésticos | **Admisible en principio, con delimitación por mercancía** | Revisar por separado productos farmacéuticos/medicinales, productos de salud, bicicletas y sus partes, equipos eléctricos y demás bienes sometidos a controles específicos. La clase amplia no habilita todos los productos de forma automática. |
| 4651 | Comercio mayorista de ordenadores, equipo periférico y programas informáticos | **Admisible en principio** | La venta de hardware y software no autoriza prestar servicios de telecomunicaciones, explotar redes ni realizar actividades reservadas. Verificar controles de importación, homologación o seguridad aplicables al producto. |
| 4652 | Comercio mayorista de equipo, partes y piezas electrónicos y de telecomunicaciones | **Admisible en principio para la venta de mercancías; servicios restringidos aparte** | Separar venta de terminales, equipos y componentes de la explotación de redes o prestación de servicios de telecomunicaciones. Verificar homologación, importación y requisitos técnicos del equipo. |
| 4653 | Comercio mayorista de maquinaria, equipo y materiales agropecuarios | **Admisible en principio para comercialización** | No incorpora producción agropecuaria ni prestación de servicios agropecuarios. Comprobar controles de importación, registro, seguridad o uso de cada tipo de maquinaria, insumo o producto. |
| 4659 | Comercio mayorista de otros tipos de maquinaria y equipo | **Admisible en principio, con separación de actividades energéticas** | La venta de inversores, baterías, equipos eléctricos o solares no equivale a generar, transmitir, distribuir o comercializar electricidad. Comprobar normas técnicas y de seguridad de los equipos. |
| 4661 | Comercio mayorista de combustibles sólidos, líquidos y gaseosos y productos conexos | **Riesgo alto; no habilitar operativamente** | El silencio del Anexo del Decreto 160 no constituye autorización. Antes de incluirlo como actividad operativa deben identificarse norma sectorial, entidad suministradora, productos permitidos, régimen de almacenamiento, seguridad, transporte y licencia expresa. |
| 4663 | Comercio mayorista de materiales de construcción, ferretería, fontanería y calefacción | **Admisible en principio, con reservas por producto** | Licencia mayorista y almacén categorizado. Comprobar materiales controlados, productos químicos, equipos de presión, instrumentos de medición y normas técnicas. |
| 4690 | Comercio mayorista no especializado | **Admisible en principio para mercancías autorizadas** | Es una clase de surtido amplio, no una autorización universal. Cada mercancía conserva sus restricciones y licencias; no usarla para eludir limitaciones específicas de otros códigos. |
| 4711 | Comercio minorista no especializado con predominio de alimentos, bebidas o tabaco | **Admisible en principio, con controles por producto** | Licencia minorista, clasificación del establecimiento, canales de pago electrónico e información al consumidor; requisitos sanitarios y de conservación; verificar alcohol y tabaco por separado. |
| 4719 | Otras actividades minoristas en comercios no especializados | **Admisible en principio para productos autorizados** | Licencia minorista, clasificación del establecimiento, requisitos técnicos y protección al consumidor. El surtido amplio no permite vender mercancías restringidas. |
| 4774 | Comercio minorista de artículos de segunda mano | **Admisible en principio, sujeto a procedencia y tipo de artículo** | Documentar origen lícito, titularidad y trazabilidad. Excluir bienes robados, falsificados, regulados o cuya comercialización esté prohibida. Mantener registro de entradas y salidas y comprobantes de compra. |
| 4781 | Comercio minorista de alimentos, bebidas y tabaco en puestos y mercados | **Admisible en principio, con controles por producto y punto de venta** | Licencia y autorización del mercado/puesto; requisitos sanitarios, conservación y manipulación; verificar alcohol y tabaco. No extender la prohibición mayorista del numeral 26 a toda venta minorista sin norma específica. |
| 4782 | Comercio minorista de textiles, prendas de vestir y calzado en puestos y mercados | **Admisible en principio** | Autorización del punto de venta y cumplimiento de requisitos de información, precios, calidad y protección al consumidor. |
| 4789 | Comercio minorista de otros productos en puestos y mercados | **Admisible en principio para productos autorizados** | La amplitud de la clase no elimina restricciones del producto. Verificar autorización del mercado o punto, trazabilidad y permisos sectoriales. |
| 4510 | Comercio de vehículos automotores | **No tratar como actividad abierta a cualquier MiPyme; autorización específica** | Decreto 163/2026 y Resolución 17/2026 MINCIN establecen un régimen especial y enumeran entidades autorizadas para comercializar vehículos y determinados componentes. La licencia comercial es necesaria, pero no sustituye la inclusión/autorización sectorial. La MiPyme no debe planificar venta de vehículos por el solo hecho de incluir 4510. |
| 4530 | Comercio de partes, piezas y accesorios de vehículos automotores | **Pendiente de delimitación por producto y canal** | Separar repuestos ordinarios de motores, bloques, carrocerías, chasis, cuadros y otros componentes sujetos al régimen especial de vehículos. Revisar Decreto 163/2026, Resoluciones 104/2026 del MINCEX, 17/2026 del MINCIN y 52/2026 del MITRANS, además de las normas específicas de cada pieza. |
| 4540 | Comercio, mantenimiento y reparación de motocicletas y sus partes | **Comercialización de motos sometida a autorización específica; servicios por validar aparte** | La Resolución 17/2026 asigna la comercialización de ciclomotores, motocicletas y triciclos a entidades expresamente identificadas. No considerar habilitada a la MiPyme por el código. Delimitar por separado repuestos, mantenimiento y reparación; comprobar requisitos técnicos, de seguridad y licencia. |
| 4923 | Transporte de carga por carretera | **Admisible en principio bajo el Decreto 160; habilitación de transporte pendiente** | Diferenciar transporte de mercancías propias de prestación remunerada a terceros. Antes de operar como transportista, verificar licencia de operación de transporte, habilitación del operador, vehículos, conductores, seguros, inspección técnica, tipo de carga y rutas. |
| 5210 | Almacenamiento y depósito | **Admisible en principio para almacenes comerciales ordinarios; modalidades especiales pendientes** | Para comercio mayorista, almacén propio o contratado categorizado al menos con primer nivel tecnológico (Res. 24/2026). Distinguir almacén propio, depósito de mercancías de terceros, depósito aduanero, almacén fiscal, sustancias peligrosas y cámaras de alimentos; cada modalidad puede requerir autorizaciones adicionales. |
| 5224 | Manipulación de carga | **Admisible en principio; condicionada por lugar y mercancía** | Cumplir seguridad y salud en el trabajo, equipos de izaje, capacitación y reglas del recinto. No asumir que habilita servicios portuarios, aeroportuarios, ferroviarios o aduanales reservados. |
| 5320 | Actividades de mensajería | **Admisible en principio; delimitar frente al servicio postal** | El servicio de mensajería no debe confundirse con el servicio postal universal. Verificar alcance de la actividad, transporte de objetos, tratamiento de correspondencia, protección de datos, responsabilidad y eventuales habilitaciones sectoriales. |
| 4321 | Instalaciones eléctricas | **Admisible en principio para instalaciones ordinarias; requisitos técnicos pendientes** | Comprobar habilitación del personal, normas de instalaciones, seguridad eléctrica, puesta a tierra, certificación y autorizaciones de obra. La instalación de sistemas fotovoltaicos no autoriza a operar generación o venta de electricidad por sí sola. |
| 4322 | Fontanería, aire acondicionado y actividades conexas | **Admisible en principio; requisitos técnicos específicos** | Para refrigeración y clima, la Res. 24/2026 exige medios de manipulación de gases refrigerantes en el comercio minorista cuando se presten esos servicios. Verificar habilitación técnica, manejo de refrigerantes, seguridad y normas de construcción. |
| 4329 | Otras instalaciones de obras de construcción | **Pendiente de delimitar por servicio concreto** | La clase es residual y amplia. Describir exactamente cada instalación, comprobar si forma parte de una obra sujeta a licencia, si requiere proyecto o certificación y si invade actividades restringidas o reservadas. |

## 3. Hallazgos jurídicos que modifican la evaluación anterior

### 3.1. Comercio mayorista: las normas anteriores fueron derogadas

No debe mantenerse como requisito vigente la Resolución 56/2024 ni su prórroga/modificación por Resolución 18/2025: ambas fueron derogadas expresamente por la Resolución 15/2026 del MINCIN. La operación mayorista debe estructurarse con el Decreto 167/2026, Decreto 168/2026, Resolución 15/2026, Resolución 24/2026 y las reglas sectoriales de cada producto.

### 3.2. Licencia comercial y almacén mayorista

Para las líneas de comercio mayorista del catálogo, la planificación debe prever:
1. Actividad y alcance correctamente incluidos en el objeto social.
2. Licencia/inscripción en el Registro Central Comercial para el establecimiento correspondiente.
3. Almacén propio o contratado categorizado al menos con el primer nivel tecnológico.
4. Canales de pago electrónico.
5. Permisos sectoriales de los productos.
6. Identificación del establecimiento, instrumentos de medición certificados y medios para comprobar bienes, cuando corresponda.
7. Sistema de trazabilidad, inventario, garantías y atención al consumidor.

La licencia comercial no debe confundirse con la aprobación del proyecto empresarial ni con la facultad de importar directamente.

### 3.3. Vehículos y motocicletas: riesgo de incompatibilidad con el modelo general

Los códigos 4510 y 4540 no deben presentarse como líneas ordinarias abiertas. El Decreto 163/2026, la Resolución 17/2026 del MINCIN y las disposiciones complementarias del MINCEX y MITRANS configuran un régimen especial de comercialización e importación, con entidades expresamente autorizadas. La Resolución 17/2026 enumera las personas jurídicas habilitadas para comercializar vehículos y determinados componentes y asigna la comercialización de ciclomotores y motocicletas a entidades concretas.

**Recomendación documental:** mantener 4510 y 4540 en el historial de selección del promotor, pero marcarlos como actividades no incorporables al plan operativo de PymeCore mientras no exista autorización sectorial expresa o un canal contractual legalmente habilitado que permita a la MiPyme participar sin asumir una comercialización reservada.

### 3.4. Venta de repuestos de vehículos

No se debe aplicar automáticamente a todos los repuestos la misma conclusión que a la venta de vehículos completos. Se requiere clasificar cada pieza: repuesto ordinario, motor, bloque, carrocería, cabina, chasis, cuadro de motocicleta, batería, neumático u otro componente. El Decreto 163/2026 y las resoluciones 104/2026, 17/2026 y 52/2026 deben revisarse producto por producto. Hasta esa comprobación, 4530 queda en estado pendiente de delimitación.

### 3.5. Transporte, almacenamiento y mensajería

La ausencia de una prohibición literal en el Anexo del Decreto 160 no elimina la necesidad de habilitaciones de transporte, condiciones técnicas de vehículos y almacenes, seguridad laboral, permisos de mercancías especiales o autorizaciones aduaneras. Debe diferenciarse:
- traslado de mercancía propia como actividad auxiliar;
- transporte comercial remunerado de carga ajena;
- almacenamiento de inventario propio;
- almacenamiento comercial de mercancías de terceros;
- depósito aduanero o fiscal;
- mensajería ordinaria;
- servicio postal universal o actividad reservada.

## 4. Conclusión de control para el proyecto

El catálogo de 26 clases presentes en la extracción puede mantenerse como **catálogo candidato de planificación**, pero no como catálogo autorizado. La prioridad de trabajo queda así:

- **Prioridad 1 — validar antes de redactar el objeto social definitivo:** 4630, 4641, 4649, 4651, 4652, 4653, 4659, 4663, 4690, 4711, 4719, 4774, 4781, 4782 y 4789. Deben definirse productos y establecimientos, obtener licencia comercial y revisar permisos sectoriales.
- **Prioridad 2 — mantener bloqueados hasta resolver autorización o alcance:** 4661 (combustibles), 4510 (vehículos), 4540 (motocicletas), 4530 (componentes), 4923 (transporte remunerado), 5210 (depósitos especiales), 5224 (manipulación en recintos especiales), 5320 (delimitación postal) y 4321/4322/4329 (habilitaciones técnicas y construcción).
- **Códigos retirados:** 4642–4647 no forman parte del catálogo activo de PymeCore. Su retiro se documenta en `ALERTA_CODIGOS_4642_4647.md`.

El promotor debe decidir después qué actividades desea mantener realmente, una vez conocidas las restricciones y costes de habilitación. No conviene incluir una lista extensa en el objeto social si no existe una ruta legal y operativa para cada actividad.

## 5. Fuentes normativas que deben conservarse y cotejarse

### Normas generales y comerciales
- Decreto 160/2026, GOC-2026-412-O62: `docs/01-marco-juridico/gacetas-oficiales/2026/goc-2026-o62.pdf`.
- Decreto 167/2026, GOC-2026-467-O69: `docs/01-marco-juridico/gacetas-oficiales/2026/goc-2026-o69_0.pdf`.
- Decreto 168/2026, GOC-2026-468-O69: misma edición Gaceta 69.
- Resolución 15/2026 MINCIN, GOC-2026-470-O69: misma edición Gaceta 69.
- Resolución 23/2026 MINCIN, GOC-2026-471-O69: misma edición Gaceta 69.
- Resolución 24/2026 MINCIN, GOC-2026-472-O69: misma edición Gaceta 69.
- Resolución 25/2026 MINCIN, GOC-2026-473-O69: misma edición Gaceta 69.

### Vehículos y motocicletas
- Decreto 163/2026, GOC-2026-428-O65: Gaceta Ordinaria 65/2026, archivo por incorporar o localizar en el repositorio.
- Resolución 104/2026 MINCEX, GOC-2026-427-O65: Gaceta Ordinaria 65/2026, archivo por incorporar o localizar.
- Resolución 17/2026 MINCIN, GOC-2026-428-O65: Gaceta Ordinaria 65/2026, archivo por incorporar o localizar.
- Resolución 52/2026 MITRANS: Gaceta Ordinaria 65/2026, archivo por incorporar o localizar.

### CNAE
- `docs/01-marco-juridico/clasificaciones/cnae/CNAE.xlsx` (versión preliminar de trabajo).
- `docs/13-extraccion-documental/cnae-extraido/CNAE PRELIMINAR.csv`.
- `docs/01-marco-juridico/clasificaciones/cnae/ALERTA_CODIGOS_4642_4647.md`.

**Nota de fuentes:** la identificación de artículos y el análisis se han apoyado en los textos de lectura localizados de las normas y en los PDF de Gaceta conservados en el repositorio. Antes de una decisión operativa, cotejar el artículo y sus disposiciones finales directamente en el PDF oficial, confirmar vigencia y consultar al organismo rector. La revisión sectorial de transporte, sanidad, combustibles, telecomunicaciones, almacenamiento especial y habilitaciones técnicas continúa abierta.


## 6. Revisión sectorial complementaria y corrección de alcance

La revisión específica de transporte, logística, mensajería e instalaciones está desarrollada en [Revisión sectorial complementaria](REVISION_SECTORIAL_LOGISTICA_TRANSPORTE_INSTALACIONES.md). Sus conclusiones principales son:

- **4923:** el transporte remunerado de carga a terceros requiere Licencia de Operación de Transporte conforme al Decreto-Ley 168 y su Reglamento (Resolución 140/2024). El art. 14 del Reglamento establece el canal de agencias de carga autorizadas y contrato de operación territorial cuando corresponda. Diferenciarlo del transporte propio auxiliar.
- **5210:** para comercio mayorista, el almacén propio o contratado debe estar categorizado al menos con primer nivel tecnológico (Resolución 24/2026, Resuelvo Sexto). Diferenciar inventario propio, depósito a terceros y depósitos aduaneros/fiscales o de mercancías especiales.
- **5224:** delimitar manipulación ordinaria de carga frente a operaciones en puertos, aeropuertos, terminales o recintos especiales; revisar equipos, capacitación, seguridad y permisos del administrador del recinto.
- **5320:** diferenciar reparto local/entrega a domicilio de la prestación de servicios postales no básicos o mensajería rápida. El Decreto-Ley 30/2021 regula licencia de operación postal para operadores de servicios no básicos y agentes transitarios que presten esos servicios (arts. 9–11).
- **4321, 4322 y 4329:** se mantienen como candidatas condicionadas a definición de los servicios, competencia técnica, permisos de obra, normas eléctricas/construcción y requisitos ambientales o de refrigerantes. 4329 no debe describirse como autorización genérica residual.

### Corrección jurídica importante sobre el código 4530

El art. 27.1 del Decreto 163/2026 establece que la importación y comercialización de motores, bloques, carrocerías, cabinas, chasis, cuadros de motos y las partes y piezas de vehículos comprendidas en su alcance se realiza solo por personas jurídicas autorizadas por MINCEX y MINCIN, así como por modalidades de inversión extranjera cuyo objeto aprobado lo prevea. Por tanto, **4530 no es simplemente una actividad pendiente de clasificar por tipo de repuesto**: los componentes incluidos en el art. 27 quedan sujetos a autorización expresa. Para accesorios o productos que no sean partes/piezas integrantes del vehículo, debe comprobarse la definición aplicable antes de extender la restricción.

### Precisión sobre 4510 y 4540

El Decreto 163/2026 y las Resoluciones 104/2026 y 17/2026 establecen autorizaciones nominales para importación y comercialización. El art. 7.1 del Decreto 163 se refiere a comercializadoras estatales o con participación estatal autorizadas y a modalidades de inversión extranjera que lo prevean en su objeto aprobado. La Resolución 17 identifica las entidades comercializadoras autorizadas y exige Licencia Comercial del Registro Central Comercial. Una MiPyme privada ordinaria no debe incluir la compraventa comercial de vehículos o motocicletas en su plan operativo sin acreditar que encaja en una autorización expresa o modalidad legalmente habilitada.

La Gaceta 65/2026 está registrada en [su ficha documental](../../gacetas-oficiales/2026/GOC_2026_O65_FICHA.md); el PDF oficial original todavía está pendiente de incorporarse al repositorio. El análisis consultó una reproducción de lectura de tercero, que no sustituye el original oficial.
