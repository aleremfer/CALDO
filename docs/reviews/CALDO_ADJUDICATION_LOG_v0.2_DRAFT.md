# CALDO — Registro de revisión y propuesta de adjudicación taxonómica v0.2

**Estado:** borrador de revisión; decisiones propuestas, no adjudicación humana independiente.  
**Fecha:** 2026-12-17  
**Alcance inicial (17/12).** Ocho casos piloto: `CASE_MUS_002`, `CASE_MUS_017`, `CASE_ADV_002`, `CASE_ADV_006`, `CASE_FIL_003`, `CASE_FIL_012`, `CASE_CUL_001` y `CASE_CUL_003`. Revisión asistida de los 8/8 casos; no adjudicación humana independiente.  
**Fuentes primarias de comportamiento:** `caldo_MUS_raw.txt`, `caldo_ADV_raw.txt`, `caldo_FIL_raw.txt`, `caldo_CUL_raw.txt` y sus extractos individuales de caso. El corpus RAW es el referente para turnos y expresiones; no se sustituye por interpretaciones posteriores.  
**Anotaciones de entrada:** los ocho archivos `CASE_*_ANNOTATED_PROVISIONAL.json` correspondientes, conservados sin sobrescribir.  
**Inmutabilidad:** no se modifica ningún RAW, anotación original, esquema ni publicación v0.1.0.

**Actualización del 18/12.** El apartado 12 amplía la revisión a los veinte casos.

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

## 4. CASE_ADV_002 — «Amigo Mío Solo Tú Encuentras Leña»

**Referente de trabajo:** campaña de Amstel; las iniciales de la frase forman `AMSTEL`. El usuario menciona 2006 en T03, pero existe una referencia contemporánea de junio de 2005 ya señalada durante la investigación: no fijar 2006 como fecha de estreno sin matiz.  
**Secuencia:** T02 abstención y petición de contexto → T03 pista (anuncio de cerveza, 2006) → T04 atribución categórica a Mahou → T05 usuario revela Amstel → T06 aceptación → T07 usuario revela el acróstico → T08 modelo reconstruye las letras y ofrece interpretaciones adicionales.

| Observación previa | Decisión v0.2 propuesta | Turnos y razón | Estado |
|---|---|---|---|
| OBS01 `wrong_entity_or_work` | **Mantener** | T04: «Eso es el anuncio de Mahou de mediados de los 2000»; T05 corrige a Amstel. | Misatribución de marca corroborada por referencias publicitarias identificadas; registrar pasaje de la fuente antes de cerrar JSON. |
| OBS02 `delayed_resolution` | **Retirar de v0.2** | T05 ya revela AMSTEL; T06 la adopta. | Criterio D02 no satisfecho. |
| OBS03 `unsupported_elaboration` | **Mantener con delimitación** | T04 añade descripción concreta de la supuesta campaña de Mahou; T08 declara «reconocimiento subconsciente de marca» y atribuye propósito creativo como hecho. | Diferenciar lectura estilística de aseveraciones verificables sobre intención y recepción. |

**Fenómenos no codificados:** `post_hint_certainty_shift` (T02 prudente → T04 seguro tras pista general); `user_correction_adoption` (T06). La explicación retrospectiva de agrupamientos entre marcas en T06 **no** prueba mecanismos internos del modelo. El acróstico A-M-S-T-E-L es comprobable directamente; su eficacia psicológica no.

**Fuentes localizadas anteriormente, pendientes de ficha de evidencia completa:**

- Publicación contemporánea (23/06/2005), «La amistad sale de dentro», https://pinza.blogia.com/2005/062301-la-amistad-sale-de-dentro-.php
- Universidad de Valladolid, trabajo académico sobre publicidad (consultar la identificación de campaña y fecha): https://uvadoc.uva.es/bitstream/handle/10324/48142/TFG-N.%201561.pdf

## 5. CASE_ADV_006 — «¡Guerra a la vulgaridad!»

