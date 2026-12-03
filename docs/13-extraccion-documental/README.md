# 13. Extracción documental

Esta carpeta contiene resultados técnicos derivados de los documentos fuente. No sustituye ni modifica los originales.

## Contenido
- `pdf-identicos/`: copias de comprobación generadas por el flujo automatizado; los originales oficiales se conservan en `docs/01-marco-juridico/gacetas-oficiales/`.
- `textos-extraidos/`: texto extraído página por página de cada Gaceta.
- `CONTROL_DE_INTEGRIDAD.csv`: tamaños, huellas SHA-256, coincidencia de las copias, número de páginas y ruta del texto extraído.
- `cnae-extraido/`: exportación de las hojas del libro fuente `docs/01-marco-juridico/clasificaciones/cnae/CNAE.xlsx`.

## Automatización
El flujo `.github/workflows/extraccion-gacetas.yml` toma los PDF originales desde `docs/01-marco-juridico/gacetas-oficiales/<año>/`, genera copias de comprobación y vuelve a extraer el texto.

La extracción técnica no equivale a validación jurídica. Los textos y clasificaciones deben cotejarse con los PDF oficiales y las disposiciones vigentes antes de fundamentar decisiones.
