# Registro de procedencia de documentos fuente

**Fecha de registro:** 3 de diciembre de 2026  
**Repositorio:** `Osleyder1985/PymeCore`  
**Responsable de la declaración:** responsable del proyecto PymeCore.

## Declaración de procedencia

El responsable del proyecto confirma expresamente que:

1. Todos los PDF de Gacetas Oficiales incorporados en `docs/01-marco-juridico/gacetas-oficiales/` fueron descargados directamente del sitio oficial de la Gaceta Oficial de la República de Cuba: https://www.gacetaoficial.gob.cu/.
2. Los libros Excel del CNAE incorporados en `docs/01-marco-juridico/clasificaciones/cnae/` fueron descargados directamente del sitio oficial de la Oficina Nacional de Estadística e Información (ONEI): https://www.onei.gob.cu/.

Esta declaración de procedencia se registra como información aportada por el responsable del proyecto. No se debe reclasificar los documentos como reproducciones de terceros por el hecho de que las comprobaciones técnicas del repositorio no realicen una segunda descarga desde esos portales.

## Tratamiento documental

- Los PDF y Excel originales se conservan en sus carpetas fuente, sin alteraciones.
- Las copias PDF de `pdf-identicos/` son copias de comprobación; su igualdad SHA-256 acredita identidad de bytes respecto al archivo fuente conservado.
- Los TXT y CSV son extracciones derivadas y no sustituyen los documentos originales.
- Los hashes y tamaños permiten controlar integridad después de la incorporación; no identifican por sí solos el sitio desde el que se descargó un archivo.
- La fecha exacta y la URL individual de descarga no fueron aportadas para cada documento. Si se recuperan esos datos, se añadirán sin sobrescribir esta declaración.

## Distinción entre procedencia, contenido y vigencia

La procedencia oficial declarada no resuelve automáticamente:

1. si existe una versión posterior o una modificación normativa;
2. si un libro identificado internamente como preliminar o versión de trabajo representa una nomenclatura consolidada;
3. si una actividad CNAE está permitida o requiere autorización sectorial;
4. si una norma continúa vigente o ha sido modificada/derogada.

Estas cuestiones se verifican por separado en las fichas documentales, el índice normativo y los informes jurídicos.

## Registro de libros CNAE

| Archivo | Procedencia declarada | Estado de contenido |
|---|---|---|
| `CNAE.xlsx` | Descarga directa de ONEI | El libro se identifica internamente como «CNAE PRELIMINAR» y «VERSIÓN DE TRABAJO»; mantener esa advertencia. |
| `2021_nomenclatura_cnae.xlsx` | Descarga directa de ONEI | Hoja de nomenclatura con 777 filas y 4 columnas; cotejo de códigos y vigencia pendiente. |

El flujo automatizado genera `docs/13-extraccion-documental/cnae-extraido/CONTROL_INTEGRIDAD_CNAE.csv` con tamaño, SHA-256, Git blob SHA y procedencia declarada de ambos libros.