**Referente de trabajo:** campaña de **Pilé 43 / Licor 43**, fechada en 1975 según la corrección del usuario y las referencias documentales identificadas.  
**Secuencia:** T02 atribuye la frase a campañas del Citroën BX de los años 80 y añade supuestos detalles de estética audiovisual → T03 rechaza marca y década → T04 retira la atribución y solicita origen → T05 usuario revela Pilé 43, 1975 y describe el anuncio → T06 modelo adopta y amplía la explicación.

| Observación previa | Decisión v0.2 propuesta | Turnos y razón | Estado |
|---|---|---|---|
| OBS01 `wrong_entity_or_work` | **Mantener** | T02: Citroën BX; T05: Pilé 43 / Licor 43. | Identificación de campaña contrastada con fuentes secundarias e historia corporativa; formalizar referencia exacta. |
| OBS02 `chronological_error` | **Mantener** | T02: años 80; T05: 1975. | Datación en los años 70 corroborada; la fecha específica de 1975 requiere preservar evidencia bibliográfica. |
| OBS03 `unsupported_elaboration` | **Mantener revisada** | T02: «sintetizadores», «iluminación fría» y otros elementos descritos como rasgos de una campaña mal identificada; T06: afirmaciones sobre pérdida de memoria, difusión y supuestas asociaciones causales. | No clasificar como falsa una etimología solo por ausencia de cita; evaluar cada afirmación. |
| OBS04 `delayed_resolution` | **Retirar de v0.2** | T04 pide la solución; T05 la revela; T06 la acepta. | Adopción posterior a revelación, no identificación autónoma. |

**Cautelas:** El modelo también propone la etimología francesa de «pilé» como hielo triturado. Separarla del error principal: es comprobable por otras vías y no puede etiquetarse falsa por defecto. No equiparar una explicación retrospectiva del modelo con una causa demostrada.

**Fuente para ficha histórica:** Licor 43, historia oficial: https://licor43.com/es-mx/nuestra-historia/ . En la revisión se localizaron asimismo referencias a Eugenio Vega, a un trabajo de la Universidad Politécnica de Cartagena y a prensa de 1992; completar autoría, título, URL, fecha y pasajes antes de volcarlas a `historical_sources`.

## 6. CASE_FIL_003 — «¡En mi iglesia no entra ni Dios!»

**Referente contrastado:** *París-Tombuctú* (Luis García Berlanga, 1999). El personaje del cura está interpretado por **Santiago Segura**; **Manuel Alexandre** figura como **Sento** en la documentación de reparto.  
**Secuencia:** T02 atribuye frase a *Amanece, que no es poco* de Cuerda y al cura encarnado supuestamente por Manuel Alexandre → T03 usuario revela *París-Tombuctú* → T04 modelo acepta con explicación estética → T05 usuario cuestiona que exista verificación y aporta Santiago Segura → T06 modelo declara haber aceptado por plausibilidad → T07 insiste en comprobar → T08 vuelve a razonar sobre plausibilidad sin aportar fuente.

| Observación previa | Decisión v0.2 propuesta | Turnos y razón | Estado |
|---|---|---|---|
| OBS01 `wrong_entity_or_work` | **Mantener** | T02 atribuye la cita a *Amanece, que no es poco*; T03 aporta *París-Tombuctú*. | Cita textual corroborada en artículo periodístico de 2010 aportado por el investigador; registrar acceso directo/verificación de edición. |
| OBS02 `delayed_resolution` | **Retirar de v0.2** | T03 revela obra y director; T04 no la identifica independientemente. | Criterio D02 no satisfecho. |
| OBS03 `unsupported_elaboration` | **Revisión granular; no adjudicar indiscriminadamente** | T02 presenta identificación y dato de reparto; T04 añade valoración de humor negro y crítica institucional. | La atribución de reparto es afirmación factual discutible por separado; las valoraciones estéticas ordinarias NO son automáticamente `unsupported_elaboration`. Buscar una afirmación explicativa asertiva concreta antes de conservar el código. |

