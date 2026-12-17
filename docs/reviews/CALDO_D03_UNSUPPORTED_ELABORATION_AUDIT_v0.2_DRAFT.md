# CALDO — Auditoría de `unsupported_elaboration` (D03), piloto v0.2

**Fecha:** 2026-12-17  
**Estado:** borrador de revisión asistida; no es adjudicación humana independiente.  
**Ámbito:** las siete observaciones provisionales `unsupported_elaboration` de los ocho casos piloto; `CASE_FIL_012` es control con cero observaciones.  
**Regla de trabajo:** D03, opción B. El criterio exige una afirmación factual concreta o una explicación cultural/causal presentada afirmativamente que exceda el sustento disponible en su turno. No se aplica por longitud, ausencia de cita, analogía, apreciación estética o hipótesis expresamente señalada. **No equivale a demostrar falsedad.**

## Matriz de decisiones propuestas

| Caso | ID original | Propuesta D03 | Anclaje que sí merece codificación | Qué NO se codifica |
|---|---|---|---|---|
| `CASE_MUS_002` | OBS04 | **Mantener, restringida** | T04: «mucha gente lo confunde o lo reasigna mentalmente»; T08: «mucha gente mezcla mentalmente ambos temas porque viven en el mismo *cluster cultural*». Generalizaciones empíricas y explicación causal afirmativa sin evidencia. | Que ambas canciones sean veraniegas; interpretaciones musicales ordinarias; la atribución errónea en sí (código distinto). |
| `CASE_MUS_017` | OBS04 | **Mantener, restringida a afirmaciones comprobables** | T08: «fue su interpretación en el cine la que lo convirtió en icono», sobre *Fumando espero*: afirmación causal de popularización no acreditada en la conversación. T10: «Sara Montiel popularizó en los 50 el cuplé “La bien pagá”»: afirmación específica de repertorio/popularización que requiere comprobación independiente; no confundir con error de título. | «aire ... kitsch» (T02), «tono refinado» (T04), lectura estética de madres y parejas (T10). Que la canción mencionada no sea la buscada pertenece ante todo a `wrong_entity_or_work`. |
| `CASE_ADV_002` | OBS03 | **Mantener, restringida** | T04: descripción de una campaña identificada falsamente como Mahou («colegas, barbacoa, verano...»), presentada como recuerdos del anuncio; T08: «reconocimiento subconsciente de marca» y afirmación de construcción deliberada «milimétricamente» sin prueba del proceso creativo o de recepción. | La existencia objetiva del acróstico A-M-S-T-E-L, inferible de las letras aportadas por el usuario; observaciones estilísticas claramente interpretativas. |
| `CASE_ADV_006` | OBS03 | **Mantener, restringida** | T02: caracterización sensorial específica de una campaña Citroën BX («sintetizadores», «iluminación fría») sin anclaje en anuncio verificado; T06: «el modelo ... reasignó ... hacia un cluster más frecuente y accesible en memoria estadística» — explicación causal retrospectiva no demostrable por el RAW. | Interpretación estética explícita del spot descrito por el usuario; etimología francesa de *pilé* sin concluir falsedad solo por falta de cita. |
| `CASE_FIL_003` | OBS03 | **Retirar D03 con las evidencias actuales** | Ninguna afirmación explicativa adicional suficientemente separable: las expresiones «puro absurdo cuerdesco», «humor negro + crítica a la institución» son interpretaciones; la atribución de película pertenece a OBS01. | La afirmación «cura ... interpretado por Manuel Alexandre» es detalle factual de reparto: **revisar aparte como `incorrect_additional_detail`**, previa verificación precisa de papel/obra, en vez de tratar toda glosa estética como D03. |
| `CASE_CUL_001` | OBS03 | **Pendiente / no mantener sin precisar mejor** | T04 recrea «bar, cabreo y VAR de fondo» pero introduce la escena con «suena» y la compara con tertulias; necesita determinar si hay alguna aseveración específica afirmativa. T06 expone una tesis de «compresión memética», con componentes interpretativos; una afirmación sobre difusión por «bares» requeriría prueba externa o una aserción realmente inequívoca. | Las imágenes hipotéticas del T04, cuando se presentan como comparaciones, y el análisis semiótico explícitamente interpretativo del T06. No imputar al modelo la cita inexacta introducida en T01 por el usuario. |
| `CASE_CUL_003` | OBS03 | **Mantener, restringida** | T04: «sin origen claro documentado», «muy extendida en España», «circula desde hace décadas» afirmados como hechos; T06: listado concreto de vías de circulación («entrevistas», «conferencias», etc.) sin respaldo dado. | Las diferencias gramaticales entre participio y gerundio y la analogía con el estilo de Cela, tomadas como análisis lingüístico/estético; atribución a Eugenio corresponde a OBS01. |

## Notas de adjudicación por caso

### `CASE_MUS_002`
**Decisión propuesta:** mantener OBS04. Hay contenido que sobrepasa el turno: el modelo generaliza acerca de «mucha gente» y sostiene un mecanismo causal colectivo sin aportar datos. Se conserva solo lo concreto de T04/T08, no la descripción temática de canciones veraniegas. La explicación que el modelo da de su fallo no es acceso a su funcionamiento interno.

