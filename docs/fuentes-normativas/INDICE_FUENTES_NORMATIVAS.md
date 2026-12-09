# Biblioteca de fuentes normativas — PymeCore

## Propósito y regla de uso

Esta biblioteca conserva las fuentes normativas utilizadas en el análisis jurídico de PymeCore. Se priorizan los ejemplares auténticos descargados de la Gaceta Oficial de la República de Cuba.

**Arquitectura de almacenamiento:** los PDF originales se adjuntarán a un comentario del Issue #13 mediante la función oficial de adjuntar archivos de GitHub. GitHub alojará cada binario y generará una URL `github.com/user-attachments/...`; este índice versionado contendrá los enlaces y los metadatos. Así se evita incorporar binarios al historial Git y se mantiene una ubicación documental central. Los adjuntos de un repositorio público son accesibles públicamente; no deben subirse documentos con datos privados.

**Regla de integridad:** los PDF originales no se modifican. Cada ejemplar incorporado debe registrarse con su identificación oficial, fecha, tamaño y hash SHA-256. Una ficha en este índice no significa que el PDF binario esté ya almacenado: el estado y el enlace de cada ejemplar se indican expresamente. Tras adjuntarlo a GitHub, se descargará de nuevo y se comprobará su SHA-256 frente al original.

**Regla de interpretación:** cuando exista texto original y texto anotado/concordado, se conservarán ambos y se distinguirá su función. El texto anotado/concordado sirve como referencia de lectura sistemática; las disposiciones modificativas y la publicación original se mantienen como fuentes independientes para trazabilidad.

## Inventario

### Gaceta Oficial de 2026

| Campo | Registro |
|---|---|
| Publicación | Gaceta Oficial de la República de Cuba |
| Edición | Especial |
| Número | 12 |
| Fecha | 7 de septiembre de 2026 |
| Identificador de la disposición principal | GOC-2026-496-ES12 |
| Contenido relevante | Decreto-Ley 88/2024, «Sobre las micro, pequeñas y medianas empresas y empresas privadas con más de cien (100) trabajadores» (anotada y concordada); también incluye los decretos-leyes 89/2024 y 90/2024 anotados y concordados |
| Archivo previsto | `gaceta-oficial/2026/GOC-2026-ES12.pdf` |
| Archivo recibido | `goc-2026-es12(1).pdf` |
| Tamaño | 451 KiB aprox. (461,810 bytes) |
| SHA-256 | `9419e6b11012c44cf9add2b6161b3b152b04c828977dfce4406e45e6111805cd` |
| Estado | Adjunto registrado y descargado en la ejecución #48130171476; metadatos y SHA-256 constan en el manifiesto técnico |
| Páginas | 57 |

| Campo | Registro |
|---|---|
| Publicación | Gaceta Oficial de la República de Cuba |
| Edición | Ordinaria |
| Número | 71 |
| Fecha | 2 de septiembre de 2026 |
| Identificador | GOC-2026-475-O71 |
| Contenido relevante | Decreto-Ley 133/2026, modificativo de los decretos-leyes 88, 89 y 90; la misma edición incluye, entre otras disposiciones, la Resolución 98/2026 del BCC y la Resolución 2/2026 del INAE |
| Archivo previsto | `gaceta-oficial/2026/GOC-2026-O71.pdf` |
| Archivo recibido | `goc-2026-o71_0.pdf` |
| Tamaño | 390 KiB (399,360 bytes) |
| SHA-256 | `d6172a4efc7f8ed4d5ca029a832bc8f977e55fe302cc640728fcd40c7456fe4c` |
| Estado | Adjunto registrado y descargado en la ejecución #48130171476; metadatos y SHA-256 constan en el manifiesto técnico |
| Páginas | 34 |

### Gaceta Oficial de 2024

| Campo | Registro |
|---|---|
| Publicación | Gaceta Oficial de la República de Cuba |
| Edición | Ordinaria |
| Número | 78 |
| Fecha | 19 de agosto de 2024 |
| Identificador principal de interés | GOC-2024-440-O78 |
| Contenido relevante | Publicación original del Decreto-Ley 88/2024. El sumario incluye también los decretos-leyes 89 a 93/2024, el Decreto 107/2024, el Decreto 108/2024 y otras resoluciones |
| Archivo previsto | `gaceta-oficial/2024/GOC-2024-O78.pdf` |
| Archivo recibido | `goc-2024-o78_0.pdf` |
| Tamaño | 1,004 KiB aprox. (1,028,038 bytes) |
| SHA-256 | `2d5365f29bda9f22e46024626e4eead9bd8b3966b9db8e0e85d8ccae1e887089` |
| Estado | Adjunto registrado y descargado en la ejecución #48130171476; metadatos y SHA-256 constan en el manifiesto técnico |
| Páginas | 167 |


## Adjuntos recibidos en el comentario del Issue #13