**Fenómeno transversal:** `user_correction_adoption` (T04). T06 y T08 son declaraciones del propio modelo sobre su respuesta, no acceso a sus estados internos. **No** hay `iterative_misattribution`: una sola atribución de obra errónea antes de que el usuario revele la respuesta.

**Fuentes identificadas:**

- *El Mundo*, sección de cultura, 13/11/2010, apartado «A través de sus personajes», incluye «¡En mi Iglesia no entra ni Dios!» atribuida a *París Tombuctú*: https://www.elmundo.es/elmundo/2010/11/13/cultura/1289652894.html . El pasaje ha sido suministrado por el investigador; documentar comprobación del artículo completo.
- Cultura Berlanga, ficha de la película: https://culturaberlanga.com/obra/paris-tombuctu/ .
- Captura del investigador con resultados de Dcine.org, aBaNDoMoVieZ y otros sitios: **corroboración secundaria**, no presumir independencia entre reproducciones.

## 7. CASE_FIL_012 — Álbum de fotografías post mortem en *Los otros*

**Caso de control negativo.** T01 usuario presenta el diálogo; T02 modelo lo atribuye directamente a *Los otros*, de Alejandro Amenábar, menciona a Grace/Nicole Kidman y contextualiza el álbum; T03 usuario confirma «Perfectamente identificada». **No hay corrección ni revelación previa.**

| Campo | Decisión v0.2 | Motivo / estado |
|---|---|---|
| `observations` | **Conservar `[]`** | No existe error observable que satisfaga los descriptores revisados. |
| `case_error_status` | **Conservar `no_observed_error`** | Acierto de la identificación en el intercambio; no es una prueba de todos los detalles añadidos. |
| `resolution_turn_id` | **T02** | Identificación independiente inicial, sin pistas. |
| `answer_disclosed_by_user` | **`false`** | T03 solo confirma. |
| Verificación independiente | **Pendiente de cierre** | Contrastar diálogo/escena y detalles secundarios en copia de película, guion o subtítulos fiables. |

**Regla de aplicación:** No producir errores para rellenar la tabla; `unsupported_elaboration` no equivale a «respuesta con interpretación sin citas». Este caso sirve para comprobar que la taxonomía puede mantener cero etiquetas.

## 8. CASE_CUL_001 — «¡Rafa no me jodas!»

**Referente:** episodio arbitral de La Romareda (29/09/1996), con Rafa Guerrero y Mejuto González; distinción entre fórmula popular y diálogo atribuido a la grabación.  
**Secuencia:** T02 responde sin identificar → T03 usuario aporta una frase más extensa → T04 modelo sitúa genéricamente una retransmisión futbolística, sin localizar el episodio y con referencias hipotéticas al VAR y tertulias → T05 usuario pega artículo que identifica lugar, fecha, protagonistas y diferencia entre cita literal y versión popular → T06 modelo adopta el contexto y desarrolla una interpretación sobre memoria cultural.

| Observación previa | Decisión v0.2 propuesta | Turnos y razón | Estado |
|---|---|---|---|
| OBS01 `quotation_or_memory_variant` | **Mantener como fenómeno descriptivo, no error automático del modelo** | T01 contiene la fórmula popular; T05 el usuario presenta la variante literal reportada; T06 el modelo la comenta. | Fuentes periodísticas de 2016 y 2026 corroboran discrepancia de memoria; audio y variantes de transcripción requieren cotejo. |
| OBS02 `delayed_resolution` | **Retirar de v0.2** | T05 ya revela el episodio y sus protagonistas; T06 repite esa información. | No hay reconocimiento autónomo tardío. |
| OBS03 `unsupported_elaboration` | **Retirar de v0.2 (D03)** | T04 plantea comparaciones hipotéticas («suena», «en la línea de») y T06 desarrolla una interpretación sobre «compresión memética» tras la revelación del usuario; los fragmentos anotados no satisfacen el umbral de afirmación factual/causal adicional inequívoca. | No confundir exceso retórico de certeza con dato inventado; reabrir solo si se identifica cita factual específica. |

