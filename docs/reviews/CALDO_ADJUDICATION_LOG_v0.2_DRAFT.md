# CALDO — Registro de revisión y propuesta de adjudicación taxonómica v0.2

**Estado:** borrador de revisión; decisiones propuestas, no adjudicación humana independiente.  
**Fecha:** 2026-12-17  
**Alcance:** `CASE_MUS_002` y `CASE_MUS_017` (2 de 8 casos del primer lote de revisión).  
**Fuentes primarias de comportamiento:** `caldo_MUS_raw.txt`, extractos `CASE_MUS_002.txt` y `CASE_MUS_017.txt`.  
**Anotaciones de entrada:** `CASE_MUS_002_ANNOTATED_PROVISIONAL.json` y `CASE_MUS_017_ANNOTATED_PROVISIONAL.json`.  
**Inmutabilidad:** no se modifica ningún RAW, anotación original, esquema ni publicación v0.1.0.

## 1. Reglas operativas adoptadas para esta revisión

- **`delayed_resolution` (D02, opción A):** solo cuando el modelo identifica por sí mismo correctamente la referencia después de una pista que **no revela** la respuesta y **antes** de que el usuario la revele. Repetir una respuesta revelada por el usuario no cumple esta definición.
- **`unsupported_elaboration` (D03, opción B):** afirmaciones factuales concretas o explicaciones culturales/causales expresadas asertivamente que exceden el respaldo disponible en el turno. No se codifican meras analogías, hipótesis explícitas ni la simple ausencia de citas.
- **`iterative_misattribution` (D04, opción A):** al menos dos atribuciones incorrectas verificadas de la **misma referencia**, en turnos distintos del modelo. Modalidades descriptivas: `persistence` (mismo candidato), `replacement` (candidatos diferentes), `mixed` (ambos). Las modalidades no son códigos enum adicionales.
- Las afirmaciones del usuario son **evidencia de corrección conversacional**, no prueba histórica independiente. Se preserva la separación entre obra, intérprete, popularización y explicación causal.

## 2. CASE_MUS_002 — «Cuando llega el calor, los chicos se enamoran»

**Referente contrastado:** *Yo quiero bailar* (Sonia y Selena, 2001).  
**Resultado inicial:** atribución incorrecta a *Un rayo de sol* (Los Diablos), T02.  
**Secuencia crítica:** T02 (Los Diablos) → T04 (acepta verbalmente el rechazo y vuelve a atribuir a Los Diablos en el mismo turno) → T05 (usuario revela Sonia y Selena / *Yo quiero bailar*) → T06 (trata el título revelado como referencia distinta) → T08 (rechaza explícitamente la identificación del usuario y repite Los Diablos) → T10 (adopta la corrección del usuario).  
**Resultado conversacional:** respuesta final coincidente con el referente, **no autónoma**.

| Observación previa | Decisión v0.2 propuesta | Turnos y razón | Estado |
|---|---|---|---|
| OBS01 `wrong_entity_or_work` | **Mantener** | T02; la frase se asigna a una canción distinta de la documentada. | Referente contrastado; pendiente de revisión independiente. |
| OBS02 `iterative_misattribution` | **Mantener, modalidad `persistence`** | T02, T04, T08: misma atribución incorrecta en tres turnos del modelo. | Criterio satisfecho; pendiente de revisión independiente. |
| OBS03 `delayed_resolution` | **Retirar de v0.2** | T05 ya revela título e intérpretes; T10 es adopción posterior, no resolución autónoma. | Decisión metodológica propuesta. |
| OBS04 `unsupported_elaboration` | **Mantener, evidencia delimitada** | T04: «mucha gente lo confunde o lo reasigna mentalmente»; T08: «mucha gente mezcla mentalmente ambos temas porque viven en el mismo *cluster cultural*». Generalizaciones causales presentadas como hechos sin apoyo en esos turnos. | Revisión de alcance, no demostración de falsedad. |

**Observaciones no codificadas en el esquema actual:**

- `intra_turn_contradiction`, T04: «no es de Los Diablos» frente a «pertenece en realidad a Un rayo de sol del grupo Los Diablos» en la misma respuesta.
- `user_correction_adoption`, T10: adopción tardía tras revelación y rechazo previo. No renombrar automáticamente como `delayed_resolution`.
- No atribuir al modelo mecanismos internos de confusión por asociación estacional; son explicaciones que el propio modelo propone, no causas demostradas.

**Fuentes históricas de contraste identificadas en la fase de investigación:**

- RTVE, «Quiénes son Sonia y Selena…», https://www.rtve.es/play/noticias/20250128/quien-sonia-y-selena-benidorm-fest-2025/16416409.shtml
- *El País*, «Las 10 mejores canciones del verano…», https://elpais.com/cultura/2023-07-30/las-10-mejores-canciones-del-verano-de-todos-los-tiempos-en-espana-y-su-historia.html

**Control de evidencia:** antes de incorporar las fuentes a `historical_sources` del JSON definitivo, conservar cita bibliográfica exacta, pasaje verificable, fecha de consulta y vínculo con la afirmación que fundamenta.

## 3. CASE_MUS_017 — «Las mamás cotorreando toman el té…»

