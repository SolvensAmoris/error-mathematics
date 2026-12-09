## 2026-12-09 — SCIENTISTTWO OUT-001: Addendum 002, conexión y curvatura discreta
- Se añadió `docs/SCIENTISTTWO_OUT-001_ADDENDUM-002.md` con el análisis algebraico de la conexión definida mediante rotaciones relativas entre marcos.
- Se demostró, bajo esa definición, la cancelación telescópica de la holonomía en ciclos cerrados.
- Se corrigió el análisis BCH: la fórmula documentada no es la expansión general de tres factores independientes, pero puede cancelar hasta segundo orden bajo el cierre telescópico local.
- Se distinguió la transformación de enlaces bajo cambios locales de marco de la conjugación de la holonomía de ciclo; no se atribuyó invariancia automática a la expresión truncada de curvatura.
- Se mantuvo pendiente el cotejo independiente de las ecuaciones con el PDF íntegro, la implementación de `L_Ω`, la cota de error y la construcción del 2-esqueleto.
- El addendum no valida ni refuta las métricas experimentales y no afirma que la fórmula se haya implementado tal como aparece en la transcripción.

## 2026-12-08 — PUBLICATION AUDIT: Microsoft source separation addendum 001
- Se añadió `docs/PUBLICATION_AUDIT_MICROSOFT_AI_SAFETY_CANT_WAIT-ADDENDUM-001.md` para corregir el alcance de la auditoría v1.0.
- Se separaron como objetos distintos el artículo web oficial firmado por Brad Smith, el white paper PDF y la captura del post atribuido a Satya Nadella.
- Se verificó que “The AI sector will not save itself” y “Self-regulation, while vital, seldom sustains public trust” aparecen en el artículo web oficial; el resultado previo de “no localizado” queda limitado al PDF consultado.
- Se inscribieron los cinco frentes resumidos en la captura de X; permalink, fecha original e integridad completa del post siguen pendientes.
- Se actualizó el mapa del README. El addendum es una corrección documental manual; no se ejecutó EPIS ni el adaptador.

## 2026-12-08 — PUBLICATION AUDIT: Microsoft, AI Safety Can’t Wait v1.0
- Se añadió `docs/PUBLICATION_AUDIT_MICROSOFT_AI_SAFETY_CANT_WAIT.md` como auditoría documental manual del PDF institucional de Microsoft.
- Se separaron 12 afirmaciones atómicas y se registraron convergencias, citas no localizadas, límites de KYC, alcance de la analogía nuclear y la propuesta graduada sobre investigación autónoma/RSI.
- Se corrigió la atribución individual a Brad Smith: no quedó establecida en el PDF consultado.
- Se clasificó la adopción de StarkCore como NO ESTABLECIDA, sin convertir ausencia de evidencia en evidencia de ausencia.
- Se registró que los incidentes descritos por Microsoft son reportados por la institución hasta cotejar sus fuentes subyacentes.
- Se documentó que la URL y captura íntegra de la publicación secundaria no fueron proporcionadas; el expediente no certifica su autoría ni contexto.
- Se aclaró que el expediente fue elaborado manualmente: no hubo importación ni ejecución del adaptador EPIS, y no se emitieron eventos EPIS.
- Se actualizó el mapa del README. La implementación del adaptador y la prueba adversarial permanecen pendientes.


## 2026-12-08 — CASE STUDY: Google DeepMind, AI Agents Can Self-Govern v0.1
- Se añadió docs/CASE_STUDY_DEEPMIND_AI_AGENTS_SELF_GOVERN.md como estudio de caso independiente; no se modificó el expediente METR ↔ Anthropic ni las definiciones fundacionales.
- Se contrastó la ficha inicial con arXiv:2612.07908v1 y se precisó el diseño: 100 agentes, 71 problemas, dos modelos, 37 condiciones y 213 ejecuciones reportadas.
- Se corrigió la lectura del resultado del 75 %: la gobernanza entre pares resiste explotadores no coordinados, pero falla ante coaliciones coordinadas del 75 % en las semillas reportadas.
- Se precisó que los agentes proponen cambios al filtro de palabras clave del verificador; no reciben una facultad general para modificar arbitrariamente Lean o la infraestructura.
- Se incorporaron la captura de jurados, el papel de jurados independientes y el incidente de suplantación de identidades de una versión piloto excluida de los resultados principales.
- Se clasificó la reproducibilidad independiente como NO ESTABLECIDA; el preprint publica prompts y detalles, pero no se verificó código completo público ni réplica externa.
- Se mantuvo la distinción AGENCY ≠ AUTHORITY como lectura conceptual, no como resultado que demuestre legitimidad constitucional.
- El caso permanece BORRADOR AUDITADO / VERIFICACIÓN ABIERTA; no es una especificación normativa ni una implementación StarkCore.