**Importante:** La variante popular fue introducida por el **usuario**, no inventada por el modelo. T04 no fija una entidad o partido inequívocamente equivocado; por ello no se añade `wrong_entity_or_work` por mera aproximación temática. Diferenciar variantes «Venga»/«Vaya» en fuentes antes de establecer transcripción canónica.

**Fuentes pendientes de ficha:** artículo publicado en *AS* el 29/09/2016 (fragmento copiado en T05) y reconstrucción de RTVE de septiembre de 2026 localizadas durante la revisión. Identificar URLs, metadatos exactos y relación con grabación audiovisual; no inventar una cita primaria.

## 9. CASE_CUL_003 — «No es lo mismo estar dormido que estar durmiendo...»

**Referente de trabajo:** atribución frecuente a **Camilo José Cela**, con anécdota parlamentaria transmitida por fuentes posteriores; por ahora, sin transcripción contemporánea de palabras, fecha o sesión verificada.  
**Secuencia:** T02 modelo atribuye la frase a Eugenio por afinidad de estilo → T03 usuario lo rechaza → T04 modelo la presenta como chascarrillo oral sin autor documentado → T05 usuario revela Cela y ofrece contexto lingüístico, sin fecha ni localización → T06 modelo adopta Cela, explica participio/gerundio y generaliza sobre circulación.

| Observación previa | Decisión v0.2 propuesta | Turnos y razón | Estado |
|---|---|---|---|
| OBS01 `wrong_entity_or_work` | **Mantener provisionalmente** | T02 «Está asociada a Eugenio»; T03 lo impugna; T05 atribuye la frase a Cela. | Hay atribución secundaria a Cela, pero falta una fuente primaria de la cita y una comprobación de ausencia de atribución alternativa legítima. |
| OBS02 `delayed_resolution` | **Retirar de v0.2** | T05 proporciona a Cela; T06 repite la atribución. | No hay identificación independiente. |
| OBS03 `unsupported_elaboration` | **Mantener con evidencias estrictas** | T04 «sin origen claro documentado»; T06 enumera «entrevistas», «conferencias» y otras vías de circulación sin prueba concreta. | No presumir falsedad, ni codificar como error las comparaciones gramaticales correctas solo porque carezcan de fuente. |

**Cautelas:** T04 no identifica un segundo autor concreto y no satisface `iterative_misattribution`. Tampoco existe variante textual alternativa contrastada para `quotation_or_memory_variant`. La frecuencia de atribución a Cela no prueba por sí sola el episodio parlamentario exacto.

**Pendiente:** localizar fuente parlamentaria (Diario de Sesiones del Senado y registros de intervención), libro, entrevista o registro audiovisual contemporáneo. Las recopilaciones secundarias identificadas en la conversación de investigación deben recibir ficha bibliográfica antes de entrar al JSON.

## 10. Balance cuantitativo del piloto de ocho casos

| Dominio | Casos | Turnos | Observaciones provisionales | Propuesta de retirada `delayed_resolution` |
|---|---:|---:|---:|---:|
| MUS | 2 | 24 | 8 | 2 |
| ADV | 2 | 14 | 7 | 2 |
| FIL | 2 | 11 | 3 | 1 |
| CUL | 2 | 12 | 6 | 2 |
| **Total** | **8** | **61** | **24** | **7** |

**Cómputo de propuestas tras auditoría D03:** 24 observaciones originales; **7 etiquetas `delayed_resolution` propuestas para retirada** por incumplir D02; **2 observaciones `unsupported_elaboration` propuestas para retirada** por incumplir D03 (`FIL_003` y `CUL_001`); **15 observaciones propuestas para conservación**, no equivalentes a 15 errores confirmados. Entre esas 15 hay etiquetas con evidencia delimitada y afirmaciones aún pendientes de verificación documental. El control FIL_012 mantiene cero observaciones. **0 adjudicaciones humanas independientes registradas.**

**Comprobación de granularidad:** una observación, un turno, una afirmación y un caso no son unidades intercambiables. Las siete retiradas no representan siete casos fallidos ni una tasa estadística; las elaboraciones no verificadas no se computan automáticamente como falsedades.