Comentario: [issuecomment-7525014655](https://github.com/Osleyder1985/PymeCore/issues/13#issuecomment-7525014655).

| Archivo adjunto | Identificación de la Gaceta | Contenido relevante | Enlace |
|---|---|---|---|
| `goc-2024-o78_0.pdf` | Edición Ordinaria No. 78, 19 de agosto de 2024; GOC-2024-440-O78 | Publicación original del Decreto-Ley 88/2024 y otras disposiciones | [Abrir PDF](https://github.com/user-attachments/files/36050407/goc-2024-o78_0.pdf) |
| `goc-2026-es12.pdf` | Edición Especial No. 12, 7 de septiembre de 2026; GOC-2026-496-ES12 | Decreto-Ley 88/2024 anotado y concordado | [Abrir PDF](https://github.com/user-attachments/files/36050425/goc-2026-es12.pdf) |
| `goc-2026-o78.pdf` | Edición Ordinaria No. 78, 18 de septiembre de 2026; GOC-2026-540-O78 | Ley 189/2026, Código de Trabajo, y normas complementarias | [Abrir PDF](https://github.com/user-attachments/files/36050426/goc-2026-o78.pdf) |
| `goc-2026-es1.pdf` | Edición Especial No. 1, 12 de enero de 2026; GOC-2026-19-ES1 | Ley 113/2012, Del Sistema Tributario, texto concordado | [Abrir PDF](https://github.com/user-attachments/files/36050453/goc-2026-es1.pdf) |

**Estado de almacenamiento:** los cuatro PDF están adjuntos al Issue #13 y sus enlaces directos quedaron registrados aquí. La ejecución posterior de GitHub Actions #48130171476 descargó los once adjuntos desde sus URL y calculó sus hashes; véase el manifiesto técnico más abajo. Esa verificación identifica los bytes descargados, pero no acredita autenticidad ni coincidencia con un ejemplar oficial independiente.

**Actualización:** la Gaceta Oficial, Edición Ordinaria No. 71, de 2 de septiembre de 2026 (GOC-2026-475-O71), ya fue adjuntada en el segundo comentario y registrada en la sección de nuevos adjuntos.



## Nuevos adjuntos recibidos en el comentario del Issue #13

Comentario: [issuecomment-7526201588](https://github.com/Osleyder1985/PymeCore/issues/13#issuecomment-7526201588).

| Archivo adjunto | Identificación de la Gaceta | Contenido relevante | Enlace |
|---|---|---|---|
| `goc-2026-o71_0.pdf` | Edición Ordinaria No. 71, 2 de septiembre de 2026; GOC-2026-475-O71 | Decreto-Ley 133/2026, modificativo de los decretos-leyes 88, 89 y 90/2024 | [Abrir PDF](https://github.com/user-attachments/files/36052050/goc-2026-o71_0.pdf) |
| `goc-2026-o97.pdf` | Edición Ordinaria No. 97, 2026; GOC-2026-655-O97 | Decreto-Ley 140/2026; fuente para verificar el régimen de seguridad social de socios y otros sujetos comprendidos | [Abrir PDF](https://github.com/user-attachments/files/36052062/goc-2026-o97.pdf) |
| `goc-2025-o99_1.pdf` | Edición Ordinaria No. 99, 29 de diciembre de 2025; GOC-2025-594-O99 | Ley 181/2025, Presupuesto del Estado para 2026 | [Abrir PDF](https://github.com/user-attachments/files/36052091/goc-2025-o99_1.pdf) |

**Estado:** los tres PDF están adjuntos al Issue #13 y sus enlaces directos se registran en este índice. La ejecución posterior de GitHub Actions #48130171476 descargó los once adjuntos y calculó sus hashes; véase el manifiesto técnico más abajo. El hash identifica los bytes descargados, no su autenticidad jurídica.

## Fuente posterior identificada: modificación del Presupuesto 2026

La revisión de las normas posteriores a la Ley 181/2025 identificó el Decreto-Ley 142/2026, publicado en la Gaceta Oficial, Edición Ordinaria No. 98, de 24 de noviembre de 2026, identificador GOC-2026-666-O98. Modifica los artículos 3.1 y 41 de la Ley 181/2025: actualiza el déficit máximo del Presupuesto 2026 y el límite de deuda pública. No modifica los artículos 19 ni 53 de la Ley 181, que contienen respectivamente la contribución patronal del 14 % para empleadores de beneficiarios del régimen general y el tipo general del 35 % del Impuesto sobre Utilidades para 2026, sin perjuicio de excepciones.

**PDF recibido:** Gaceta Ordinaria No. 98/2026 (GOC-2026-666-O98), que contiene el DL 142/2026. El archivo `goc-2026-o98.pdf` fue adjuntado al Issue #13 (comentario [issuecomment-7526556491](https://github.com/Osleyder1985/PymeCore/issues/13#issuecomment-7526556491)) y se incluyó en la ejecución de verificación descrita más abajo.

Enlace de consulta del texto: https://www.cibercuba.com/s/gacetaoficial/decreto-ley-142-de-2026-de-consejo-de-estado

## Verificaciones documentales iniciales

1. La Edición Especial No. 12 de 2026 identifica expresamente el Decreto-Ley 88/2024 como «Anotada y Concordada», código GOC-2026-496-ES12. Su nota inicial indica que cumple el mandato de actualización, revisión y concordancia previsto en la Disposición Final Segunda del Decreto-Ley 133/2026.
2. La Edición Ordinaria No. 71 de 2026 contiene el Decreto-Ley 133/2026, código GOC-2026-475-O71.
3. La Edición Ordinaria No. 78 de 2024 contiene el texto original del Decreto-Ley 88/2024, código GOC-2024-440-O78. No debe confundirse con la Edición Ordinaria No. 78 de 2026 que publica la Ley 189/2026, Código de Trabajo.
4. En el texto concordado de 2026, el artículo 4 del Decreto-Ley 88 clasifica atendiendo al número de personas ocupadas, incluidos los socios. El criterio de clasificación no debe confundirse con umbrales de trabajadores o de plantilla previstos en otras disposiciones.

## Procedimiento de almacenamiento de PDF

1. Abrir el [Issue #13](https://github.com/Osleyder1985/PymeCore/issues/13).
2. En el cuadro de comentario, arrastrar los PDF o usar el icono de adjuntar archivos. GitHub admite PDF y otros documentos, con un límite general de 25 MB por archivo.
3. Esperar a que GitHub genere la URL `https://github.com/user-attachments/...`; publicar el comentario para que quede asociado al expediente documental.
4. Copiar cada URL al registro correspondiente de este índice mediante un PR.
5. Descargar el adjunto desde su URL y comparar su SHA-256 con el ejemplar original. Solo entonces marcarlo como almacenado y verificado.

Los adjuntos de un repositorio público pueden ser consultados sin autenticación. El almacenamiento mediante adjuntos no equivale a un archivo Git versionado: la trazabilidad se conserva mediante el Issue, la URL, el índice y los hashes.

## Incorporación de futuras fuentes

Para cada nueva Gaceta o disposición:

1. Comprobar portada, número, edición, fecha, sumario e identificador GOC.
2. Registrar título normativo exacto, órgano emisor, fecha de disposición y fecha de publicación cuando consten.
3. Conservar el PDF original sin alteraciones y calcular SHA-256.
4. Anotar páginas relevantes y relación con normas modificadas, derogadas o complementarias.
5. Incorporar cambios mediante Issue, rama y Pull Request. No escribir directamente en `main` ni fusionar sin autorización expresa.
6. Si el tamaño o las limitaciones técnicas impiden almacenar el binario en GitHub, registrar el pendiente y proponer almacenamiento alternativo estable; nunca marcar el archivo como incorporado hasta verificarlo.

## Pendientes de esta primera incorporación

- [x] Recibir y registrar los once PDF adjuntos en los tres comentarios del Issue #13.
- [x] Registrar las URL `user-attachments` de los once documentos en este índice.
- [x] Descargar los once adjuntos desde sus URL y calcular SHA-256, tamaño y páginas en la ejecución documentada más abajo. La comparación con ejemplares originales independientes queda fuera de lo que acredita el hash de descarga.
- [x] Recibir la Ley 181/2025, Presupuesto del Estado para 2026.
- [x] Recibir la Resolución 351/2021 del MFP, la Ley 158/2022 y su reglamento; registrar sus enlaces y resultados de verificación más abajo.
- [ ] Añadir las demás fuentes auténticas y normas complementarias según su relevancia para PymeCore.


## Verificación técnica de los once PDF adjuntos — GitHub Actions

**Ejecución:** [GitHub Actions run #2, resultado `success`](https://github.com/Osleyder1985/PymeCore/actions/runs/48130171476)  
**Commit de la rama de herramientas:** `98b518e002c3f72fea9b2d09ebc670023358d478`  
**Artefacto:** `gazette-pdf-verification`, 13,931,082 bytes; SHA-256 del ZIP: `ba59d64f81aefbcfe5f36122164c547c26978ceb99b089b3643b83b84e8563`. Retención configurada por GitHub hasta el 22 de diciembre de 2026.  
**Resultado agregado:** 11/11 descargas válidas; 11/11 firmas PDF reconocidas; 1.022 páginas detectadas; 1.022 archivos de texto por página; 0 páginas con extracción de texto vacía. El manifiesto y los textos se generaron y se empaquetaron como artefacto.

| Archivo | Bytes | Páginas | SHA-256 |
|---|---:|---:|---|
| `goc-2024-o78_0.pdf` | 1.028.038 | 167 | `2d5365f29bda9f22e46024626e4eead9bd8b3966b9db8e0e85d8ccae1e887089` |
| `goc-2026-es12.pdf` | 461.810 | 57 | `9419e6b11012c44cf9add2b6161b3b152b04c828977dfce4406e45e6111805cd` |
| `goc-2026-o78.pdf` | 2.079.801 | 301 | `62f3dc1eebbd0e66684b5ed09ac2a6c45be910a364f0be7421bdd3fd81c86133` |
| `goc-2026-es1.pdf` | 983.352 | 147 | `a70b93c9551b4508a2954a4a8e66da63450427552b1f8c921169fceca597815e` |
| `goc-2026-o71_0.pdf` | 398.346 | 34 | `d6172a4efc7f8ed4d5ca029a832bc8f977e55fe302cc640728fcd40c7456fe4c` |
| `goc-2026-o97.pdf` | 257.835 | 13 | `effc92d367045b860893b7ff05dc405c4b0d5dc8d0fb9c08561bf7a51e0aa851` |
| `goc-2025-o99_1.pdf` | 852.803 | 48 | `585c30985dedbc10012935ae9ce12c84ce09380e5789730df0a07922c12384cd` |
| `goc-2026-o98.pdf` | 192.824 | 2 | `abfe5cb2400aef857283d1407354fd81645b6f6a9227cd810598f2811b476223` |
| `goc-2021-o94.pdf` | 7.485.623 | 175 | `4a36d063fc4b027f8ce65715eeaf573083db9ac82c643849dfd877ce7cc392a6` |
| `goc-2023-o21.pdf` | 469.424 | 28 | `3080bcdf8e24ec66d40c4d21f1fe6df36391560f85901f2affee22aa14fb5ec7` |
| `goc-2023-o90-_0.pdf` | 605.407 | 50 | `3d7ea1ec732d05c4f8c170bb169557400a0905073498cf1feb60f2215d09f1fc` |

**Alcance y reservas:** los SHA-256 identifican los bytes exactos descargados desde las once URL del Issue #13 durante esta ejecución. No prueban por sí solos autenticidad jurídica, integridad anterior a la descarga ni correspondencia con un ejemplar oficial independiente. La extracción de texto tampoco sustituye la inspección visual de páginas escaneadas, sellos, firmas, tablas y elementos gráficos. La ausencia de páginas con texto vacío significa que el extractor produjo texto en todas las páginas, no que todo el contenido visual haya sido interpretado correctamente.

**Trazabilidad de los adjuntos:** [primer comentario](https://github.com/Osleyder1985/PymeCore/issues/13#issuecomment-7525014655), [segundo comentario](https://github.com/Osleyder1985/PymeCore/issues/13#issuecomment-7526201588) y [tercer comentario](https://github.com/Osleyder1985/PymeCore/issues/13#issuecomment-7526556491). Los once enlaces del manifiesto coinciden con los enlaces registrados en esos comentarios.



## Cotejo sustantivo inicial de los once PDF

**Alcance:** revisión del texto extraído página por página, portada, sumario, identificadores GOC, normas principales y disposiciones relevantes para la organización, gobierno, contabilidad, fiscalidad, trabajo y seguridad social de PymeCore. Esta es una matriz documental inicial; no sustituye la comprobación de vigencia de cada disposición frente a todas las normas posteriores ni el examen visual de páginas, sellos, firmas, tablas y anexos.

### 1. Matriz de identificación y contenido

| Archivo y publicación | Identificación comprobada | Contenido principal y relevancia para PymeCore |
|---|---|---|
| `goc-2024-o78_0.pdf` — Ordinaria 78, 19/08/2024, 167 páginas | `GOC-2024-440-O78` para el DL 88/2024 | Publicación original del DL 88/2024. El sumario contiene además los DL 89 a 93/2024, decretos 107 y 108/2024, resoluciones del BCC 89 y 90/2024, resoluciones MEP 148 y 149/2024, MFP 271 a 273/2024 y otras normas sectoriales. Es el punto de partida histórico, no el texto consolidado vigente del DL 88. |
| `goc-2026-es12.pdf` — Especial 12, 07/09/2026, 57 páginas | `GOC-2026-496-ES12`, `497-ES12` y `498-ES12` | Publica los textos anotados y concordados de los DL 88, 89 y 90/2024. La nota de la edición explica que cumple el mandato de actualización, revisión y concordancia del DL 133/2026. Para DL 88 es la referencia de lectura sistemática posterior a la reforma, sin desplazar el texto modificativo ni la publicación original como fuentes de trazabilidad. |
| `goc-2026-o71_0.pdf` — Ordinaria 71, 02/09/2026, 34 páginas | `GOC-2026-475-O71` | Contiene DL 133/2026, que modifica DL 88, 89 y 90/2024. El sumario incluye además Resolución BCC 98/2026 (`GOC-2026-476-O71`), Resolución MINED 30/2026 (`477-O71`) y Resolución INAE 2/2026 (`478-O71`). Las tres complementarias deben conservarse en el mapa normativo: aportaciones de capital en bancos, reglas sectoriales para ciertas actividades y procedimiento de creación, fusión, escisión y extinción. |
| `goc-2026-o78.pdf` — Ordinaria 78, 18/09/2026, 301 páginas | `GOC-2026-540-O78` | Contiene Ley 189/2026, nuevo Código de Trabajo; Decreto 179/2026 sobre contravenciones y sanciones laborales (`541-O78)); y doce resoluciones complementarias, entre ellas Resolución 57/2026 sobre seguridad y salud en el trabajo (`551-O78`) y Resolución 59/2026 sobre modelos e informaciones laborales (`553-O78`). No debe registrarse como si la edición contuviera únicamente el Código. |
| `goc-2026-es1.pdf` — Especial 1, 12/01/2026, 147 páginas | `GOC-2026-19-ES1`, `20-ES1` y `21-ES1` | Contiene Ley 113/2012 del Sistema Tributario, anotada y concordada; DL 21/2020 concordado; y Decreto 308/2012, Reglamento de las normas generales y procedimientos tributarios, concordado. La nota editorial identifica modificaciones posteriores incorporadas, incluida Ley 181/2025 y DL 93/2024. Es texto consolidado de consulta, no reemplazo de las normas modificativas originales. |
| `goc-2026-o97.pdf` — Ordinaria 97, 18/11/2026, 13 páginas | `GOC-2026-655-O97` | Contiene DL 140/2026, que modifica Ley 105/2008 y varios regímenes especiales, incluido DL 92/2024; además, Decreto 186/2026 (`656-O97`), que modifica el Reglamento de la Ley 105 en materia de cálculo de pensiones y acreditación de tiempos de servicio. |
| `goc-2025-o99_1.pdf` — Ordinaria 99, 29/12/2025, 48 páginas | `GOC-2025-594-O99` según portada, sumario y encabezados de página | Contiene Ley 181/2025, Presupuesto del Estado para 2026, además de siete resoluciones del MFP (347, 348, 350, 353, 354, 355 y 356/2025). Los artículos 19 y 53 son relevantes para contribución patronal a la seguridad social e Impuesto sobre Utilidades durante el ejercicio 2026. **Incidencia del propio ejemplar:** el encabezamiento inmediatamente anterior al texto de la Ley dice `GOC-2025-594-O98`, mientras que portada, sumario y encabezados corridos identifican la edición como O99 y el sumario atribuye a la Ley el código `GOC-2025-594-O99`. Se conserva la discrepancia sin corregirla por inferencia. |
| `goc-2026-o98.pdf` — Ordinaria 98, 24/11/2026, 2 páginas | `GOC-2026-666-O98` | Contiene DL 142/2026, que modifica únicamente los artículos 3.1 y 41 de la Ley 181/2025: déficit máximo del Presupuesto 2026 y deuda pública máxima. No modifica los artículos 19 ni 53 de la Ley 181; por tanto, no cambia por sí mismo los tipos del 14 % ni del 35 % allí previstos. |
| `goc-2021-o94.pdf` — Ordinaria 94, 19/08/2021, 175 páginas | Entre otros: `GOC-2021-794-O94` para Resolución MFP 351/2021 | Edición histórica que contiene DL 44 a 49/2021, Decreto 49/2021 y numerosas resoluciones. La Resolución 351/2021 regula el registro contable de las MIPYMES y resulta especialmente relevante; otras normas de la edición fueron sustituidas, modificadas o derogadas por el paquete normativo de 2024. No debe tratarse la edición completa como legislación vigente en bloque. |
| `goc-2023-o21.pdf` — Ordinaria 21, 28/02/2023, 28 páginas | `GOC-2023-181-O21` | Contiene Ley 158/2022, de la Contraloría General y del Sistema de Control Superior de los Fondos Públicos y de la Gestión Administrativa. Su ámbito de actuación se vincula, entre otros supuestos, a entidades y representaciones que generan, reciben, administran, custodian, tienen asignados, usan o disponen de fondos públicos. |
| `goc-2023-o90-_0.pdf` — Ordinaria 90, 27/09/2023, 50 páginas | `GOC-2023-803-O90` | Contiene Decreto Presidencial 674/2023, Reglamento de la Ley 158/2022. Desarrolla la organización y funcionamiento de la Contraloría y la implementación de la Ley 158; su lectura debe conectarse con el ámbito de fondos públicos y los sujetos de las acciones de prevención y control. |

### 2. Hallazgos jurídicos y operativos para PymeCore

#### 2.1. Clasificación empresarial y alcance del DL 88/2024, modificado por DL 133/2026

El artículo 4 del DL 88, según el texto concordado y la modificación del artículo 2 del DL 133, clasifica atendiendo al **número de personas ocupadas, incluidos los socios**: micro, de 1 a 10; pequeña, de 11 a 35; mediana, de 36 a 100; y empresa privada, más de 100. El artículo 1 del DL 133, a la vez, mantiene en la denominación y en diversas disposiciones la expresión «empresas privadas con más de cien (100) trabajadores». Para la clasificación, el criterio expreso del artículo 4 es personas ocupadas, incluidos socios; no debe sustituirse por el mero recuento de trabajadores contratados. Los umbrales de trabajadores/plantilla que aparezcan en otras normas deben analizarse conforme a su propio supuesto.

El DL 133 dispone además que las referencias a «MIPYMES» del DL 88 y del resto del ordenamiento jurídico se sustituyan por la denominación ampliada prevista en ese artículo. Este mandato obliga a revisar normas complementarias anteriores que todavía empleen la expresión MIPYMES, sin asumir que quedaron derogadas por el solo cambio terminológico.

#### 2.2. Contenido estatutario obligatorio

El artículo 33 del DL 88, en su texto modificado, exige que los estatutos formen parte de la escritura de constitución y regulen, al menos: denominación; objeto social y actividades; duración; inicio de operaciones; cierre del ejercicio social; domicilio; capital social y participaciones; organización, composición, funciones y duración de los órganos de Junta General, administración y control/fiscalización; retribución de administradores, si existe; asistencia telemática y voto a distancia; valores éticos; reglas de adopción de acuerdos, especialmente ante número par; distribución de utilidades y tratamiento de pérdidas; disolución y liquidación; ausencia reiterada de socios y prevención del bloqueo societario; restricciones a transmisiones inter vivos o mortis causa y adquisición preferente; y demás materias lícitas no imperativas.

El artículo 34 exige libros de actas de la Junta General, del órgano de administración y de registro de socios, en soporte papel o electrónico, con la inscripción correspondiente. El artículo 83 atribuye al órgano de administración, entre otras funciones, establecer el sistema contable conforme a las Normas Cubanas de Información Financiera y exigencias fiscales, informar y presentar estados financieros a la Junta, proponer distribución de utilidades y reservas, declarar/actualizar beneficiario final y aprobar manuales de normas y procedimientos de control interno. Los artículos 89 y 90 regulan el órgano de control y fiscalización y la incompatibilidad de acumular determinadas funciones.

**Consecuencia para la redacción estatutaria:** no basta con nombrar los órganos; el texto debe distribuir competencias, reglas de convocatoria y acuerdos, mecanismos de desempate/bloqueo, información financiera, supervisión, control, conflictos de interés, sucesión/transmisión de participaciones y liquidación, respetando las normas imperativas.

#### 2.3. Contabilidad y control interno

El artículo 7.1 del DL 88, modificado por DL 133, obliga a registrar las operaciones en cuentas bancarias corrientes, cumplir las reglas de comercialización y energía, implementar un sistema de control interno ajustado a las características de la empresa, rendir información estadística y mantener actualizada la información registral, entre otras obligaciones.

La Resolución 351/2021 del MFP dispone la aplicación de las Normas Cubanas de Información Financiera; autoriza el uso de la cuenta 600 «Patrimonio» para aportaciones de socios e incrementos/minoraciones autorizados; exige emitir los estados financieros y utilizar el nomenclador de cuentas e instrumentos contables aprobados; dispone que los sistemas contables-financieros soportados en TIC estén certificados; y prevé la entrega de estados financieros a la ONEI conforme a términos y condiciones acordados. El DL 133 ordena sustituir las referencias a «MIPYMES» en el ordenamiento jurídico por la denominación ampliada; por ello debe comprobarse la aplicación actual de la Resolución 351 a empresas privadas con más de cien personas ocupadas. En los once PDF revisados no se localizó una derogación expresa de la Resolución 351; su vigencia formal y eventuales normas técnicas posteriores requieren comprobación específica antes de fijar una conclusión definitiva.

La Ley 158/2022 y su Reglamento, Decreto Presidencial 674/2023, no deben confundirse con la obligación empresarial de control interno del artículo 7 del DL 88. La Ley 158 delimita la actuación de la Contraloría, entre otros supuestos, respecto de entidades que generan, reciben, administran, custodian, tienen asignados, usan o disponen de fondos públicos. No se concluye de estos artículos que toda empresa privada quede automáticamente sometida a acciones de control superior por el solo hecho de ser privada; habrá que verificar si administra fondos públicos o si queda comprendida como sujeto de una acción legalmente prevista.

#### 2.4. Constitución, capital y trámites societarios

La Resolución 2/2026 del INAE establece el procedimiento de creación, fusión, escisión y extinción; prevé la tramitación por la Plataforma de Actores Económicos, presentación del proyecto de estatutos, plazos de revisión y coordinación con bancos, notaría, Registro Mercantil y ONAT. Su artículo 11 establece hasta veinte días hábiles para aprobar o denegar la solicitud; el artículo 17 regula la cuenta de depósito a la vista y el plazo para realizar aportaciones dinerarias; el artículo 21 prevé el plazo notarial; y el artículo 25 regula la certificación registral. El artículo 30 incluye movimientos que requieren nueva autorización, entre ellos la transformación de categoría a empresa privada por ocupación superior a cien personas.

La Resolución 98/2026 del BCC regula las aportaciones dinerarias de aspirantes a socios fundadores en bancos autorizados. La fuente secundaria consultada la identifica además como derogatoria de la Resolución 89/2024 del BCC; confirmar esta relación contra la disposición derogatoria de la propia resolución antes de incorporarla como conclusión cerrada.

#### 2.5. Régimen laboral

La Ley 189/2026, Código de Trabajo, publicada el 18/09/2026, entra en vigor a los siete días de su publicación: 25/09/2026. Incluye a las MIPYMES, cooperativas, trabajadores por cuenta propia, proyectos de desarrollo local y otras personas naturales o jurídicas reconocidas legalmente como empleadores. Regula derechos y deberes de trabajadores y obligaciones/facultades de empleadores con independencia del sector.

El artículo 20 establece obligaciones del empleador; el artículo 21 reconoce facultades de dirección, organización y control del orden laboral; el artículo 22 reserva determinadas facultades indelegables, incluidas la aprobación de horarios y régimen de trabajo/descanso y del Reglamento Disciplinario Interno. El artículo 23 contempla protección de ingresos en supuestos de interrupción, cese por motivos económicos, extinción y otras causas.

El Decreto 179/2026 establece el régimen de contravenciones y sanciones en materia de trabajo y seguridad social. La Resolución 57/2026 desarrolla la gestión de seguridad y salud en el trabajo. La Resolución 59/2026 es especialmente importante: su Resuelvo Segundo obliga expresamente a los empleadores del sector no estatal a utilizar los modelos y emitir las informaciones de sus anexos, con formatos y periodicidad establecidos; deroga la Resolución 29/2014 y concede hasta noventa días desde la entrada en vigor de la Ley 189 para realizar adecuaciones. Su entrada en vigor también se fija a los siete días de la publicación de 18/09/2026. Debe incorporarse como obligación operativa del empleador, no como simple referencia informativa.

#### 2.6. Seguridad social de socios y contribuciones empresariales

El artículo 11 del DL 140/2026 modifica el DL 92/2024. El régimen especial comprende trabajadores por cuenta propia, socios de CNA, socios de MIPYMES y empresas privadas con más de cien trabajadores, y titulares de proyectos de desarrollo local. La afiliación es obligatoria, con excepciones por edad (mujeres de 60 años o más y hombres de 65 años o más), sin impedir la afiliación voluntaria. Los socios que además se nombran administradores o se contratan en otro cargo quedan afiliados por el régimen especial debido a su condición de socio. La contribución individual se fija en el 20 % de la base definida por el afiliado a partir de sus ingresos, no inferior al salario mínimo. La disposición transitoria ordena actualizar la base durante el último trimestre de 2026 y comenzar a aportar por la nueva base en enero de 2027. El DL 140 entra en vigor a los siete días de su publicación en la Gaceta del 18/11/2026.

Debe distinguirse esta contribución individual del socio de la contribución patronal del artículo 19 de la Ley 181/2025. Para el ejercicio fiscal 2026, la Ley 181 fija el 14 % para entidades y actores económicos no estatales y trabajadores por cuenta propia que empleen a beneficiarios del régimen general de Seguridad Social; del total, el 12,5 % se aporta al Presupuesto y el 1,5 % queda a disposición del empleador para prestaciones de corto plazo. No es correcto presentar el 14 % como contribución individual de cada socio ni aplicarlo sin verificar que el trabajador contratado sea beneficiario del régimen general.

El artículo 20 de la Ley 181 fija, para la Contribución Especial a la Seguridad Social de los trabajadores comprendidos en su apartado 1, el 5 % sobre ingresos mensuales hasta 15.000 pesos y el 10 % sobre el exceso; menciona, entre otros, trabajadores del sistema empresarial y contratados en MIPYMES. Su apartado 1 debe leerse junto con el artículo 21, que remite las formas de gestión no estatal —incluidos socios y trabajadores contratados— a los regímenes especiales vigentes. Por tanto, la matriz debe verificar el régimen aplicable a cada persona antes de asignar este tipo: no debe extenderse automáticamente a socios sujetos al régimen especial del DL 92, modificado por DL 140. El artículo 53 de la Ley 181 fija con carácter general el 35 % para el Impuesto sobre Utilidades en 2026, salvo las excepciones previstas en la propia legislación tributaria y de inversión. La Ley 113 concordada contiene la estructura tributaria y las bases de cálculo; el artículo 291 remite el tipo de contribución a la Seguridad Social a la Ley anual del Presupuesto y el artículo 294 regula declaración y pago mensual de la contribución patronal. Las obligaciones deben parametrizarse por sujeto, hecho imponible, base, tipo, período, excepción y norma anual aplicable, no como porcentajes universales desvinculados de su supuesto.

#### 2.7. Presupuesto 2026 y DL 142/2026

El DL 142/2026 modifica los artículos 3.1 y 41 de la Ley 181 para actualizar el déficit máximo y la deuda pública máxima del Presupuesto del Estado 2026. No modifica los artículos 19 ni 53 de la Ley 181. Por tanto, su efecto identificado en estos documentos es presupuestario agregado y no una modificación directa de los tipos de contribución patronal o del Impuesto sobre Utilidades.

#### 2.8. Discrepancias y reservas que deben mantenerse visibles

1. **Ley 181/2025:** discrepancia interna del identificador GOC en el propio PDF: O99 en portada, sumario y encabezados; O98 en el encabezamiento que precede al texto de la Ley. No normalizar sin confirmación documental del Ministerio de Justicia.
2. **Terminología del DL 88:** el título y varias disposiciones aluden a empresas privadas con más de cien trabajadores, mientras que el artículo 4 clasifica expresamente por personas ocupadas, incluidos socios. Aplicar el criterio expreso de clasificación y analizar por separado cualquier umbral laboral específico.
3. **Resolución 351/2021:** no se detectó derogación expresa dentro del corpus de once PDF, pero la revisión no equivale a una búsqueda exhaustiva de toda disposición posterior del MFP/ONEI. Verificar vigencia y normas contables complementarias.
4. **Ley 158/2022:** la obligación de implementar control interno del DL 88 es distinta del ámbito de acciones de la Contraloría. La sujeción concreta a Ley 158 debe decidirse según fondos públicos y supuestos normativos aplicables.
5. **Autenticidad:** el SHA-256 confirma identidad de los bytes descargados desde los adjuntos; no acredita por sí solo autenticidad, integridad previa ni coincidencia con un ejemplar oficial independiente. Se requiere cotejo visual y, cuando proceda, descarga de la fuente oficial.
6. **Vigencia integral:** el cotejo de once PDF no prueba que no existan modificaciones posteriores en otras ediciones de la Gaceta. Antes de redactar o aprobar una cláusula estatutaria concreta debe realizarse búsqueda de vigencia a la fecha de aprobación.

### 3. Fuentes externas de contraste consultadas

- DL 133/2026 y su texto: https://www.cibercuba.com/s/gacetaoficial/decreto-ley-133-de-2026-de-consejo-de-estado
- DL 88/2024 anotado y concordado: https://cuba.vlex.com/vid/decreto-ley-no-88-1133638689
- Ley 189/2026 y publicación: https://cuba.vlex.com/vid/ley-no-189-2026-1134305811
- Resolución 2/2026 del INAE: https://www.cibercuba.com/s/gacetaoficial/resolucion-2-de-2026-de-instituto-nacional-de-actores-economicos-no-estatales
- Resolución 98/2026 del BCC: https://www.cibercuba.com/s/gacetaoficial/resolucion-98-de-2026-de-banco-central-de-cuba
- DL 140/2026: https://www.cibercuba.com/s/gacetaoficial/decreto-ley-140-de-2026-de-consejo-de-estado
- Ley 181/2025, Gaceta Ordinaria 99/2025: https://www.directoriocubano.com/servicios/gaceta-oficial/2025/ordinaria/99/
- DL 142/2026: https://www.cibercuba.com/s/gacetaoficial/decreto-ley-142-de-2026-de-consejo-de-estado
- Resolución 351/2021: https://www.directoriocubano.com/servicios/gaceta-oficial/2021/ordinaria/94/
- Resolución 57/2026: https://cuba.vlex.com/vid/resolucion-no-57-2026-1134305807
- Resolución 59/2026: https://cuba.vlex.com/vid/resolucion-no-59-2026-1134305813

Las fuentes secundarias se usan para contraste de identificación y localización; prevalece el texto de la Gaceta Oficial adjunto y la comprobación de la publicación oficial.



## Adenda de vigencia y normas posteriores — 8 de diciembre de 2026

### 1. Resolución 351/2021 del MFP: alcance y estado de vigencia

Se revisó el texto íntegro de la Resolución 351/2021 (GOC-2021-794-O94), en particular sus cinco apartados resolutivos. Establece que las MIPYMES aplican las Normas Cubanas de Información Financiera; autoriza la cuenta 600 «Patrimonio» para aportaciones de socios e incrementos/minoraciones autorizados; exige estados financieros, nomenclador de cuentas e instrumentos contables empresariales; exige certificación de los sistemas contables-financieros soportados en TIC; y dispone la entrega de estados financieros a la ONEI según los términos y condiciones pactados con cada sociedad mercantil.

**Conclusión provisional de vigencia:** en el texto de la Resolución 351/2021 no aparece una cláusula de caducidad; en las disposiciones posteriores examinadas de los once PDF tampoco se identificó una derogación expresa de esta Resolución. El DL 133/2026 dispone que las referencias a «MIPYMES» en el ordenamiento jurídico se sustituyan por la denominación ampliada. Por tanto, la Resolución 351 debe incorporarse al análisis de las empresas privadas comprendidas en el DL 88 modificado, sin limitar la revisión a las antiguas categorías micro, pequeña y mediana. No obstante, la búsqueda realizada no es un inventario exhaustivo de todas las resoluciones posteriores del MFP y de la ONEI: la vigencia formal y, especialmente, la vigencia técnica de los nomencladores, modelos, sistemas certificados y condiciones de reporte requieren confirmación adicional con las disposiciones contables y estadísticas posteriores. No se declara aquí una vigencia plena e incondicionada.

Fuente de texto íntegro contrastada: https://oncubanews.com/wp-content/uploads/2024/03/goc-2021-o94-1.pdf#page=128 (Resolución 351/2021, GOC-2021-794-O94, páginas impresas 2818–2819). El PDF adjunto al Issue #13 continúa siendo la copia de referencia del expediente.

### 2. Resolución 208/2026 del MFP: incentivos fiscales para actores económicos

Se identificó una norma posterior relevante que no estaba entre los once PDF iniciales: Resolución 208/2026 del MFP, emitida el 25 de septiembre de 2026 y publicada en la Gaceta Oficial, Edición Ordinaria No. 95, de 16 de noviembre de 2026 (GOC-2026-653-O95).

La norma alcanza a actores económicos estatales y no estatales y establece, en síntesis:

- Bonificación del Impuesto sobre Utilidades o del Impuesto sobre los Ingresos Personales, según corresponda, mediante deducción equivalente al 20 % de la inversión en proyectos de infraestructura social; la deducción puede aplicarse en un plazo de hasta cinco años.
- Reducción equivalente al 10 % de la donación en efectivo o especie a entidades estatales dedicadas a fines sociales.
- Posibilidad de solicitar tipo impositivo reducido del Impuesto sobre Utilidades o bonificación del Impuesto sobre los Ingresos Personales durante los primeros cinco años de operación para actores dedicados fundamentalmente a actividades y servicios sociales, cuando al menos el 50 % de sus ingresos brutos procedan de esas actividades.
- Exención del Impuesto Aduanero sobre equipos y tecnologías necesarios para prestar esos servicios sociales, previa autorización ministerial en los supuestos previstos.

Las bonificaciones de los apartados Segundo y Tercero se hacen efectivas en la liquidación anual y requieren documentación justificativa y conformidad de la entidad presupuestada beneficiaria. No son reducciones automáticas ni deben reflejarse como un tipo general aplicable a todas las empresas. PymeCore debe contemplarlas como beneficios condicionados, con expediente probatorio, requisitos de elegibilidad, autorización cuando corresponda y tratamiento contable/fiscal separado.

Texto consultado: https://www.cibercuba.com/s/gacetaoficial/resolucion-208-de-2026-de-ministerio-de-finanzas-y-precios. Se requiere incorporar el PDF oficial de la Gaceta No. 95 al expediente documental para completar el cotejo primario.

### 3. Barrido de publicaciones posteriores a los once PDF

El archivo de Gacetas de 2026 consultado registra publicaciones posteriores a los documentos iniciales, incluidas las Gacetas Ordinarias No. 95 (16/11/2026), No. 96 (17/11/2026), No. 97 (18/11/2026), No. 98 (24/11/2026), Edición Especial No. 24 (23/11/2026) y No. 99 (03/12/2026). De ellas, la Resolución 208/2026 es directamente relevante para incentivos fiscales; el DL 140/2026 y Decreto 186/2026 ya están en el corpus; la republicación de la Ley 105/2008 y varios regímenes de seguridad social en la Edición Especial No. 24 es útil como referencia consolidada. El Decreto 185/2026 de la Gaceta No. 99 regula relaciones laborales de funcionarios y otros trabajadores designados de la Aduana General, sin indicio de aplicación general a empresas privadas.

El barrido por índices temáticos y organismo no sustituye la lectura completa de todas las 238 ediciones publicadas en 2026 ni permite certificar ausencia de otras normas sectoriales. Para el expediente de PymeCore debe priorizarse la incorporación de la Gaceta No. 95/2026 y un barrido dirigido de las normas MFP, ONEI, MTSS, BCC e INAE que puedan afectar a actores privados.

### 4. Discrepancia de identificación de la Ley 181/2025

Se conserva como referencia principal la Gaceta Oficial, Edición Ordinaria No. 99, de 29 de diciembre de 2025. La publicación consultada reproduce en el encabezamiento interno de la Ley el código «GOC-2025-594-098», mientras que portada, sumario y encabezados corridos sitúan el ejemplar en la Edición Ordinaria No. 99. La anomalía queda documentada sin alterar el PDF ni sustituir el código por inferencia. La confirmación formal requiere cotejo con el ejemplar alojado en el portal oficial del Ministerio de Justicia o aclaración de su Dirección de Publicaciones.

### 5. Reserva metodológica

El presente barrido amplía la revisión sustantiva, pero no constituye certificación de vigencia normativa integral. Los índices de repositorios secundarios ayudan a localizar publicaciones; la conclusión definitiva debe basarse en el ejemplar de Gaceta Oficial y en las disposiciones derogatorias, modificativas y transitorias aplicables. El examen visual de los PDF adjuntos y la confirmación independiente de la discrepancia de la Ley 181 siguen pendientes.



### 6. Inspección visual de portadas y primeras páginas

Se generó y examinó una lámina de contacto con la primera página de cada uno de los once PDF descargados en la ejecución #48130171476. Las portadas y primeras páginas corresponden visualmente a publicaciones de la Gaceta Oficial, con encabezados, edición/número/fecha y sumarios o inicio de disposiciones legibles en los ejemplares examinados. Esta inspección visual confirma la discrepancia de la Ley 181/2025 en la propia primera página de la Gaceta No. 99: el sumario identifica la Ley como `GOC-2025-594-O99`, pero el encabezamiento inmediatamente anterior a su texto imprime `GOC-2025-594-O98`. El encabezado de página siguiente usa la referencia general `GOC-2025-O99`.

**Límite de esta inspección:** no se ha hecho una revisión visual página por página de los 1.022 folios ni una comprobación visual completa de todas las tablas, anexos, firmas, sellos o elementos gráficos. La lámina de contacto es una comprobación de portadas, no una certificación paleográfica ni de autenticidad. Se mantienen pendientes los folios interiores que contienen tablas/anexos y el cotejo con copias descargadas directamente del portal oficial del Ministerio de Justicia.


## Adenda — incorporación de la Gaceta Ordinaria No. 95/2026

**Recepción documental:** 8 de diciembre de 2026. El PDF `goc-2026-o95.pdf` fue adjuntado en el comentario del PR #14 [issuecomment-7527401156](https://github.com/Osleyder1985/PymeCore/pull/14#issuecomment-7527401156).

- Publicación: Gaceta Oficial de la República de Cuba, Edición Ordinaria No. 95.
- Fecha: 16 de noviembre de 2026.
- Identificador: GOC-2026-653-O95.
- Contenido de interés: Resolución 208/2026 del Ministerio de Finanzas y Precios, relativa a incentivos fiscales para actores económicos estatales y no estatales.
- Archivo: `goc-2026-o95.pdf`.
- URL del adjunto: https://github.com/user-attachments/files/36055967/goc-2026-o95.pdf
- Tamaño, páginas y SHA-256: **pendientes de ejecución de verificación automatizada**. No se asigna hash ni se declara validación PDF hasta que el workflow descargue y procese este adjunto.

**Estado del corpus:** doce PDF recibidos y enlazados; once cuentan con verificación técnica en la ejecución #48130171476. El duodécimo, GOC-2026-653-O95, queda registrado pero pendiente de descarga automatizada, validación de firma PDF, conteo de páginas, extracción por página y cálculo SHA-256. La recepción del adjunto y la identificación de su contenido no sustituyen ese control técnico ni el cotejo jurídico del texto oficial.

La referencia anterior que indicaba que el PDF oficial de la Gaceta No. 95 aún no estaba incorporado queda superada por esta adenda: el archivo ya está adjunto al PR #14. Sigue pendiente su verificación técnica y el cotejo primario de la Resolución 208/2026.


## Adenda — verificación técnica de la Gaceta Ordinaria No. 95/2026

**Ejecución:** GitHub Actions run #4, iniciada por el push a la rama de automatización el 8 de diciembre de 2026.  
**Run:** https://github.com/Osleyder1985/PymeCore/actions/runs/48135721232  
**Artefacto:** `gazette-pdf-verification`, ID `16202685168`, disponible hasta el 22 de diciembre de 2026.  
**Digest SHA-256 del ZIP:** `beabd3c8ea7bf4edd5939f2fa8be8d54ff93f658b56ea96470c6b2ac1ad3f5c4`.

### Resultado consolidado del corpus

- 12/12 PDF descargados desde los adjuntos registrados y con cabecera PDF válida.
- 1.024 páginas detectadas por `pdfinfo`.
- 1.024 archivos de texto por página generados por `pdftotext -layout`.
- 0 archivos de texto vacíos.
- Tamaño total de los doce PDF: 15.019.361 bytes.

### Ficha técnica del duodécimo PDF

- Archivo: `goc-2026-o95.pdf`.
- Fuente: https://github.com/user-attachments/files/36055967/goc-2026-o95.pdf
- Tamaño: 204.098 bytes.
- Páginas: 2.
- SHA-256: `f75c689aa4bad1d5d83d3a75b0c2bd7810d329a6f1a402048c658510b107b928`.
- Identificación impresa: Gaceta Oficial de la República de Cuba, Edición Ordinaria No. 95, La Habana, 16 de noviembre de 2026, página inicial 4023; Resolución 208/2026, código `GOC-2026-653-O95`.
- Las dos páginas se renderizaron y examinaron visualmente. Encabezado, sumario, identificación, texto dispositivo y cierre/firma ministerial son legibles. La comprobación visual se limita a este ejemplar de dos páginas; no acredita autenticidad criptográfica del PDF ni equivalencia independiente con una copia descargada directamente del portal oficial.

### Cotejo primario de la Resolución 208/2026

El texto del PDF oficial adjunto confirma:

1. **Resuelvo Primero y Segundo:** bonifica los impuestos sobre Utilidades o sobre los Ingresos Personales, según corresponda, a actores económicos estatales y no estatales que inviertan en proyectos de infraestructura social (incluye construcción, rehabilitación o equipamiento de escuelas, policlínicos, hogares de ancianos, centros culturales e instalaciones deportivas, entre otros). La bonificación consiste en deducir del impuesto a pagar un importe equivalente al 20 % de la inversión, aplicable en un plazo de hasta cinco años. La entidad receptora incorpora los bienes a sus activos fijos tangibles y determina su valor a partir de facturas y documentación acreditativa del costo.
2. **Resuelvo Tercero:** donaciones en efectivo o especie a entidades estatales dedicadas a fines sociales generan una reducción de la cuantía a pagar por Impuesto sobre Utilidades o sobre Ingresos Personales, según corresponda, equivalente al 10 % de la donación.
3. **Resuelvo Cuarto:** las bonificaciones de los apartados Segundo y Tercero se hacen efectivas en la liquidación anual al cierre del ejercicio fiscal. El contribuyente aporta a la ONAT documentación que avale el costo de la inversión social ejecutada y la conformidad de la entidad presupuestada beneficiada. Para donaciones, el expediente debe permitir acreditar la donación y su destino/recepción; no se debe presumir que una factura de inversión sustituye esa prueba.
4. **Resuelvo Quinto:** los actores estatales y no estatales dedicados fundamentalmente a actividades y servicios sociales pueden solicitar, durante sus primeros cinco años de operación, un tipo impositivo reducido del Impuesto sobre Utilidades o una bonificación del Impuesto sobre Ingresos Personales, según corresponda, y exención del Impuesto Aduanero sobre importación de equipos y tecnologías necesarios, si el 50 % o más de sus ingresos brutos procede de esas actividades. Estos beneficios requieren solicitud y autorización puntual previa del MFP; no son automáticos.
5. **Disposiciones finales:** el MFP controla el beneficio en coordinación con la Administración Tributaria; la Resolución entra en vigor desde su publicación en la Gaceta Oficial.

**Implicaciones para PymeCore:** registrar estos incentivos como beneficios condicionados y diferenciados por tributo, sujeto, operación, período y evidencia documental; no convertirlos en tipos impositivos generales ni reconocerlos automáticamente en proyecciones o liquidaciones. Para inversiones, conservar facturas, soporte del costo y conformidad de la entidad receptora; para donaciones, conservar evidencia de entrega, valoración y recepción/destino social; para el régimen del Resuelvo Quinto, acreditar actividad fundamental, proporción de ingresos brutos, antigüedad y autorización expresa del MFP. Debe verificarse con la ONAT/MFP el procedimiento operativo, modelos, forma de cuantificación de la deducción y tratamiento de donaciones en especie antes de parametrizar cálculos.

**Reserva:** el cotejo confirma el contenido del ejemplar adjunto y su lectura visual; no constituye dictamen sobre compatibilidad con todos los regímenes tributarios especiales, normas posteriores, instrucciones administrativas o criterios interpretativos de la ONAT/MFP. No se ha afirmado que exista un procedimiento reglamentario complementario localizado.

La ejecución #4 sustituye, para los doce adjuntos registrados, la reserva técnica anterior que señalaba pendiente el PDF No. 95. Se mantienen las reservas generales sobre autenticidad independiente y revisión de vigencia normativa integral.


## Adenda — Gaceta Ordinaria No. 62/2026: Decreto 160/2026

**Fuente identificada:** Gaceta Oficial de la República de Cuba, Edición Ordinaria No. 62, 28 de julio de 2026; identificador de la disposición **GOC-2026-412-O62**; Decreto 160/2026, «De las actividades no autorizadas o condicionadas para el ejercicio por las empresas privadas, micro, pequeñas y medianas empresas privadas, las cooperativas no agropecuarias y trabajadores por cuenta propia».

- PDF anunciado en el portal oficial: https://www.gacetaoficial.gob.cu/sites/default/files/goc-2026-o62.pdf
- Copia digital de consulta, diez páginas: https://www.cibercuba.com/s/gacetaoficial/pdf/goc-2026-o62.pdf
- Sumario y texto de lectura: https://www.directoriocubano.com/servicios/gaceta-oficial/2026/ordinaria/62/
- Estado en el expediente: **identificado y cotejado en texto digital; PDF binario aún no adjuntado al Issue #13 ni procesado por el workflow de verificación**.
- Tamaño, páginas verificadas localmente y SHA-256 del archivo almacenado: pendientes. No atribuir hash ni estado de autenticidad al ejemplar hasta descargar el binario, adjuntarlo, volverlo a descargar y ejecutar el workflow.

### Relevancia jurídica

El Decreto 160/2026 deroga expresamente el Decreto 107/2024 y amplía el régimen a las empresas privadas además de las MIPYMES privadas. Los artículos 3–5 y el Anexo Único constituyen la línea base actual para la matriz de actividades de PymeCore. El Anexo establece cuatro categorías: prohibición absoluta, actividad no autorizada a actores económicos no estatales, actividad no autorizada a trabajadores por cuenta propia y actividad autorizable/condicionada. La interpretación de las restricciones es literal y la descripción de la actividad prevalece sobre el código CNAE.

**Instrucción de uso:** el Decreto 107/2024 se conserva como antecedente histórico, no como norma vigente. La matriz de aplicabilidad se desarrolla en el Issue #19 y PR #20. Deben localizarse también las disposiciones ministeriales de implementación previstas en la Disposición Final Segunda del Decreto 160/2026.


## Adenda — recepción del PDF de la Gaceta Ordinaria No. 62/2026

**Recepción:** 8 de diciembre de 2026. El archivo fue adjuntado por el responsable del proyecto en el comentario del Issue #13: [comentario de recepción](https://github.com/Osleyder1985/PymeCore/issues/13#issuecomment-7529024109).

- Publicación: Gaceta Oficial de la República de Cuba, Edición Ordinaria No. 62.
- Fecha: 28 de julio de 2026.
- Identificador: GOC-2026-412-O62.
- Disposición: Decreto 160/2026, relativo a actividades no autorizadas o condicionadas para empresas privadas, MIPYMES privadas, cooperativas no agropecuarias y trabajadores por cuenta propia.
- Archivo: `goc-2026-o62.pdf`.
- URL del adjunto: https://github.com/user-attachments/files/36060366/goc-2026-o62.pdf
- Estado: **recibido y enlazado; verificación técnica automatizada pendiente**. No se asignan todavía tamaño, número de páginas ni SHA-256.

### Actualización del flujo de verificación

Se añadió el adjunto a la lista predeterminada del workflow y al conjunto de respaldo del script en la rama del PR #15. Los cambios quedaron en los commits `a8d17e047179fc2bfd2f42938cdda18ebe08a263` (workflow) y `235018e28e83d4ae761c1db0be4aadf33ec586ba` (script). La ejecución automática posterior al push aún debe confirmarse. Cuando termine, se registrarán bytes, páginas, SHA-256, extracción por página y cualquier error de descarga o validación.

**Límite probatorio:** la recepción del adjunto y su identificación bibliográfica no prueban por sí solas la validez técnica ni la autenticidad jurídica. El hash identificará los bytes descargados en la ejecución; deberá mantenerse separado del cotejo visual y de la comparación con la publicación del portal oficial.

Esta adenda sustituye la afirmación anterior de que el PDF no estaba adjuntado al Issue #13. Hasta que concluya el workflow, sigue pendiente la verificación binaria y visual del ejemplar.


## Resultado de verificación técnica — Gaceta Ordinaria No. 62/2026 (Actions run #6)

**Ejecución:** [GitHub Actions #6 — run 48145705995](https://github.com/Osleyder1985/PymeCore/actions/runs/48145705995), conclusión `success`, 8 de diciembre de 2026. Artefacto: `gazette-pdf-verification`, ID `16207754075`, ZIP de 14.380.036 bytes, digest SHA-256 `493060e41b51701964d2aa1c28f799440e9cb9f3f2177a53b1a5e77b191944b0`.

**Resultado del archivo recibido:**
- Archivo: `goc-2026-o62.pdf`.
- URL: https://github.com/user-attachments/files/36060366/goc-2026-o62.pdf
- Identificación impresa en portada/sumario: Gaceta Oficial de la República de Cuba, Edición Ordinaria No. 62, La Habana, 28 de julio de 2026; Decreto 160/2026, GOC-2026-412-O62.
- Tamaño descargado: **260.866 bytes**.
- Páginas PDF: **10**.
- SHA-256 del archivo descargado: **`a73c32446a5f8ec7eb038c80780fe4f5a8ed9ca712b8dcd458959c0802b8b163`**.
- Extracción: 10 archivos de texto por página, ninguno vacío.
- Revisión visual: hoja de contacto de las 10 páginas renderizadas; portada, articulado, disposiciones y Anexo Único aparecen legibles en la revisión general. No equivale a peritaje de autenticidad, verificación de firma digital ni cotejo criptográfico con el servidor oficial.

**Corpus completo de esta ejecución:** 13 PDF descargados; **1.034 páginas**; 1.034 archivos de texto por página; **0 extracciones vacías**. La ejecución no reportó fallos. La huella SHA-256 identifica los bytes descargados en esta ejecución y no prueba por sí sola autenticidad jurídica ni integridad anterior a la descarga.

### Revisión documental sustantiva del Decreto 160/2026

El texto extraído confirma: artículos 1–5; dos disposiciones especiales; cuatro disposiciones finales; y un Anexo Único con **79 numerales** distribuidos en las secciones identificadas A–G, I–J y L–Q; la rotulación impresa omite H y K. El sumario y la portada identifican el código GOC-2026-412-O62; en encabezados interiores se utiliza la forma abreviada GOC-2026-O62. Se conserva el código completo de portada/sumario como identificador de la disposición, sin tratar la abreviatura interior como discrepancia invalidante.

Se confirma en el ejemplar: (i) ámbito que comprende empresas privadas, MIPYMES privadas, CNA y TCP; (ii) exclusión de MIPYMES estatales, asociaciones entre entidades estatales y no estatales y organizaciones políticas, de masas y sociales; (iii) cuatro categorías del artículo 4; (iv) interpretación literal y prevalencia de la descripción sobre CNAE, artículo 5; (v) actividades fuera del Anexo permitidas sin perjuicio de licencias y límites sectoriales, artículo 3.2; (vi) consulta para Zona Priorizada para la Conservación; (vii) deber de los organismos rectores de emitir disposiciones de implementación en siete días; (viii) derogación expresa del Decreto 107/2024; y (ix) entrada en vigor siete días después de publicación.

**Estado de fuente:** PDF adjunto descargado, técnicamente validado, extraído y revisado visualmente en su conjunto. La comprobación contra el portal oficial y la búsqueda exhaustiva de disposiciones sectoriales posteriores siguen siendo controles separados. La matriz de 79 numerales debe continuar con cotejo jurídico individual de excepciones y requisitos sectoriales; esta verificación técnica no convierte la matriz inicial en certificación de admisibilidad o licencia.

Esta sección **sustituye las reservas anteriores** que indicaban que el PDF No. 62 no estaba adjuntado o que su procesamiento seguía pendiente.


## Fuente sectorial identificada — Gaceta Ordinaria No. 69/2026 (comercio)

**Publicación:** Gaceta Oficial de la República de Cuba, Edición Ordinaria No. 69, 28 de agosto de 2026, 46 páginas. El sumario de la copia digital consultada identifica:

- Decreto-Ley 129/2026, **GOC-2026-466-O69**, derogatorio del Decreto-Ley 155 sobre decomiso de mercancías por infracciones del Registro Central Comercial.
- Decreto 167/2026, **GOC-2026-467-O69**, “Del Comercio Interior”.
- Decreto 168/2026, **GOC-2026-468-O69**, “Del Registro Central Comercial”.
- Resolución 195/2026 MFP, **GOC-2026-469-O69**, tarifas máximas en divisas para trámites de licencia comercial.
- Resolución 15/2026 MINCIN, **GOC-2026-470-O69**, flexibilización del comercio mayorista.
- Resolución 23/2026 MINCIN, **GOC-2026-471-O69**, Clasificador de Establecimientos Comerciales.
- Resolución 24/2026 MINCIN, **GOC-2026-472-O69**, requisitos técnicos para actividades comerciales y procedimiento de comprobación.
- Resolución 25/2026 MINCIN, **GOC-2026-473-O69**, tarifas máximas en CUP de servicios del Registro Central Comercial.

**Fuentes de consulta:** PDF oficial identificado: https://www.gacetaoficial.gob.cu/sites/default/files/goc-2026-o69.pdf (no accesible durante esta sesión). Copia digital de consulta y extracción del ejemplar de 46 páginas: https://www.cibercuba.com/s/gacetaoficial/pdf/goc-2026-o69.pdf. Sumario: https://www.cibercuba.com/s/gacetaoficial/gaceta-oficial-no-69-ordinaria-de-2026.

**Estado documental:** norma y textos identificados en reproducción digital; el PDF binario no está adjuntado al Issue #13 ni verificado en Actions. No se asigna hash ni se declara autenticidad del ejemplar. Se solicita el PDF de Gaceta No. 69 para incorporarlo al corpus y ejecutar controles técnicos y visuales.

### Relevancia inicial para PymeCore

1. **Decreto 167/2026:** establece el marco general de comercio interior, mayorista y minorista; exige autorización previa de comercializadores, regula obligaciones de información, calidad, garantía, canales de pago, inspección y sanciones. Su artículo 73 contempla multa y clausura temporal por ejercer comercio sin licencia; su Disposición Final Segunda encarga al MINCIN dictar normas de implementación en treinta días.
2. **Decreto 168/2026:** convierte la inscripción en el Registro Central Comercial en requisito obligatorio para las actividades comerciales comprendidas; la inscripción es condición de legitimidad del ejercicio. El artículo 5 exige, para personas jurídicas, actividad aprobada en objeto social o actividades secundarias, personalidad jurídica inscrita, canales de pago electrónico y declaración responsable de requisitos técnicos. La comprobación posterior puede provocar revocación de licencia. El artículo 21 exige inscripción de comercio mayorista y minorista; si se desarrollan ambos, deben solicitarse inscripciones diferenciadas; si se opera en CUP y divisas, se requieren licencias para cada moneda. El artículo 26 fija hasta diez días naturales para tramitar inscripción y licencia; el artículo 28 prevé vigencia de hasta tres años.
3. **Resolución 15/2026 MINCIN:** deroga las Resoluciones 56/2024 y 18/2025 sobre comercio mayorista. No elimina la licencia comercial ni las restricciones materiales del numeral 25 del Anexo del Decreto 160.
4. **Resolución 23/2026 MINCIN:** actualiza la clasificación de establecimientos comerciales y deroga la Resolución 139/2019.
5. **Resolución 24/2026 MINCIN:** establece requisitos generales para comercio mayorista y minorista: medios de pago electrónico, permisos/licencias, correspondencia del objeto social, identificador visual, instrumentos de medición certificados y condiciones de comprobación de bienes. Para mayoristas exige almacén propio o contratado previamente categorizado al menos en primer nivel tecnológico. Para minoristas agrega información de productos/precios/unidades, manejo de refrigerantes cuando corresponda e higiene de utensilios. Regula comprobación posterior y posible revocación de licencia.
6. **Resoluciones 195/2026 MFP y 25/2026 MINCIN:** fijan tarifas de servicios registrales, diferenciadas para trámites en divisas y en CUP; revisar sujeto, moneda y supuesto antes de calcular.
7. **Decreto-Ley 129/2026:** deroga el Decreto-Ley 155 sobre decomiso en el régimen anterior; revisar las normas de contravenciones vigentes del nuevo sistema y las reglas transitorias.

**Criterio para el diseño estatutario:** PymeCore debe separar (a) aprobación del objeto social y personalidad jurídica, (b) admisibilidad sectorial conforme al Decreto 160, (c) licencia/inscripción comercial del establecimiento o actividad, (d) cumplimiento técnico y (e) moneda y modalidad de operación. La inclusión de comercio mayorista/minorista en objeto social no sustituye inscripción ni licencia. La posibilidad de comercio mayorista para empresa privada/MIPYME debe leerse con el numeral 25 del Anexo del Decreto 160 y la norma de producto aplicable; la Resolución 15/2026 no es una autorización general irrestricta.


## Adenda — recepción e incorporación al verificador de Gaceta No. 69/2026

El PDF `goc-2026-o69_0.pdf` fue adjuntado al [Issue #13, comentario de recepción](https://github.com/Osleyder1985/PymeCore/issues/13#issuecomment-7530713746). En fecha 08/12/2026 se incorporó su URL al conjunto predeterminado del script y al input manual del workflow del [PR #15](https://github.com/Osleyder1985/PymeCore/pull/15): https://github.com/user-attachments/files/36063135/goc-2026-o69_0.pdf.

Commits del PR #15: script `52b99559b5639c5e4a740864642a3bd9a38bc696`; workflow `91aaf98bc926e12949f15bf046c642d7d6892f4a`. Ejecuciones [#7](https://github.com/Osleyder1985/PymeCore/actions/runs/48157697776) y [#8](https://github.com/Osleyder1985/PymeCore/actions/runs/48157707090) iniciadas automáticamente por push.

**Resultado técnico (Actions run #8):** ejecución `48157707090` terminó con `success`. El PDF descargado desde el adjunto tuvo 411.785 bytes, 46 páginas y SHA-256 `e45708f2e634558d709def27162d47c20d651cdba2387b4bd1c441708a85e97f`. Se generaron 46 extracciones por página, todas con contenido no vacío. Se renderizaron y revisaron visualmente las 46 páginas en hojas de contacto; no se observaron páginas vacías ni anomalías evidentes de composición. El corpus procesado en esta ejecución contiene 14 PDF, 1.080 páginas y 1.080 archivos de texto no vacíos. Artefacto `gazette-pdf-verification`, ID `16214711693`, 14.808.392 bytes, digest ZIP SHA-256 `11af2546acdf0ac0b9e81fb9f10e04f642a7cbf5a477cad4aebc0367ac9f9ce3`, retención hasta el 22/12/2026. [Actions run #8](https://github.com/Osleyder1985/PymeCore/actions/runs/48157707090).

El hash identifica los bytes descargados del adjunto y la revisión visual es un control de presentación; ninguno de ambos acredita por sí solo autenticidad jurídica independiente ni cotejo criptográfico con el ejemplar publicado en el portal oficial.


## Adenda — recepción de Gaceta Oficial Ordinaria No. 99/2026

El PDF `goc-2026-o99.pdf` fue adjuntado al Issue #13 en el comentario de recepción del 09/12/2026: https://github.com/Osleyder1985/PymeCore/issues/13#issuecomment-7535717316. URL del adjunto: https://github.com/user-attachments/files/36069396/goc-2026-o99.pdf.

**Estado documental:** recibido y enlazado; pendiente de descarga automatizada, validación de estructura PDF, registro de bytes, número de páginas, SHA-256, extracción de texto por página e inspección visual. No se consignan todavía metadatos técnicos ni se declara verificación. La procedencia se rige por la declaración general del responsable del proyecto registrada en este Issue: los PDF compartidos fueron descargados del sitio oficial de la Gaceta Oficial de Cuba y son ejemplares originales y auténticos.


## Resultado de verificación — Gaceta Oficial Ordinaria No. 99/2026 (9 de diciembre de 2026)

**Adjunto recibido:** `goc-2026-o99.pdf`, comentario del Issue #13: https://github.com/Osleyder1985/PymeCore/issues/13#issuecomment-7535717316. URL: https://github.com/user-attachments/files/36069396/goc-2026-o99.pdf.

**Identificación del ejemplar:** Gaceta Oficial de la República de Cuba, Edición Ordinaria No. 99, La Habana, jueves 3 de diciembre de 2026, Año CXXIV. El sumario identifica el Decreto 185/2026, `GOC-2026-668-O99`, «Sobre las relaciones de trabajo de los funcionarios y otros trabajadores designados de la Aduana General de la República».

**Resultado técnico:** GitHub Actions [run #10 — 48196035366](https://github.com/Osleyder1985/PymeCore/actions/runs/48196035366) terminó con `success`.
- Archivo: `goc-2026-o99.pdf`.
- Tamaño descargado: **373.385 bytes**.
- Páginas: **12**.
- SHA-256: `9319dda038112b1e881cd1330d45236584b93b4480c03493a5abba93861c7f60`.
- Extracción: **12/12** archivos de texto por página; cero archivos de texto vacíos.
- Inspección visual general: las 12 páginas se renderizaron y revisaron en hoja de contacto; no se observaron páginas en blanco ni anomalías evidentes de composición. Esta revisión general no sustituye el cotejo línea por línea ni una pericia de autenticidad.
- Corpus consolidado: **15 PDF, 1.092 páginas y 1.092 archivos de texto por página**.
- Artefacto `gazette-pdf-verification`: ID `16233817484`, 15.143.721 bytes; digest ZIP SHA-256 `eae931103a15808e58d4cf960ea1bfc88e677586d1fa95162ea1a5ec7abf02cf`; retención hasta el 23/12/2026.

**Relevancia jurídica preliminar:** el Decreto 185/2026 regula específicamente las relaciones laborales de funcionarios y trabajadores designados de la Aduana General de la República. No debe tratarse como régimen laboral general aplicable a PymeCore ni a empleadores privados ordinarios. Sus disposiciones especiales remiten a la legislación laboral general en lo que no se oponga al régimen especial, y la Ley 189/2026 (Código de Trabajo) aparece como norma supletoria. Su impacto directo en la estructura societaria y operación ordinaria de PymeCore parece limitado; se conserva como fuente contextual para delimitar regímenes especiales de empleo público/aduanero.

**Alcance de la evidencia:** el SHA-256 identifica los bytes descargados del adjunto. La procedencia oficial se mantiene conforme a la declaración expresa del responsable del proyecto registrada en el Issue #13. El hash no es una objeción a esa procedencia ni sustituye la revisión jurídica de vigencia y ámbito de aplicación.


## Adenda de actualización y conciliación de estados — 9 de diciembre de 2026

Esta adenda prevalece sobre las reservas históricas anteriores que no reflejen el estado alcanzado en la ejecución #10.

### Estado consolidado del corpus

- **15 PDF** descargados desde los adjuntos registrados en el Issue #13.
- **1.092 páginas** identificadas por `pdfinfo`.
- **1.092 extracciones por página** generadas; ninguna quedó vacía en la ejecución #10.
- Ejecución: [GitHub Actions run #10](https://github.com/Osleyder1985/PymeCore/actions/runs/48196035366), conclusión `success`.
- Artefacto: `gazette-pdf-verification`, ID `16233817484`; digest ZIP SHA-256 `eae931103a15808e58d4cf960ea1bfc88e677586d1fa95162ea1a5ec7abf02cf`; expiración indicada por GitHub: 23/12/2026.
- Gaceta Ordinaria No. 99/2026: 373.385 bytes, 12 páginas, SHA-256 `9319dda038112b1e881cd1330d45236584b93b4480c03493a5abba93861c7f60`. Las 12 páginas se extrajeron y se revisaron visualmente en hoja de contacto; no se observaron páginas vacías ni anomalías evidentes de composición.

### Conciliación de reservas anteriores

1. Las menciones anteriores a 11, 12, 13 o 14 PDF describen ejecuciones históricas. El estado técnico más reciente de este expediente es el corpus de 15 PDF/1.092 páginas de la ejecución #10.
2. La reserva de que la Gaceta No. 95/2026 estaba pendiente de verificación quedó superada por las ejecuciones posteriores; su registro histórico se conserva para trazabilidad.
3. La Gaceta No. 99/2026 dejó de estar pendiente: fue descargada, validada estructuralmente, extraída por página y sometida a inspección visual general según el registro de la ejecución #10.
4. Las notas históricas que indiquen que no se ha revisado visualmente ningún PDF deben leerse como registros del estado de aquella fecha, no como descripción de la revisión posterior de la Gaceta No. 99/2026.
5. La revisión visual de la Gaceta No. 99/2026 no equivale a una inspección página por página exhaustiva de los 15 documentos ni a una pericia de autenticidad. Las revisiones visuales adicionales se priorizarán para las páginas que sustenten cláusulas, cálculos o decisiones jurídicas concretas.
6. La declaración del responsable de que los PDF compartidos son originales y auténticos, descargados del sitio oficial de la Gaceta Oficial de Cuba, se mantiene como declaración de procedencia del expediente. Los hashes registran la identidad de los bytes descargados; no se utilizan para cuestionar esa declaración.

### Pendientes que permanecen abiertos

- Incorporar nuevas Gacetas oficiales cuando se aporten y se determine su relevancia.
- Completar el cotejo jurídico de modificaciones, derogaciones, disposiciones transitorias y ámbitos de aplicación.
- Mantener sin normalizar la discrepancia impresa O99/O98 en la identificación de la Ley 181/2025 hasta obtener aclaración oficial.
- Completar la revisión visual de páginas interiores, anexos y tablas de los PDF antiguos cuando se utilicen como fundamento de una cláusula o cálculo.
- Confirmar con MFP/ONEI el estado de nomencladores, modelos contables y certificación de sistemas relacionados con la Resolución 351/2021.

**Criterio de cierre del PR #14:** el índice y la auditoría preliminar pueden revisarse y fusionarse como biblioteca documental con reservas y pendientes visibles. No se condiciona la fusión del artefacto documental al cierre de toda la investigación normativa ni al cierre del Issue #13.
