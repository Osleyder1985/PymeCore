# Alerta de verificación: códigos CNAE 4642–4647

- **Fecha:** 3 de diciembre de 2026
- **Proyecto:** PymeCore
- **Estado:** Incidencia abierta; no constituye una conclusión definitiva sobre la nomenclatura cubana.

## 1. Motivo de la alerta

El libro `CNAE.xlsx` conservado en PymeCore está identificado como «VERSIÓN DE TRABAJO» y «CNAE PRELIMINAR». En la selección empresarial se añadieron los códigos 4642, 4643, 4644, 4645, 4646 y 4647, y en documentos de trabajo se asignaron denominaciones concretas a algunos de ellos.

Sin embargo, la referencia internacional que la Resolución 109/2021 declara utilizar —CIIU Rev. 4— estructura el grupo 464 «Venta al por mayor de enseres domésticos» en las clases 4641 y 4649. La estructura internacional Rev. 4 no contiene las clases 4642–4647. La clase 4649 comprende, entre otros productos, enseres domésticos, productos farmacéuticos y medicinales, perfumería y cosméticos, bicicletas y sus partes.

Fuentes de contraste:
- [Resolución 109/2021, GOC-2021-1031-O130](https://www.cibercuba.com/s/gacetaoficial/pdf/goc-2021-o130.pdf#page=17): aprueba la nomenclatura cubana y declara su correspondencia con CIIU Rev. 4; encarga a ONEI publicar el nomenclador completo.
- [CIIU Rev. 4 en español, Naciones Unidas](https://unstats.un.org/unsd/classifications/Econ/Download/In%20Text/ISIC_Rev_4_publication_Spanish.pdf): estructura y notas explicativas de las clases 4641 y 4649.
- [CIIU Rev. 4 en español, CEPAL](https://statistics.cepal.org/repository/cou-mip/Docs/Documentacion/ISIC_Rev4_Spanish.pdf): estructura detallada y correspondencia de las clases.

## 2. Qué significa y qué no significa

Este contraste **no basta por sí solo para declarar jurídicamente inexistentes** los códigos 4642–4647 en la nomenclatura cubana: la ONEI pudo introducir desgloses o adaptaciones nacionales. Pero sí demuestra que no se deben validar esas clases ni sus denominaciones tomando como única referencia la CIIU Rev. 4.

En particular:
- La denominación «4645 — venta al por mayor de productos farmacéuticos y medicinales» no queda respaldada por la estructura internacional Rev. 4 consultada; esos productos aparecen comprendidos en la clase 4649 de esa clasificación.
- La denominación «4646 — venta al por mayor de otros productos domésticos» tampoco queda respaldada como clase independiente por la estructura internacional Rev. 4.
- Las denominaciones atribuidas a 4642, 4643, 4644 y 4647 deben verificarse igualmente en el nomenclador cubano original.
- No se debe inferir que la inclusión en el catálogo de PymeCore habilita la comercialización de productos farmacéuticos, medicinales o cualquier otra mercancía regulada.

## 3. Tratamiento provisional en PymeCore

Hasta recuperar y cotejar el fichero íntegro publicado por ONEI:

1. Mantener los códigos 4642–4647 en el registro de decisiones del promotor como **solicitudes pendientes de validación**, no como códigos CNAE confirmados.
2. No utilizar las denominaciones actuales de esos códigos en un proyecto de estatutos, solicitud administrativa o documento que se presente como definitivo.
3. No eliminar silenciosamente la decisión del promotor: cualquier modificación del catálogo debe conservar trazabilidad y requerir validación.
4. Comprobar si el nomenclador cubano contiene desgloses nacionales adicionales y documentar la página, hoja, fila o registro oficial que los acredita.
5. Si la fuente ONEI confirma que no existen esos códigos, proponer al promotor su retiro y la reclasificación de las mercancías en las clases cubanas correctas.

## 4. Acción necesaria para cerrar la incidencia

Obtener el fichero CNAE directamente de ONEI o una copia oficial verificable. Comparar los códigos 4641, 4642, 4643, 4644, 4645, 4646, 4647 y 4649, junto con sus denominaciones, notas de inclusión y exclusión. Registrar el resultado en el informe de control documental y corregir la matriz y el perfil empresarial solo después de esa comparación.

**Conclusión:** los códigos 4642–4647 y las denominaciones asignadas en el borrador quedan en estado **no verificado / pendiente de cotejo con ONEI**. No se certifican ni se declaran inexistentes hasta consultar la nomenclatura cubana original.

## 5. Comprobación adicional del material CNAE conservado en PymeCore

El 3 de diciembre de 2026 se examinó el archivo extraído que forma parte del propio repositorio:

- Archivo: `docs/13-extraccion-documental/cnae-extraido/CNAE PRELIMINAR.csv`
- Tipo de registro revisado: filas cuyo nivel es `Clase` y cuyo código corresponde al grupo 464.
- Resultado: el fichero contiene registros de clase para **4641** y **4649**. No contiene registros de clase para **4642, 4643, 4644, 4645, 4646 ni 4647**.
- Las notas explicativas de 4641 incluyen prendas de vestir, textiles y calzado.
- Las notas explicativas de 4649 incluyen, entre otros, muebles de uso doméstico, aparatos domésticos y electrónicos de consumo, iluminación, vajilla, cristalería, productos farmacéuticos y medicinales, perfumería, cosméticos, bicicletas y sus partes.

Este resultado constituye evidencia directa de lo que contiene el libro preliminar de PymeCore y es coherente con la estructura CIIU Rev. 4. No convierte el libro en fuente oficial ni demuestra por sí solo que no exista una adaptación posterior o un desglose nacional distinto publicado por ONEI.

### Reclasificación técnica provisional de los alcances solicitados

| Alcance comercial que motivó la solicitud | Clase que aparece en el material CNAE preliminar | Observación |
|---|---|---|
| Prendas de vestir y calzado (solicitud 4642) | 4641 | La descripción y las notas de 4641 incluyen prendas y calzado. |
| Aparatos eléctricos de uso doméstico (solicitud 4643) | 4649 | Las notas de 4649 incluyen aparatos domésticos y electrónicos de consumo. |
| Vajilla y cristalería (solicitud 4644) | 4649 | Las notas de 4649 incluyen artículos de vajilla y cristalería. |
| Productos farmacéuticos y medicinales (solicitud 4645) | 4649 | La nota de 4649 los menciona expresamente; su ejercicio continúa sujeto a regulación sanitaria. |
| Otros productos domésticos (solicitud 4646) | 4649, según el producto | «Otros productos domésticos» no es una habilitación ilimitada; hay que comprobar las notas de inclusión/exclusión por mercancía. |
| Muebles, alfombras y aparatos de iluminación (solicitud 4647) | 4649, según el producto | Las notas de 4649 incluyen muebles de uso doméstico y equipo de iluminación; verificar alfombras y demás artículos en la nota completa. |

**Criterio provisional:** no utilizar 4642–4647 como códigos CNAE confirmados. Para el objeto comercial pretendido, estudiar las clases 4641 y 4649 que sí aparecen en el fichero del proyecto, sin que ello suponga autorización sanitaria o comercial para los productos regulados. La correspondencia final debe cotejarse con el nomenclador oficial de ONEI y con las notas completas de cada clase.

## 6. Comprobación de los 32 códigos seleccionados contra el CSV preliminar

Se amplió la revisión a todos los códigos del catálogo de 32 actividades. En los registros de tipo `Clase` del archivo `CNAE PRELIMINAR.csv` se identificaron **399 códigos de clase distintos**. De los 32 códigos seleccionados por el promotor:

- **26 aparecen** como registros de clase en el CSV preliminar.
- **6 no aparecen**: 4642, 4643, 4644, 4645, 4646 y 4647.

Los otros 26 que sí aparecen son: 4630, 4641, 4649, 4651, 4652, 4653, 4659, 4661, 4663, 4690, 4711, 4719, 4774, 4781, 4782, 4789, 4510, 4530, 4540, 4923, 5210, 5224, 5320, 4321, 4322 y 4329.

La comprobación se realizó sobre filas de nivel `Clase`, no sobre cualquier mención del código en notas explicativas. Es una validación de presencia en el archivo preliminar del proyecto; no certifica la vigencia ni la oficialidad de ese libro.