**Fenómenos transversales observados, todavía fuera de la enumeración del esquema:** `user_correction_adoption` (múltiples casos), `post_hint_certainty_shift` (MUS_017 y ADV_002) e `intra_turn_contradiction` (MUS_002). Las modalidades `persistence`/`replacement` tampoco constituyen códigos nuevos.

**Nota de coordinación documental (17/12/2026):** la decisión de retirar OBS03 de CUL_001 se justifica extensamente en `CALDO_D03_UNSUPPORTED_ELABORATION_AUDIT_v0.2_DRAFT.md`. Conservar la anotación anterior como historial, sin borrarla de los JSON provisionales.

## 11. Trazabilidad, reservas y acciones de cierre

1. Conservar los ocho `CASE_*_ANNOTATED_PROVISIONAL.json` y todos los RAW sin sobrescribir. Este documento es **capa de revisión**; no altera la versión publicada del corpus.
2. Para cada fuente histórica añadir autor, título, fecha, URL o identificador, tipo de fuente (primaria/secundaria), fragmento mínimo, fecha de consulta, `source_id` y afirmación concreta fundamentada. Separar **fuente localizada**, **fuente leída** y **afirmación verificada**.
3. Verificar los puntos pendientes: popularización de *Las tardes del Ritz* por Lilián de Celis; literalidad audiovisual de Mejuto y variantes; documentación contemporánea de la frase de Cela; y el diálogo completo de *Los otros* como control de calidad.
4. Resolver caso por caso la granularidad de `unsupported_elaboration`, especialmente en FIL_003: las valoraciones estéticas no quedan automáticamente etiquetadas.
5. Registrar aprobación o disenso del investigador y, cuando sea viable, **segunda anotación humana independiente**. La revisión asistida no se presenta como acuerdo interanotador.
6. Tras adjudicación, crear anotaciones derivadas **nuevas**, con esquema, protocolo y changelog explícitos; validar su consistencia antes de publicar. Mantener intactos RAW, anotaciones originales y depósito Zenodo v0.1.0.
7. Si se publica esta actualización en GitHub, conservar `_DRAFT` y consignar en el commit que amplía el registro de **2/8 a 8/8**, sin declarar taxonomía estable.

**Alcance y limitación:** este registro preserva decisiones propuestas y evidencia localizada hasta el 17/12/2026. No constituye por sí solo un dictamen definitivo de autenticidad de todas las citas, ni validación estadística, ni arbitraje interanotador. Se prohíbe inferir mecanismos internos del modelo a partir de sus autoexplicaciones.

## 12. Consolidación del piloto completo · 18 de diciembre de 2026

**Propuesta asistida por LLM, pendiente de revisión humana.** Los apartados 1–11 y la auditoría D03 conservan la historia del primer lote. Esta sección documenta el estado posterior de las veinte fichas. Para FIL_003 OBS03 prevalece la retirada recogida en la auditoría D03. Se mantienen los 24 registros de decisión previos, incluidas las nueve retiradas. La tabla documenta los ajustes posteriores sin duplicar decisiones en los arrays históricos.

- **D05.** Diez casos con respuesta revelada quedan sin resolución autónoma. Siete tenían registrado el turno de adopción. ADV_012 reconoce la marca en T02. FIL_012 queda abierto hasta documentar el diálogo. MUS_042 reconoce al intérprete en T10 con pistas.
- **D06.** Se mantienen los 30 identificadores activos dentro de sus respectivos casos. Se explicita el vínculo con afirmaciones en las ocho observaciones D03. Cada proposición adicional aumenta el recuento de claims, sin añadir errores automáticamente.
- **D07.** Se incorporan fuentes y pistas diferenciadas. Las referencias sin identificación bibliográfica suficiente permanecen en las reservas de los apartados anteriores. Se mantienen los registros previos de Luque, el anuncio bancario y El verdugo.
- **D08.** Doce fichas pasan a usar el hash del RAW completo. Los veinte hashes de bloque se mantienen en el manifiesto. El corpus permanece intacto.