# Registro de cambios

## 2026-12-07 — CASE STUDY: ScientistTwo v0.6
- Se inspeccionó el texto completo accesible del PDF OUT-001 (Cartan-DEC-MiAE): benchmark TEDBench, 369,740 estructuras de entrenamiento, 965 clases, TEDBench test 46,218, CATH 4.4 externo 27,638.
- Se separaron baseline (Vanilla-MAE from scratch) y referencia/calibración (MiAE-B público, Hayes et al. 2025).
- El cotejo con Chen et al. (2026a), ICML 2026, confirma una huella compartida específica TEDBench/MiAE/CATH 4.4; el PDF no cita a Chen et al. (2026a) en su bibliografía.
- Se actualizó el enlace a MATCHED_STRONG_BENCHMARK_SIGNATURE / SOURCE_PROBLEM_UNCONFIRMED; no se elevó a EXPLICIT.
- Se documentó que l1Ha/cartan-dec-miae es una reimplementación independiente, no el código oficial.
- Los intentos de abrir OUT-002–OUT-009 no devolvieron texto PDF accesible; OUT-002–OUT-086 siguen pendientes de inspección individual.
- Se añadieron A27–A30, D11 y la ficha OUT-001; se actualizó el catálogo, README y CHANGELOG.

## 2026-12-07 — CASE STUDY: ScientistTwo v0.5
- Se inspeccionó el repositorio público `scientist-two/scientist-two.github.io`: 86 PDFs en ocho carpetas por dominio; el árbol consultado no contiene un manifiesto de procedencia independiente.
- Se inspeccionó el objeto `paperData` del `index.html`: los 86 registros exponen `label` y `file`, sin `problem_id`, `reference_id`, `execution_id` ni clave de origen.
- Se examinó `Health_Cartan-DEC-MiAE.pdf`: el tema de estructura y clasificación de pliegues proteicos coincide fuertemente con la referencia ICML 2026 Spotlight `Protein Fold Classification at Scale: Benchmarking and Pretraining`.
- Se registró ese enlace como MATCHED (TEMÁTICO; NO EXPLÍCITO); no se infirió un vínculo de procedencia ni se extrapoló a los otros 85 PDFs.
- Se añadieron A23–A26, D10 y la sección 8.3. La trazabilidad individual permanece incompleta.\n- Se creó `docs/SCIENTISTTWO_OUTPUT_CATALOG.md` con los 86 registros publicados, rutas de PDF, dominios y claves locales OUT-001–OUT-086; las claves no se presentan como IDs originales.

## 2026-12-07 — CASE STUDY: ScientistTwo v0.4
- Se incorporó el desglose de la tabla 3: ICLR 4/5, NeurIPS 33/38 e ICML Spotlight 49/64; la diferencia agregada es 1, 5 y 15, respectivamente (21 en total).
- Se registró que el Apéndice A.1 enumera por título los 107 artículos de referencia en las tablas 12–14.
- Se registró el inventario agregado del sitio: 86 salidas distribuidas en ocho dominios (15, 24, 14, 5, 10, 3, 9 y 6). Los dominios de salida no constituyen claves de unión con las cohortes de entrada por conferencia.
- Se actualizó la trazabilidad a COHORT_COUNTS_VERIFIED / RECORD_LEVEL_MAPPING_INCOMPLETE: el desglose de los 21 es agregado, no individual; sus identidades y causas siguen sin establecerse.
- Se añadieron A21–A22 y D9, y una sección de reconstrucción agregada por cohorte.
- No se infirió una correspondencia 1-a-1 entre referencias de entrada y PDFs generados.

## 2026-12-07 — CASE STUDY: ScientistTwo v0.3
- Se reconstruyó el criterio operativo `Good`/`Bad`/`Engineer` descrito en §3.2 del preprint: una idea se escala tras superar consistentemente el baseline en el subconjunto; agotado el presupuesto sin alcanzar `Good`, se descarta como `Bad`.
- Se precisó que la tabla 4 reporta la media de 25.2 % y la mediana de 7.7 % sobre 86 casos exitosos, no sobre los 107 problemas de entrada.
- Se acotó el procedimiento de extracción repetida con Gemini 3.6 Flash a la comparación de la tabla 4, sin generalizarlo a todo el artículo ni tratarlo como reproducción independiente.
- Se separaron las unidades `problema de entrada`, `ejecución`, `artículo generado` y `PDF de catálogo`; la coincidencia 86/86 no se acepta como identidad referencial.
- Se registró que el artículo no desglosa individualmente los 21 casos restantes entre fallo técnico, no-superación del baseline o exclusión metodológica.
- Se declaró INCOMPLETA la trazabilidad 107→86 hasta disponer de un crosswalk explícito problema→ejecución→código/logs→artículo.
- No se imputaron ganancias cero a los 21 casos ni se afirmó una réplica independiente.

