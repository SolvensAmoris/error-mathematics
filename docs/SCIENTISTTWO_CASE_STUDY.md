# CASE STUDY: ScientistTwo

**Título:** ScientistTwo: autonomía de investigación, revisión automatizada y alcance de la evidencia  
**Autor del expediente:** Luis Alberto Burciaga Miker  
**Proyecto:** Solvens Amoris · error-mathematics  
**Tipo:** estudio de caso documental y empírico preliminar; no es una especificación normativa  
**Versión:** v0.5 · inventario del catálogo y primera correspondencia temática  
**Estado:** BORRADOR AUDITADO / VERIFICACIÓN ABIERTA  
**Fecha de corte:** 7 de diciembre de 2026  
**Idioma:** español; términos técnicos en inglés cuando forman parte de una distinción.

> **Regla de lectura:** este expediente separa las afirmaciones del artículo, las declaraciones del sitio del proyecto, la publicación secundaria de X y las inferencias de esta auditoría. La existencia de un paper y de resultados reportados no equivale a validación independiente de todos ellos.

---

## 0. Resumen ejecutivo

El caso se refiere a **ScientistTwo**, un sistema multiagente presentado por sus autores como un marco autónomo para investigación computacional en aprendizaje automático. El artículo está firmado por siete autores afiliados a Google Cloud AI Research y University of Waterloo, y fue publicado como preprint en arXiv:2609.19644 (v1, 17 de septiembre de 2026).

La publicación de X resume el sistema diciendo que «supera la revisión por pares» y que Google creó una IA capaz de realizar investigación «desde cero». La primera formulación omite una distinción decisiva: el sistema usa un ciclo interno de revisión y refutación simuladas, con agentes de IA. Los porcentajes de aceptación principales publicados (91.9 % y 72.1 %) corresponden a dos evaluadores automatizados, no a decisiones editoriales de ICLR, ICML o NeurIPS.

Sin embargo, el artículo también reporta una evaluación humana: nueve revisores expertos evaluaron 33 artículos generados a partir de problemas derivados de NeurIPS. La puntuación comparativa global fue de paridad con los artículos humanos, mientras que en rigor metodológico los artículos humanos conservaron una ligera ventaja. Por tanto, sería incorrecto afirmar que el trabajo no contiene ninguna revisión humana. Esa evaluación humana tampoco equivale a aceptación formal de los artículos generados por una conferencia.

**Conclusión provisional:** la publicación de X comprime varias capas de evaluación distintas en una frase más fuerte que la evidencia citada. El artículo sí reporta experimentación computacional, revisión automatizada y una evaluación humana acotada. No demuestra, por sí solo, que ScientistTwo haya obtenido aceptación editorial real en conferencias, ni que sus resultados hayan sido reproducidos independientemente por equipos ajenos a sus autores.

---

## 1. Inventario de fuentes

