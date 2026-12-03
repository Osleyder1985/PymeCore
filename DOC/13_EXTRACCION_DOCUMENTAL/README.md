# 13. Extracción documental

Esta carpeta contiene resultados técnicos derivados de los documentos fuente. No sustituye ni modifica los originales.

## Contenido
- `PDF_IDENTICOS/`: copias de comprobación generadas por el flujo automatizado; los originales oficiales se conservan en `DOC/01_MARCO_JURIDICO/GACETAS_OFICIALES/`.
- `TEXTOS_EXTRAIDOS/`: texto extraído página por página de cada Gaceta.
- `CONTROL_DE_INTEGRIDAD.csv`: tamaños, huellas SHA-256, coincidencia de las copias, número de páginas y ruta del texto extraído.
- `CNAE_EXTRAIDO/`: exportación de las hojas del libro fuente `DOC/01_MARCO_JURIDICO/CLASIFICACIONES/CNAE/CNAE.xlsx`.

## Automatización
El flujo `.github/workflows/extraccion-gacetas.yml` toma los PDF originales desde `DOC/01_MARCO_JURIDICO/GACETAS_OFICIALES/<año>/`, genera copias de comprobación y vuelve a extraer el texto.

La extracción técnica no equivale a validación jurídica. Los textos y clasificaciones deben cotejarse con los PDF oficiales y las disposiciones vigentes antes de fundamentar decisiones.