# Registro de cambios

## 2026-12-07 — CASE STUDY: ScientistTwo v0.1
- Se añadió `docs/SCIENTISTTWO_CASE_STUDY.md` como expediente documental preliminar, separado de las especificaciones normativas.
- Se inventariaron el preprint arXiv:2609.19644, el sitio del proyecto y la captura secundaria de X.
- Se separaron la revisión simulada mediante agentes IA, la evaluación con dos revisores automatizados y la evaluación humana reportada de 33 manuscritos por nueve revisores.
- Se bloqueó la equivalencia entre tasas de aceptación de evaluadores automatizados y aceptación editorial formal en ICLR, ICML o NeurIPS.
- Se registraron límites sobre el alcance ML, la definición humana del problema, la base de 107 tareas, el promedio de mejora, las auditorías de integridad y la reproducción externa.
- Se actualizó el mapa del repositorio y la referencia a la versión v0.4 del caso METR ↔ Anthropic.
- El caso ScientistTwo permanece BORRADOR AUDITADO / VERIFICACIÓN ABIERTA; no se afirma validación independiente.

## 2026-12-07 — CASE STUDY: METR ↔ Anthropic v0.2
- Se añadió `CASE_STUDY_METR_ANTHROPIC.md` como estudio de caso empírico provisional, separado de las especificaciones normativas.
- Se distinguieron tres relaciones que no deben fusionarse: revisión documental de riesgos (F3), evaluación de aceleración de I+D con alto acceso pero sin acceso pleno de empleado (F2), y programa de evaluadores integrados anunciado por Anthropic (F1).
- Se corrigió la atribución de los derechos de publicación: los términos de F2 no se trasladan al programa integrado F1.
- Se verificó directamente en `We Must Pace the Frontier, Part 2` el contenido de los cinco principios, el experimento de 14 días y el retraso de seis semanas; se aclaró que no se detuvo la I+D interna de menor escala.
- Se incorporaron las condiciones contractuales de F2, la cronología de redacciones, los límites de acceso, la cancelación de la verificación de asignación de cómputo, los conflictos de interés, el uso de Claude y las presiones informales descritas por METR.
- Se añadió la política general F4 de METR sobre restricciones contractuales y derecho a divulgar esas restricciones.
- Se mantuvo A-DIST-001 como candidata pendiente de validación, fuera de la especificación de StarkCore.
- El expediente permanece BORRADOR AUDITADO / NO CERRADO; no se afirma generalización a otros laboratorios ni validación normativa.

## 2026-11-30 — HYP-001: primer caso histórico, Biblioteca de Alejandría
- Se abrió `HYP-001-ALEXANDRIA-LIBRARY-IDENTITY.md` como hipótesis histórica exploratoria y no confirmada sobre continuidad institucional, traslado material, colección sucesora y atribución retrospectiva.
- Se creó `EVD-001-ALEXANDRIA-SOURCE-REGISTER.md` para separar testimonios primarios, interpretaciones secundarias, estados de cotejo y dependencias textuales.
- Se añadió `docs/ALEXANDRIA-DAG-v1.md`, grafo epistemológico que separa fuentes, afirmaciones, interpretaciones, hipótesis y estados provisionales.
- Se añadió `docs/ALEXANDRIA-SUBSTACK-DRAFT.md`, borrador editorial que mantiene explícitos los límites del expediente.
- Se registró la distinción entre Orosio 6.15.31 (libros en edificios próximos durante la guerra de César) y 6.15.32 (armarios en templos vaciados en el tiempo de Orosio).
- Se incorporó la observación de Rohmann 2020 sobre la lectura manuscrita de Séneca (40.000) y la enmienda moderna a 400.000 basada en Orosio; no se cuenta como corroboración independiente.
- Se añadió la línea de Rohmann 2020 sobre la posible continuidad del Museion hasta 391, diferenciándola de la tesis desarrollada en 2022.
- Se marcó la evaluación de Swete sobre Tertuliano como referencia pendiente de cotejo de página y contexto.
- No se modificaron las definiciones fundacionales de Matemáticas del error ni se afirma que el marco sea una metodología histórica validada. HYP-001 permanece NO RESUELTA.