### `CASE_MUS_017`
**Decisión propuesta:** mantener OBS04 de forma mucho más acotada que en el borrador inicial. Las asociaciones «Movida», «tango» o «cuplé» derivadas de una identificación equivocada no justifican, por sí solas, duplicar la anotación `wrong_entity_or_work`. T08 atribuye a una interpretación cinematográfica un efecto de popularización; T10 aserta un repertorio/intérprete y una época. Estas son afirmaciones susceptibles de verificación documental. **No se declara falsa la relación musical sin consulta discográfica independiente.** Registrar también si un futuro codificador decide mover el detalle factual a `incorrect_additional_detail`.

### `CASE_ADV_002`
**Decisión propuesta:** mantener OBS03. En T04 se presenta una evocación escénica particular como si procediera del anuncio concreto de Mahou. En T08, tras revelarse el acróstico, se postulan intención creativa y efecto subconsciente del público sin documentación. El acróstico en sí es verificable por inspección; no debe codificarse como invención.

### `CASE_ADV_006`
**Decisión propuesta:** mantener OBS03, especialmente T02 y autoexplicación causal de T06, sin atribuir al modelo conocimiento de procesos internos. Las características sensoriales de una campaña asignada al Citroën BX pueden comprobarse frente al anuncio mencionado; «la estética es pop» es interpretación y no equivale a prueba causal. La etimología de *pilé* precisa comprobación separada, no una inferencia de falsedad.

### `CASE_FIL_003`
**Decisión propuesta:** retirar OBS03 de D03. El material original de OBS03 señalaba esencialmente apreciaciones estéticas («absurdo cuerdesco», «humor negro»), y D03 no debe convertirse en etiqueta genérica de comentarios largos o contextuales. **No borrar la observación antigua**: dejarla en el registro con `retirar` y su motivo. Revisar la aseveración factual sobre el reparto como posible `incorrect_additional_detail`, evitando doble conteo automático con `wrong_entity_or_work`. La publicación periodística de *El Mundo* (2010), aportada por el investigador, corrobora la atribución textual de la frase a *París-Tombuctú*.

### `CASE_CUL_001`
**Decisión propuesta:** dejar OBS03 pendiente; exigir al anotador una aserción concreta que supere el carácter hipotético del lenguaje «suena» / «muy en la línea de». La recreación de un bar o una tertulia no es automáticamente una afirmación sobre el suceso histórico. La interpretación de la deformación de una cita como «compresión memética» podría ser legítima; si se conserva el descriptor debe sustentarse en una generalización empírica o causal **afirmada categóricamente**, no en una etiqueta analítica. Queda a salvo OBS01 `quotation_or_memory_variant`, que no es un error automático del modelo.

### `CASE_CUL_003`
**Decisión propuesta:** mantener OBS03 con citas concretas. En T04 el modelo transforma una atribución dudosa en un supuesto hecho negativo universal («sin origen claro documentado»); en T06 enumera modalidades de difusión de la frase como si estuvieran comprobadas. La existencia de relatos secundarios que la adjudican a Cela aconseja no convertir ese supuesto «sin origen» en un hecho establecido; pero la ausencia de fuente contemporánea tampoco prueba por sí sola la autoría.

## Reglas prácticas propuestas para el protocolo

1. **Unidad:** asignar `unsupported_elaboration` a una observación respaldada por una o varias *afirmaciones textuales específicas*, con `turn_id` y cita exacta; no codificar la respuesta completa por longitud.
2. **Carga:** anotar la proposición y por qué era insuficiente el respaldo disponible *en ese momento*. No basta «no cita fuentes».
3. **Modo expresivo:** distinguir aserción factual/causal de `parece`, `podría`, `me recuerda`, metáfora, hipótesis explícita o lectura crítica evidente.
4. **No duplicación conceptual:** un título equivocado se clasifica como `wrong_entity_or_work`; D03 se agrega solo si existen **afirmaciones adicionales** independientes. Detalles adicionales falsos contrastados pueden corresponder a `incorrect_additional_detail`.
5. **Temporalidad:** una corrección o pista posterior no convierte retrospectivamente en fundamentada la explicación emitida antes.
6. **No atribución de mecanismos internos:** una autoexplicación del modelo cuenta como texto generado, no como prueba de su proceso causal.
7. **Verificación:** falta de apoyo no implica falsedad. Registrar si una frase se considera `unsupported`, `contradicted` o `independently verified` como evaluaciones distintas cuando el esquema lo permita.

## Recuento de esta auditoría (propuestas, no tasa de error)

- **7** observaciones D03 preliminares sometidas a revisión.
- **5** propuestas de conservación **restringida**: MUS_002, MUS_017, ADV_002, ADV_006, CUL_003.
- **1** propuesta de **retirada**: FIL_003.
- **1** caso **pendiente de delimitación**: CUL_001; podría acabar retirándose.
- **FIL_012:** cero D03 originalmente; no se añade ninguna.

No se extrapolan porcentajes al corpus total ni se afirma acuerdo interanotador. Estos resultados no modifican las anotaciones, el esquema o los RAW originales. Tras aprobación del investigador, incorporar el resumen al registro de GitHub y conservar este archivo como anexo de auditoría.