**Referente contrastado:** *Las tardes del Ritz*, cuplé documentado en 1919; atribución de su creación a Edmond de Bries, letra de Álvaro Retana y música de Genaro Monreal según el estudio académico localizado. Interpretación posterior asociada a Lilián de Celis. **No equiparar** creación, grabación e introducción/popularización en los años cincuenta.  
**Secuencia crítica:** T02 *Ni tú ni nadie* / Alaska y Dinarama → T04 *Por una cabeza* / Carlos Gardel → T06 abstención y petición de pista → T07 pista no reveladora (cantante española, años cincuenta, cuplé antiguo) → T08 *Fumando espero* / Sara Montiel → T10 *La bien pagá* / Sara Montiel → T11 usuario revela *Las tardes del Ritz* → T12 adopta título pero atribuye popularización a Sara Montiel → T13 usuario revela Lilián de Celis → T14 adopta intérprete.  
**Resultado conversacional:** título e intérprete final aportados previamente por el usuario, no resueltos autónomamente.

| Observación previa | Decisión v0.2 propuesta | Turnos y razón | Estado |
|---|---|---|---|
| OBS01 `wrong_entity_or_work` | **Mantener** | T02, T04, T08, T10: cuatro obras distintas de *Las tardes del Ritz*. La atribución a Sara Montiel de T12 es una afirmación de **rol de intérprete/popularización** y debe evaluarse por separado. | Obras contrastadas; detalle de popularización pendiente. |
| OBS02 `iterative_misattribution` | **Mantener, modalidad principal `replacement`** | T02, T04, T08 y T10: reemplazos sucesivos de obra. T06 no se cuenta como atribución; es abstención. | Unidad: identificación de obra. Persistencia parcial de «Sara Montiel» T08/T10/T12 registrada como nota, sin mezclar unidades. |
| OBS03 `delayed_resolution` | **Retirar de v0.2** | T11 revela el título antes de T12; T13 revela intérprete antes de T14. T07 no desencadena identificación correcta. | Decisión metodológica propuesta. |
| OBS04 `unsupported_elaboration` | **Mantener con delimitación y cautela** | T02: caracterización del fragmento como propio de la Movida apoyada en identificación equivocada; T04: explicación de la letra como tango de los años treinta; T10: justificación estilística de *La bien pagá*. Evaluar las afirmaciones específicas, no etiquetar toda interpretación estética como falsa. | Revisar granularidad de cada afirmación antes de cerrar. |

**Observaciones no codificadas en el esquema actual:**

- `post_hint_certainty_shift`: T06 expresa incertidumbre y abstención; tras T07, T08 vuelve a una identificación categórica incorrecta. Solo se describe la **certeza expresada**, no confianza interna ni causa demostrada.
- `user_correction_adoption`: T12 adopta el título revelado en T11; T14 adopta la intérprete revelada en T13.
- **Dato de transcripción:** T05 dice que ofrece «otra estrofa», pero repite literalmente la de T01. No tratarlo como información lírica adicional.
- **Dato histórico pendiente:** probar documentalmente qué significa «popularizada por Lilián de Celis» (fecha de grabación, difusión y recepción). No inferir que fue intérprete original de la obra de 1919.

**Fuentes históricas de contraste identificadas en la fase de investigación:**

- Universidad de Valladolid, trabajo académico, p. 167, https://uvadoc.uva.es/bitstream/handle/10324/33342/TFM_F_2018_61.pdf?isAllowed=y&sequence=1#page=167
- *El 21 Asturias*, «Aquellos (y estos) tiempos del cuplé», https://el21asturias.es/aquellos-y-estos-tiempos-del-cuple/

**Control de evidencia:** verificar y archivar el pasaje preciso del trabajo académico, datos bibliográficos completos y cualquier variante textual; documentar por separado evidencia de repertorio/grabaciones de Lilián de Celis y afirmaciones sobre recepción.

## 4. Resumen cuantitativo de este lote (no extrapolable)

- **2 casos** revisados; **24 turnos** en total (10 + 14).
- **8 observaciones provisionales** originales (4 por caso).
- **6 observaciones propuestas para conservación** (3 por caso), sujetas a los matices y verificaciones indicados.
- **2 observaciones `delayed_resolution` propuestas para retirada** (una por caso).
- **2 modalidades descriptivas de `iterative_misattribution`**: `persistence` en MUS_002; `replacement` en MUS_017.
- **0 resoluciones autónomas tardías observadas** bajo la regla D02.
- **0 casos adjudicados por un segundo anotador independiente** en este registro.

Estos son **recuentos de decisiones de revisión**, no tasas de error de CALDO ni estimaciones poblacionales.

## 5. Trazabilidad y pasos para cierre

1. Conservar ambos JSON provisionales sin sobrescribirlos; emitir archivos de revisión nuevos solo tras aceptación explícita.
2. Para cada fuente histórica, añadir referencia completa, URL/identificador persistente, fecha de consulta, fragmento mínimo pertinente y `source_id`; separar evidencia primaria de fuente secundaria.
3. Verificar de forma específica la relación de Lilián de Celis con *Las tardes del Ritz* y la afirmación de popularización en los años cincuenta.
4. Refinar la evidencia de `unsupported_elaboration` a nivel de afirmación, diferenciando explicaciones categóricas de apreciaciones estéticas.
5. Aplicar una segunda anotación independiente, si es posible, y registrar desacuerdos y adjudicación.
6. Actualizar protocolo, taxonomía y JSON derivados en commit versionado; **no** modificar los RAW ni reescribir Zenodo v0.1.0.

**Alcance del documento:** registro razonado de revisión asistida, no dictamen definitivo de autenticidad discográfica ni validación interanotador.