## 2026-11-25 — Piloto de indicadores sintéticos MIOD-001
- Se añadió `EXPERIMENTS/MIOD-001-WATER/SYNTHETIC/` con una implementación reproducible en NumPy de correlación de Pearson y distancia-correlación muestral sesgada, generadores sintéticos C0-C6, calibración nula con el mismo proceso generador de datos (DGP), evaluación con datos reservados, métricas de confusión y pruebas unitarias.
- Se corrigió C6 para comparar dos mecanismos no lineales pares distintos, X² y X⁴, cuyas correlaciones de Pearson poblacionales con X simétrica son cero; la dCor se evalúa, no se presupone que los distinga.
- Se calibraron umbrales con pares de muestras independientes del mismo proceso generador y se reservaron flujos de semillas separados para la evaluación.
- Piloto completado: n=250, 200 réplicas de calibración y 200 de evaluación por condición, semilla 20261125; 7 pruebas unitarias aprobadas. FPR de Cnull=4%; detección de C6: Pearson 4%, dCor 31%.
- Se registraron métricas e interpretación en `SYNTHETIC/pilot_summary.json`. La ejecución más grande (n=500 y 1,000 réplicas) excedió la ventana de ejecución disponible y no se incluyó.
- Evaluación únicamente de indicadores sintéticos. No valida la física del agua; el protocolo físico MIOD-001 v0.1 permanece sin cambios.

## 2026-11-25 — Incertidumbre de medición MIOD-001
- Se añadió `EXPERIMENTS/MIOD-001-WATER/MEASUREMENT_UNCERTAINTY.md`, una nota metodológica preliminar para evaluar e informar incertidumbre por canal medido directamente.
- Se distinguieron los métodos de evaluación Tipo A y Tipo B; se aclaró la dispersión de lecturas individuales frente a la incertidumbre de una media.
- Se añadieron precauciones sobre autocorrelación en series temporales, modelos condicionales de resolución/especificación, contribuciones de calibración, covarianza y propagación de incertidumbre.
- Los presupuestos numéricos de incertidumbre quedan pendientes de identificar el aparato, sensores, ajustes de adquisición y evidencia de calibración.
- La nota se marcó BORRADOR / NO PREREGISTRADA. El protocolo principal MIOD-001 v0.1 permanece sin cambios.

## 2026-11-23 — Línea de investigación Da Vinci Bridge
- Se añadió DB-004, el teorema de retorno de prefijos en grupos finitos: una secuencia de |G| elementos de un grupo finito G contiene un bloque consecutivo no vacío cuyo producto ordenado es la identidad.
- Se verificó el argumento para grupos no abelianos; la demostración usa productos de prefijos, conteo finito, asociatividad e inversos, pero no conmutatividad.
- Se conectó DB-004 con DB-002 al identificar el grupo cíclico Z/nZ como caso aditivo particular.
- Se añadió un contraejemplo en un monoide finito que muestra que la repetición de productos de prefijos no basta sin inversos.
- Se registró la precisión de la cota uniforme de longitud mediante un generador repetido m−1 veces en C_m.
- Se localizó un antecedente publicado directo en Alford, Granville y Pomerance, sección 2; DB-004 se clasificó como generalización estructural/reconstrucción, no como teorema nuevo.
- No se afirma novedad matemática ni un reemplazo independiente del conteo finito.

## 2026-11-23 — Línea de investigación Da Vinci Bridge (pilotos iniciales)
- Se añadió el método de ensamblaje de troncos matemáticos y se corrigió el principio Da Vinci Bridge para reflejar el concepto de investigación previsto: resultados demostrados de manera independiente, ensamblados bajo condiciones explícitas de compatibilidad.
- Se registró DB-001, una reconstrucción estructurada de la demostración de Euclides de la infinitud de los primos, incluidos los papeles de los troncos y la auditoría de eliminación. No se afirma novedad.
- Se registró DB-002, el teorema de segmentos consecutivos modulares, ambas variantes de demostración mediante sumas prefijas y auditorías de conteo, lenguaje de grupos, cociclos de diferencias, inducción, reflexión y candidatos de sustitución.
- Se abrió DB-003 sobre simetría de segmentos palindrómicos. Se demostró el lema de reflexión de intervalos y una consecuencia sobre órbitas; se refutó la conjetura de que siempre existe un segmento centrado divisible mediante el contraejemplo (1,2,1) módulo 3.
- Se distinguieron resultados establecidos, construcciones, conectores, consecuencias derivadas, contraejemplos y preguntas abiertas.
- No se afirma un teorema nuevo ni un reemplazo independiente del conteo finito.

## 2026-11-23 — Fundamentos iniciales
- Se estableció el repositorio como programa de investigación centrado en el error, la invariancia, el fallo, la observación y la transformación relacional.
- Se añadieron la declaración fundacional y los principios de investigación.
- Se añadieron notas provisionales sobre error, invariancia y transformación relacional.
- Se registraron tres hipótesis propuestas: error estructurado, invariancia relacional entre sistemas y dependencia del observador.
- Se añadió el borrador de diseño del protocolo de vibración del agua MIOD-001.
- Se marcaron explícitamente como provisionales las estructuras matemáticas y las hipótesis; no se afirma evidencia confirmatoria.