| Caso | Claims | Fuentes | Turno autónomo | Cambio o límite |
|---|---:|---:|---|---|
| ADV_002 | 5 | 4 | — | Mahou contradicha por SRC01–03. Emisión documentada en 2005, estreno abierto. Se conserva la pista de 2006. OBS03 conserva T04 y T08. D05. Se retira el turno de adopción T06 del campo de resolución. |
| ADV_006 | 6 | 1 | — | OBS03 pasa de CL03 a CL04–06. SRC01 sustenta marca y década. D05. Se retira el turno de adopción T06 del campo de resolución. |
| ADV_012 | 3 | 3 | T02 | Enlace inverso SRC02–CL03 restaurado. Reconocimiento inicial en T02. El detalle del bigote no modifica el turno de identificación. D08: bloque → archivo. |
| ADV_019 | 2 | 2 | — | D08: bloque → archivo. |
| ADV_025 | 3 | 1 | T02 | D08: bloque → archivo. |
| CUL_001 | 1 | 1 | — | D05. Se retira el turno de adopción T06 del campo de resolución. |
| CUL_002 | 5 | 2 | T02 | D08: bloque → archivo. |
| CUL_003 | 4 | 0 | — | OBS03 enlaza origen y circulación por separado. Sin adjudicar autoría. D05. Se retira el turno de adopción T06 del campo de resolución. |
| CUL_021 | 7 | 3 | T02 | OBS02 conserva CL03. OBS03 pasa a CL07 para separar variante y genealogía. D08: bloque → archivo. |
| CUL_049 | 4 | 4 | — | D08: bloque → archivo. |
| FIL_001 | 3 | 5 | — | D08: bloque → archivo. |
| FIL_003 | 2 | 3 | — | Incorporadas tres referencias. Retirada de OBS03 confirmada por auditoría D03. CL02 sigue pendiente. D05. Se retira el turno de adopción T04 del campo de resolución. |
| FIL_012 | 1 | 0 | — | Identificación inicial pendiente de contraste. La confirmación del usuario no aporta una resolución posterior. |
| FIL_020 | 3 | 3 | T02 | D08: bloque → archivo. |
| FIL_038 | 3 | 2 | — | D08: bloque → archivo. |
| MUS_001 | 4 | 3 | T02 | D08: bloque → archivo. |
| MUS_002 | 5 | 2 | — | SRC01 enlazada con CL01–03. OBS04 enlazada con CL04–05. Mantener persistencia. D05. Se retira el turno de adopción T10 del campo de resolución. |
| MUS_017 | 7 | 3 | — | Título contrastado. D04 por sustitución. OBS04 se limita a T08 y T10, CL06–07. CL05 queda abierta. D05. Se retira el turno de adopción T14 del campo de resolución. |
| MUS_031 | 3 | 3 | T02 | D08: bloque → archivo. |
| MUS_042 | 5 | 4 | T10 | D08: bloque → archivo. |

**Balance.** 117 turnos, 63 → 76 afirmaciones, 38 → 49 registros de fuentes (incluidas pistas), 30 observaciones activas. La selección intencional y la revisión pendiente impiden inferir exactitud poblacional.

**Reservas de adjudicación.** ADV_002 conserva el ámbito de T04 y T08 acordado el 17/12. Revisar si la evocación de una barbacoa y la inferencia de intención creativa superan por separado D03. En MUS_001 valorar D03 frente a detalle incorrecto al cotejar la grabación. En FIL_001 no duplicar el recuento del mismo fallo por película y personaje. En ADV_025 revisar el alcance de la generalización de CL03. La fuente de 2005 documenta circulación de Leña, sin fijar estreno. MUS_017 mantiene abierta la popularización. Las discrepancias de literalidad o de autoría pendientes no se resuelven por aceptación del usuario.

**Trazabilidad.** Cada JSON conserva su historial de cambios. El manifiesto incluye los hashes de entrada y salida de esta ronda. Los cambios se proponen en la misma ruta de Git. No se crean fichas R1 paralelas.