| ID | Fuente | Procedencia | Fecha | Acceso y uso | Estado |
|---|---|---|---|---|---|
| F1 | [arXiv:2609.19644, ScientistTwo](https://arxiv.org/abs/2609.19644) | Primaria: artículo de los autores | v1: 17 sep 2026 | Texto completo consultado en la versión HTML indexada de arXiv; base principal de extracción | INSCRITO |
| F2 | [Sitio oficial del proyecto](https://scientist-two.github.io/) | Primaria: sitio del proyecto/autores | Consultado 7 dic 2026 | Métricas, descripción del pipeline, tablas de evaluadores e integridad | INSCRITO |
| F3 | Captura de X de @HowToPrompt__ | Secundaria: publicación social traducida automáticamente | Captura aportada por el usuario; fecha no visible | Se conserva la imagen; el texto original en inglés y la URL de la publicación no se han recuperado | INSCRITO / LIMITADO |
| F4 | Captura de la primera página del paper | Reproducción visual de F1 | Fecha visible: 2026-09-18 | Abstract e inicio de introducción; no sustituye la lectura completa de F1 | INSCRITO |

**Nota de procedencia:** F1 y F2 son fuentes de los autores del sistema. Su contenido acredita lo que los autores reportan, no una auditoría independiente de sus resultados. F3 es una paráfrasis/traducción secundaria y no se usa como fuente de los detalles técnicos del sistema.

---

## 2. Unidad de análisis y alcance declarado

El artículo describe un ciclo de investigación computacional: parte de un problema científico definido por una persona experta; identifica limitaciones de métodos de referencia; genera hipótesis; implementa ideas; ejecuta experimentos en subconjuntos y conjuntos completos; realiza ablaciones; redacta manuscritos; y aplica revisión, refutación y meta-revisión automatizadas.

El dominio empírico evaluado no equivale a toda la ciencia. El artículo reporta 107 problemas de investigación tomados de trabajos de venues de aprendizaje automático, entre ellos ICLR, ICML y NeurIPS. El sitio agrupa los resultados en ocho dominios de investigación de IA/ML. La evidencia inspeccionada no demuestra autonomía experimental en laboratorios físicos, ciencias de campo o investigación científica irrestricta.

**Límite de “desde cero”:** el sistema no recibe un universo sin estructura. El artículo indica que una persona define el desafío y que los problemas se derivan de trabajos previos, con baselines, especificaciones, datasets y código de referencia. “Autónomo” describe la ejecución del flujo una vez planteado el problema; no significa ausencia de insumos humanos, científicos o computacionales preexistentes.

---

## 3. Matriz de afirmaciones atómicas

| ID | Afirmación | Procedencia | Estado | Límite de inferencia |
|---|---|---|---|---|
| A1 | ScientistTwo es un marco multiagente para investigación autónoma | Autores, F1/F2 | INSCRITO | La descripción arquitectónica no prueba por sí misma el desempeño |
| A2 | El problema inicial lo proporciona un experto humano | Autores, F1 | INSCRITO | No es generación autónoma del objetivo científico |
| A3 | La evaluación principal abarca 107 problemas derivados de trabajos de ML en ICLR, ICML y NeurIPS | Autores, F1 | INSCRITO | No representa todas las disciplinas ni una muestra aleatoria de toda la ciencia |
| A4 | El sistema reporta mejora sobre el baseline humano en 86 de 107 problemas (80.4 %) | Autores, F1/F2 | INSCRITO | La auditoría independiente de los 107 resultados no está establecida aquí |
| A5 | La tabla 4 reporta una ganancia relativa media de 25.2 % para ScientistTwo sobre los casos exitosos (86); la tabla identifica ese resultado como comparación de ganancias frente a AutoSOTA | Autores, F1, tabla 4 y párrafo posterior | INSCRITO | No es una media sobre los 107 problemas. El artículo no expone en ese pasaje la fórmula operacional completa por tarea ni los valores crudos para recalcularla |
| A6 | La tabla 4 reporta una mediana de ganancia de 7.7 % para ScientistTwo sobre los mismos 86 casos exitosos tabulados | Autores, F1, tabla 4 | INSCRITO | La mediana no describe los 107 problemas ni revela por sí sola la distribución completa, los extremos o la influencia de outliers |
| A7 | Para la comparación de ganancias presentada en la tabla 4, los autores indican que extrajeron los valores de las tablas principales diez veces mediante Gemini 3.6 Flash y promediaron las extracciones | Autores, F1, párrafo posterior a tabla 4 | INSCRITO | El procedimiento se refiere explícitamente a esa comparación; no debe generalizarse a otras tablas, métricas o auditorías. Tampoco equivale a una reproducción desde datos crudos |
| A8 | El ciclo de revisión simulado utiliza ScholarPeer y agentes de refutación/meta-revisión | Autores, F1 | INSCRITO | No es revisión editorial externa ni aceptación formal de una conferencia |
| A9 | Los porcentajes de aceptación reportados son 91.9 % con ScholarPeer y 72.1 % con Stanford Agentic Reviewer | Autores, F1/F2 | INSCRITO | Son resultados de evaluadores automatizados; ScholarPeer además participa en el refinamiento del manuscrito |
| A10 | Stanford Agentic Reviewer se describe como evaluador retenido, no usado durante el desarrollo | Autores, F1 | INSCRITO | La independencia, calibración y validez del evaluador requieren examen adicional |
| A11 | Nueve revisores humanos evaluaron 33 artículos generados desde problemas derivados de NeurIPS | Autores, F1 | INSCRITO | Muestra acotada; el procedimiento de selección y asignación requiere auditoría |
| A12 | En la evaluación humana, el resultado comparativo global fue de paridad; en rigor metodológico los artículos humanos tuvieron ligera ventaja | Autores, F1 | INSCRITO | No equivale a aceptación de esos artículos en una conferencia |
| A13 | El artículo reporta auditorías de reproducibilidad de puntuaciones, cumplimiento de especificaciones, referencias y alineación método-código | Autores, F1/F2 | INSCRITO | El alcance, independencia, acceso y repetición externa de esas auditorías no están establecidos |
| A14 | El sistema requiere en promedio 2–3 días y un coste medio reportado de USD 3,765 por ciclo en el análisis de 33 problemas NeurIPS | Autores, F1 | INSCRITO | No generalizar a los 107 problemas ni a otros entornos sin desglose |
| A15 | El artículo demuestra aceptación formal de artículos generados por ScientistTwo en ICLR, ICML o NeurIPS | No se encontró evidencia en F1/F2 consultados | NO ESTABLECIDO | Comparar puntuaciones con artículos aceptados no significa que los artículos generados hayan sido aceptados |
| A16 | Los resultados han sido reproducidos de forma independiente por un equipo externo | No establecido en las fuentes consultadas | NO ESTABLECIDO | Requiere réplica externa con artefactos y procedimientos accesibles |
| A17 | La sección 3.2 define una decisión de éxito operacional para una idea: se escala si supera consistentemente el baseline en el subconjunto; si no alcanza `Good` dentro del presupuesto de ingeniería, se clasifica como `Bad` y se descarta | Autores, F1, §3.2 | INSCRITO | Describe el filtro de ideas dentro del pipeline, pero no ofrece una taxonomía caso por caso para los 107 problemas ni explica por sí sola todos los 21 no exitosos |
| A18 | La evaluación completa de una idea `Good` se escala al benchmark completo y produce una decisión terminal del Full-Set Critic/Engineer | Autores, F1, §3.2 | INSCRITO | El texto metodológico no publica en el pasaje consultado los logs individuales de las 107 ejecuciones |
| A19 | El artículo reporta 86 resultados exitosos de 107 problemas, pero no clasifica individualmente los 21 restantes en fallo de ejecución, ejecución completada sin superar baseline o exclusión metodológica | F1, tablas y secciones consultadas | LIMITADO / NO ESTABLECIDO | No asignar una causa ni imputarles 0 % sin evidencia caso por caso |
| A20 | La coincidencia entre 86 artículos listados en el sitio y 86 resultados exitosos no establece por sí sola una correspondencia referencial 1-a-1 con 86 de los 107 problemas | F1/F2, catálogo y tablas públicas consultadas | NO ESTABLECIDO | Se necesita identificador cruzado entre problema de entrada, corrida/artefacto y artículo generado |
| A21 | El Apéndice A.1 enumera por título los 107 artículos de referencia usados como benchmarks: 38 NeurIPS 2025, 5 ICLR 2026 y 64 ICML 2026 Spotlight | Autores, F1, tablas 12–14 | INSCRITO | Los títulos identifican el universo de referencia, no los IDs internos de ejecución ni los artículos nuevos generados |
| A22 | La tabla 3 desglosa los artículos generados exitosamente por cohorte: 4/5 ICLR, 33/38 NeurIPS y 49/64 ICML Spotlight, total 86/107 | Autores, F1, tabla 3 | INSCRITO | Permite localizar aritméticamente 1, 5 y 15 casos sin salida exitosa por cohorte, pero no identificar cuáles son ni por qué no prosperaron |
| A23 | El repositorio público del sitio contiene 86 archivos PDF bajo `generated-papers/`, organizados en ocho carpetas por dominio; el árbol consultado no contiene un manifiesto de procedencia independiente | Repositorio oficial `scientist-two/scientist-two.github.io`, árbol Git recursivo consultado 7 dic 2026 | INSCRITO | La ausencia se limita al contenido público del repositorio y versión inspeccionada; no demuestra que los autores carezcan de registros privados |
| A24 | El objeto `paperData` del `index.html` registra cada salida con dos campos: `label` y `file`; no expone `problem_id`, `reference_id`, `execution_id` ni clave de origen | Código fuente público `index.html`, objeto `paperData` | INSCRITO | No descarta metadatos internos en los PDF ni registros externos no publicados |
| A25 | El PDF `Health_Cartan-DEC-MiAE.pdf` tiene como título “Cartan Moving Frames and Discrete Exterior Calculus for Self-Supervised Protein Structure Representation”; su contenido trata clasificación de pliegues de proteínas | PDF oficial de salida, primera página y resumen | INSCRITO | La portada indica “Anonymous authors” y “Under review as a conference paper at ICLR 2025”; esto no identifica el benchmark de origen |
| A26 | El contenido del PDF `Cartan-DEC-MiAE` coincide temáticamente de forma fuerte con la referencia ICML 2026 Spotlight “Protein Fold Classification at Scale: Benchmarking and Pretraining” | Comparación del PDF oficial con F1, tabla 14, entrada de Chen et al. (2026a) | MATCHED (TEMÁTICO; NO EXPLÍCITO) | No hay ID compartido ni declaración explícita de derivación; no elevar a `EXPLICIT` ni afirmar que la coincidencia prueba procedencia |
---

## 4. Revisión por pares: distinción central

El artículo describe dos capas diferentes:

1. **Revisión automatizada dentro del ciclo de ScientistTwo.** ScholarPeer revisa los borradores; un agente de refutación planifica y ejecuta experimentos adicionales; el agente de meta-revisión decide si el manuscrito cumple el umbral interno. El sistema itera hasta alcanzar un umbral de puntuación o agotar el presupuesto de rondas.
2. **Evaluación externa reportada por los autores.** Los manuscritos se califican con ScholarPeer y Stanford Agentic Reviewer. Además, nueve revisores humanos evaluaron 33 manuscritos. Esta última es una evaluación humana del estudio, no evidencia de aceptación editorial por una conferencia.

### Formulación de la publicación social

La frase «supera la revisión por pares» es ambigua y, sin aclaración, induce a confundir evaluación automatizada con revisión editorial académica. La formulación más fiel sería: **“obtiene tasas de aceptación simulada elevadas ante dos evaluadores automatizados y recibe una evaluación humana acotada sobre 33 manuscritos”**.

No debe afirmarse que no hubo revisión humana en absoluto. Tampoco debe afirmarse que hubo aceptación formal por ICLR, ICML o NeurIPS sin registros de aceptación identificables.

---

## 5. Discrepancias y ambigüedades

| ID | Tensión | Lectura provisional | Verificación pendiente |
|---|---|---|---|
| D1 | “Supera la revisión por pares” vs. revisión simulada y evaluadores IA | La publicación social amplía el significado de “peer review” más allá de lo que sostienen las métricas principales | Recuperar el texto original en inglés y su URL |
| D2 | “Desde cero” vs. problema humano, baselines y tareas derivadas de papers previos | La expresión exagera el grado de independencia respecto de insumos humanos y científicos previos | Examinar configuración exacta de los 107 problemas |
| D3 | 25.2 % de ganancia media vs. 86/107 problemas mejorados | La tabla 4 define las ganancias (%) a través de casos exitosos y reporta 86 tareas; por tanto, el 25.2 % no representa la media de los 107 problemas. La mediana reportada es 7.7 %. | Reconstruir ganancias por tarea, verificar fórmula y dirección de cada métrica, recuperar los 21 casos sin mejora y comprobar la extracción tabular repetida con Gemini 3.6 Flash |
| D4 | “Fully verified” vs. auditoría post hoc reportada por los propios autores | La existencia de cuatro controles no establece por sí sola independencia externa | Identificar quién ejecutó cada auditoría, acceso a artefactos y repetición externa |
| D5 | 91.9 % / 72.1 % de aceptación vs. aceptación en venues | Son tasas calculadas por evaluadores automatizados, no decisiones de comités de programa | No usar “aceptado por ICLR/ICML/NeurIPS” sin evidencia editorial |
| D6 | Evaluación humana de 33 artículos vs. generalización a 86/107 | La evaluación humana cubre una fracción del conjunto y una fuente específica de problemas | Verificar selección de 33 artículos, distribución de revisores, ceguera y protocolo |
| D7 | 107 problemas de entrada vs. 86 artículos/resultados publicados | El paper usa “problems”, “papers” y “successfully generated papers” en distintos pasajes; la tabla 3 aclara que # Papers es el número de artículos generados, mientras que el texto reporta 86/107 problemas | No inferir identidad 1-a-1 sin IDs explícitos; construir cruce por identificador y artefacto |
| D8 | 21 problemas sin resultado exitoso reportado | §3.2 describe el descarte de ideas `Bad` tras el filtro por subconjunto, pero no asigna a cada uno de los 21 una causa final individual | Recuperar logs, tabla de exclusiones y estados por problema; separar fallo técnico, no-superación del baseline y exclusión metodológica |
| D9 | La tabla 3 permite desglosar los 21 casos no exitosos por cohorte, pero no por identidad individual | 1/5 ICLR, 5/38 NeurIPS y 15/64 ICML no aparecen entre los artículos generados con éxito | Recuperar el registro caso por caso; no interpretar el desglose agregado como clasificación causal |
| D10 | El catálogo de salida no publica una clave de enlace con las referencias de entrada | El código del sitio usa `label` y `file`; el árbol público contiene PDFs y recursos del sitio, sin manifiesto de procedencia visible | Buscar metadatos dentro de cada PDF, repositorios de código enlazados y archivos auxiliares; registrar la cobertura de inspección |

---

## 6. Evaluación de dimensiones

| Dimensión | Qué está documentado | Qué no queda establecido |
|---|---|---|
| ACCESS | Los autores describen tareas, baselines, código y artefactos experimentales | Acceso externo independiente a todos los entornos, logs y recursos |
| DISCLOSURE | Paper, sitio del proyecto y una galería de artículos generados | Integridad y completitud de todos los artefactos públicos y sus versiones |
| REPRODUCIBILITY | Auditorías reportadas de score, especificaciones, referencias y método-código | Reproducción independiente completa por terceros |
| AUTHORITY | Los agentes internos asignan puntuaciones y decisiones de aceptación/refinamiento | Autoridad editorial de una conferencia o validación científica institucional |

Estas dimensiones se usan aquí como preguntas de auditoría, no como principio normativo validado.

---

## 7. Inferencias bloqueadas

1. **AI REVIEW ACCEPTANCE ≠ CONFERENCE ACCEPTANCE.** Una puntuación automatizada no es una decisión de un comité editorial.
2. **HUMAN EVALUATION ≠ FORMAL PEER-REVIEW PUBLICATION.** La evaluación de nueve expertos sobre 33 manuscritos es relevante, pero no demuestra aceptación formal en un venue.
3. **AUTONOMOUS EXECUTION ≠ AUTONOMOUS PROBLEM SELECTION.** El artículo asigna a un experto humano la definición del desafío.
4. **REPORTED REPRODUCIBILITY ≠ INDEPENDENT REPRODUCTION.** Una auditoría descrita por los autores no sustituye una réplica externa.
5. **ML BENCHMARK SUCCESS ≠ GENERAL SCIENTIFIC DISCOVERY.** El alcance evaluado está delimitado a problemas computacionales de aprendizaje automático.
6. **AVERAGE GAIN ≠ TYPICAL GAIN.** El paper reporta 25.2 % de ganancia media y 7.7 % de mediana entre los casos exitosos. La diferencia obliga a examinar la distribución; no permite por sí sola identificar outliers ni su influencia exacta.
7. **SUCCESS-CONDITIONED MEAN ≠ ALL-TASK MEAN.** La tabla 4 define las ganancias a través de casos exitosos (86), mientras que el conjunto total contiene 107 problemas. Los 21 restantes no deben desaparecer del informe de rendimiento global.
8. **AGGREGATED RELATIVE GAIN ≠ COMMON RAW METRIC.** Los problemas pertenecen a tareas y métricas distintas. El porcentaje agregado no equivale a una única métrica física homogénea; la normalización por tarea debe poder reconstruirse.

---

## 8. Huecos de verificación y siguiente protocolo

- [ ] Descargar y preservar el PDF y la versión de arXiv usada; registrar versión y hash.
- [ ] Inspeccionar apéndices A–D y artefactos de cada artículo generado.
- [ ] Recuperar los 107 problemas, los 86 resultados exitosos y los 21 no exitosos.
- [x] Identificar el denominador reportado del 25.2 %: 86 casos exitosos, no los 107 problemas del conjunto.
- [x] Registrar la mediana reportada: 7.7 %; conservar la diferencia media-mediana como señal para inspeccionar la distribución.
- [x] Registrar que los autores dicen extraer las ganancias de las tablas principales diez veces con Gemini 3.6 Flash y promediar las extracciones.
- [ ] Recuperar datos por tarea y reconstruir independientemente cada ganancia relativa; documentar la fórmula aplicada según si la métrica se maximiza o minimiza.
- [ ] Informar los 21 problemas restantes junto con los 86 casos exitosos y calcular análisis de sensibilidad para el conjunto completo, sin asignarles arbitrariamente una ganancia cero si el estado real no lo justifica.
- [ ] Verificar el procedimiento de evaluación humana: selección de 33 papers, asignación de 9 revisores, cegamiento, rúbricas y datos agregados.
- [ ] Determinar si los revisores humanos eran independientes de los autores y si tuvieron acceso al código y datos.
- [ ] Identificar repositorios ejecutables, commits, dependencias, licencias, datasets y costos por tarea.
- [ ] Reproducir externamente una muestra preregistrada de resultados, incluyendo al menos un éxito y un fracaso.
- [ ] Buscar registros editoriales de cualquier artículo generado que haya sido sometido y aceptado realmente por una conferencia.
- [ ] Recuperar la publicación original de X para auditar traducción, contexto y formulación exacta.

---

## 8.1. Reconstrucción 107 → 86 + 21

### Unidad de análisis y criterio de éxito

El artículo denomina al conjunto 107 *scientific problems* o *research challenges*. En el pipeline (§3.2), el sistema primero reproduce el baseline en un subconjunto; después un `Subset Critic Agent` clasifica la idea como `Bad`, `Good` o `Engineer`. `Good` significa que la idea supera consistentemente el baseline en el subconjunto y puede escalarse. Si el presupuesto de ingeniería se agota sin alcanzar `Good`, la idea se designa `Bad` y se descarta. Las ideas `Good` se ejecutan sobre el benchmark completo y pasan por validación final.

Esto documenta un criterio operativo de selección de ideas, pero no constituye una clasificación exhaustiva de los 107 problemas. En particular, el paper no publica en las secciones y tablas consultadas una tabla de los 21 restantes con estado terminal individual. No es posible saber, solo con el agregado 86/107, cuántos fueron fallos técnicos, ejecuciones completadas que no superaron el baseline o exclusiones metodológicas.

### Qué significa el 25.2 %

La tabla 4 declara que informa el número de tareas exitosas y las ganancias de rendimiento *across successful cases*. Para ScientistTwo muestra 86 casos, mediana 7.7 % y media 25.2 %. Por tanto, el 25.2 % y el 7.7 % corresponden al subconjunto exitoso tabulado, no al conjunto completo de 107 problemas. La media es una agregación de ganancias relativas por tarea; el texto disponible no proporciona la fórmula completa, los valores crudos de cada caso ni suficiente detalle para recalcularla de forma independiente.

El párrafo posterior a la tabla 4 indica que, para extraer sistemáticamente las ganancias de las tablas principales en esa comparación, los autores las parsearon diez veces con Gemini 3.6 Flash y promediaron las extracciones. Este procedimiento queda acotado a la comparación descrita; no se debe presentar como método universal de todo el paper ni como réplica independiente.

### Correspondencia entre problemas y artículos

La tabla 3 aclara que la columna `# Papers` representa artículos de referencia evaluados o artículos generados con éxito. La tabla desglosa 4/5 para ICLR 2026, 33/38 para NeurIPS 2025 y 49/64 para ICML 2026 Spotlight. El Apéndice A.1 enumera por título los 107 artículos de referencia en las tablas 12–14. El sitio oficial presenta 86 artículos generados en ocho dominios, con conteos por dominio (Applications 15, Deep Learning 24, General ML 14, Optimization 5, Probabilistic 10, RL 3, Social Aspects 9 y Theory 6). Estos dos inventarios describen lados distintos del proceso: referencias de entrada por conferencia y resultados generados por dominio. No se ha establecido un índice completo que conecte cada referencia de entrada con el ID de ejecución, repositorio/código y PDF de salida.

**Estado de trazabilidad:** INCOMPLETA. No afirmar una correspondencia 1-a-1 entre 107 problemas y 86 PDFs hasta recuperar un crosswalk explícito.

### Matriz de clasificación disponible

| Grupo | Conteo | Qué puede afirmarse | Estado |
|---|---:|---|---|
| Resultados exitosos reportados | 86 | El paper reporta 86/107; tabla 4 calcula ganancias sobre casos exitosos | INSCRITO |
| Restantes sin éxito reportado | 21 | Diferencia aritmética 107 − 86; el paper consultado no ofrece desglose individual | INSCRITO como conteo; causa NO ESTABLECIDA |
| Fallo de ejecución | No desglosado | No se puede asignar cantidad | NO ESTABLECIDO |
| Ejecución completada sin superar baseline | No desglosado | No se puede asignar cantidad | NO ESTABLECIDO |
| Exclusión metodológica | No desglosado | No se puede asignar cantidad | NO ESTABLECIDO |

No se asigna 0 % de ganancia a los 21 restantes. Esa imputación exigiría conocer su estado, la métrica aplicable y la regla de tratamiento de fallos/exclusiones.

### Reproducción: dos niveles que no deben confundirse

- **Recalcular desde tablas publicadas:** requiere valores por tarea, dirección de optimización y fórmula de normalización. La tabla agregada no basta.
- **Reproducir desde datos y código:** requiere repositorios/versiones, datasets, dependencias, configuraciones, semillas, logs y acceso a los entornos pertinentes. Que el sitio afirme auditorías de integridad no sustituye una réplica independiente.

### Huecos concretos para cerrar la trazabilidad

- [ ] Obtener un listado identificable de los 107 problemas de entrada.
- [ ] Obtener un listado de los 86 PDFs con título, ID de problema de origen y artefactos de ejecución.
- [ ] Construir el cruce referencia de entrada → problema/ID → ejecución → código/logs → artículo generado; registrar ausencias y duplicados.
- [ ] Recuperar para los 21 casos su estado terminal y motivo documentado.
- [ ] Recuperar ganancias por tarea, métrica original, dirección (maximizar/minimizar), baseline y valor final.
- [ ] Recalcular media y mediana sobre los 86 valores y comprobar la extracción tabular repetida.
- [ ] Solo después, evaluar análisis de sensibilidad sobre el conjunto de 107 con reglas explícitas para fallos y exclusiones.

---

## 8.2. Desglose agregado por cohorte y límite de identidad\n\nLa tabla 3 permite una reconstrucción aritmética que antes no estaba asentada en el expediente:\n\n- ICLR 2026: 5 artículos de referencia, 4 artículos generados exitosamente; diferencia agregada: 1.\n- NeurIPS 2025: 38 referencias, 33 salidas exitosas; diferencia agregada: 5.\n- ICML 2026 Spotlight: 64 referencias, 49 salidas exitosas; diferencia agregada: 15.\n\nEl Apéndice A.1 contiene listas nominales de los 107 artículos de referencia, distribuidos en las tablas 12–14. El sitio oficial declara 86 artículos generados en ocho dominios y muestra los conteos por dominio: Applications 15, Deep Learning 24, General ML 14, Optimization 5, Probabilistic 10, RL 3, Social Aspects 9 y Theory 6. Los conteos por conferencia clasifican las entradas; los conteos por dominio clasifican las salidas. No son claves de unión entre registros.\n\n**Resultado:** el expediente ahora puede identificar en qué cohorte se ubican los 21 casos agregados no exitosos, pero no puede identificar sus títulos/IDs ni atribuirles causas. Tampoco puede asociar cada uno de los 86 artículos de salida con una referencia concreta de entrada. La lista de 107 referencias no equivale a un listado de 107 ejecuciones. El repositorio oficial confirma 86 PDFs y el código del catálogo los indexa únicamente mediante `label` y `file`, sin clave de procedencia expuesta.\n\n**Estado actualizado:** `COHORT_COUNTS_VERIFIED / RECORD_LEVEL_MAPPING_INCOMPLETE`. La primera inspección PDF produjo una coincidencia temática fuerte, no explícita: `Cartan-DEC-MiAE` trata representación de estructura proteica y clasificación de pliegues; una de las 64 referencias ICML es `Protein Fold Classification at Scale: Benchmarking and Pretraining`. La relación se etiqueta `MATCHED` y no `EXPLICIT`. La siguiente evidencia decisiva sería un manifiesto que contenga, por registro, referencia fuente, identificador del problema, estado terminal, identificador de ejecución, artefactos y PDF generado.\n\n---\n\n## 8.3. Inventario público de salidas y primera prueba de enlace\n\n### Estructura del repositorio oficial\n\nEl repositorio público `scientist-two/scientist-two.github.io` contiene 86 PDFs en `generated-papers/`, distribuidos en ocho carpetas: applications (15), deep_learning (24), general_ml (14), optimization (5), probabilistic (10), rl (3), social_aspects (9) y theory (6). El árbol Git recursivo inspeccionado contiene 113 entradas en total. Fuera de los PDFs, el repositorio incluye `index.html`, hojas de estilo, JavaScript, figuras, imágenes, vídeo y licencia; no se encontró un manifiesto separado de correspondencias.\n\nEl `index.html` contiene un objeto `paperData` con 86 registros. El inventario completo quedó preservado en [`SCIENTISTTWO_OUTPUT_CATALOG.md`](SCIENTISTTWO_OUTPUT_CATALOG.md), con claves locales `OUT-001` a `OUT-086` (no son IDs originales ni identificadores de procedencia). Cada registro expone únicamente `label` y `file`. No hay campos de `problem_id`, `reference_id`, `execution_id`, `artifact_id`, conferencia de origen ni enlace de procedencia. El JavaScript usa esos dos campos para rotular y abrir el PDF.\n\n### Primera inspección de PDF\n\nSe inspeccionó el PDF oficial `generated-papers/applications/Health_Cartan-DEC-MiAE.pdf`. La primera página identifica el trabajo como *Cartan Moving Frames and Discrete Exterior Calculus for Self-Supervised Protein Structure Representation*, con autores anónimos y la leyenda “Under review as a conference paper at ICLR 2025”. El resumen y la introducción desarrollan representación de estructuras proteicas y clasificación de pliegues.\n\nEn la Tabla 14 del Apéndice A.1 aparece la referencia ICML 2026 Spotlight *Protein Fold Classification at Scale: Benchmarking and Pretraining* (Chen et al., 2026a). La correspondencia temática entre ambos documentos es fuerte. Sin embargo, no comparten identificador visible ni el PDF declara expresamente que ese trabajo sea la referencia de entrada. Por tanto, el enlace se registra como `MATCHED (TEMÁTICO; NO EXPLÍCITO)`, no como `EXPLICIT`. La etiqueta de carpeta `applications/Health` tampoco describe bien el tema proteico del PDF, lo que refuerza que el nombre de carpeta no es clave de procedencia.\n\nLa leyenda “Under review ... ICLR 2025” es una declaración de formato/estado que aparece en el PDF; no se usa como identificador del benchmark ni como prueba de aceptación en ICLR.\n\n### Estado del primer enlace\n\n| Salida | Referencia candidata | Evidencia | Estado |\n|---|---|---|---|\n| `Cartan-DEC-MiAE` | ICML 2026: *Protein Fold Classification at Scale* | Coincidencia de dominio y objetivo técnico (estructura y clasificación de pliegues proteicos) | `MATCHED`; vínculo explícito no establecido |\n\nEsta es una correspondencia temática candidata, no una reconstrucción completa del origen. No se extrapola a los otros 85 PDFs. La inspección del primer PDF no permite concluir que todos los demás tengan o carezcan de metadatos internos.\n\n---\n\n## 9. Tesis provisional

ScientistTwo presenta evidencia reportada de automatización avanzada de investigación computacional en aprendizaje automático: generación y refinamiento de hipótesis, experimentación, ablaciones, escritura y revisión automatizada. El artículo añade una evaluación humana acotada de 33 manuscritos por nueve revisores, cuyos resultados comparativos muestran paridad global con manuscritos humanos y una ventaja humana ligera en rigor metodológico.

La publicación social transforma ese conjunto heterogéneo de resultados en la afirmación simple de que el sistema «supera la revisión por pares». Esa formulación no conserva la distinción entre revisión simulada, evaluación automatizada, evaluación humana del estudio y aceptación editorial formal.

**Conclusión provisional:** no se ha demostrado que ScientistTwo supere la revisión por pares de conferencias reales. Sí se ha reportado una ganancia relativa media de 25.2 % y una mediana de 7.7 % sobre 86 casos exitosos de un conjunto de 107 problemas. El promedio está condicionado al éxito y no representa la media de los 107 intentos. Los autores indican que extrajeron las ganancias de las tablas principales diez veces con Gemini 3.6 Flash y promediaron las extracciones. La fórmula operacional por tarea, la distribución completa, la identidad y causa de los 21 casos restantes, el cruce individual entre referencias y salidas y la reproducción independiente siguen abiertos. El artículo sí proporciona un desglose agregado de los 21 por cohorte: 1 ICLR, 5 NeurIPS y 15 ICML Spotlight.

---

## 10. Historial de versiones

| Versión | Fecha | Cambio |
|---|---|---|
| v0.1 | 7 dic 2026 | Inventario inicial de fuentes, extracción de afirmaciones, distinción entre revisión automatizada y humana, discrepancias, dimensiones y protocolo de verificación. |
| v0.2 | 7 dic 2026 | Auditoría documental del agregado de mejora: 25.2 % de ganancia media y 7.7 % de mediana sobre 86 casos exitosos; se distingue ese subconjunto de los 107 problemas evaluados, se registra el método de extracción tabular repetida declarado por los autores y se mantienen abiertas la fórmula por tarea, la distribución y la réplica independiente. |
| v0.3 | 7 dic 2026 | Se reconstruye el criterio `Good`/`Bad` del §3.2; se distingue la unidad problema/artículo; los 21 casos quedan sin clasificación individual; se declara incompleta la trazabilidad 107→86 y se añaden requisitos de cruce problema→ejecución→código→PDF. |\n| v0.4 | 7 dic 2026 | Se incorpora el desglose por cohorte de la tabla 3 (4/5 ICLR, 33/38 NeurIPS, 49/64 ICML); se registra la lista de 107 referencias del Apéndice A.1 y el conteo de 86 salidas por dominio del sitio. Se actualiza el estado a COHORT_COUNTS_VERIFIED / RECORD_LEVEL_MAPPING_INCOMPLETE: se conoce la distribución agregada de los 21, no su identidad ni causa. |\n| v0.5 | 7 dic 2026 | Se inspecciona el repositorio oficial: 86 PDFs, ocho carpetas por dominio, `paperData` con campos `label`/`file` y sin manifiesto público de procedencia en el árbol revisado. Se examina el primer PDF y se registra una coincidencia temática fuerte con la referencia ICML `Protein Fold Classification at Scale`, marcada MATCHED y no EXPLICIT. No se extrapola el resultado a los otros 85 PDFs. |

---

## 11. Referencias

1. Nam, J. et al. (2026). *ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI*. arXiv:2609.19644v1. En particular, Figure 1, Table 4 y el párrafo inmediatamente posterior a Table 4. https://arxiv.org/abs/2609.19644
2. ScientistTwo project website. https://scientist-two.github.io/
3. @HowToPrompt__, publicación en X aportada como captura por el usuario. URL, fecha y texto original pendientes de recuperación.

**Clasificación:** CASE STUDY / EMPIRICAL / PROVISIONAL  
**A-DIST-001:** No evaluada ni validada por este expediente.  
**Incorporación normativa:** NO REALIZADA.  
**Cierre del caso:** NO CERRADO.
