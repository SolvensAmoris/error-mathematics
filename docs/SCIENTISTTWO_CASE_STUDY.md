# CASE STUDY: ScientistTwo

**Título:** ScientistTwo: autonomía de investigación, revisión automatizada y alcance de la evidencia  
**Autor del expediente:** Luis Alberto Burciaga Miker  
**Proyecto:** Solvens Amoris · error-mathematics  
**Tipo:** estudio de caso documental y empírico preliminar; no es una especificación normativa  
**Versión:** v0.2 · auditoría del agregado de mejora y denominador  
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
| A5 | El artículo reporta una ganancia relativa media de 25.2 % frente a los baselines humanos, calculada sobre los casos exitosos | Autores, F1, tabla 4 y texto comparativo | INSCRITO | No es la mejora media de los 107 problemas intentados; la definición operacional por métrica y la reconstrucción independiente siguen pendientes |
| A6 | El artículo reporta una mediana de ganancia de 7.7 % para ScientistTwo en el mismo conjunto de casos exitosos | Autores, F1, tabla 4 | INSCRITO | La mediana describe el centro de la distribución de ganancias exitosas, no el desempeño de los 107 problemas ni la dispersión completa |
| A7 | Para la comparación de ganancias de la tabla 4, los autores indican que extrajeron los valores de las tablas principales diez veces mediante Gemini 3.6 Flash y promediaron las extracciones | Autores, F1, texto posterior a tabla 4 | INSCRITO | No se especifica allí el procedimiento exacto de normalización por tarea ni se aporta en ese pasaje una reconstrucción independiente desde datos crudos |
| A8 | El ciclo de revisión simulado utiliza ScholarPeer y agentes de refutación/meta-revisión | Autores, F1 | INSCRITO | No es revisión editorial externa ni aceptación formal de una conferencia |
| A9 | Los porcentajes de aceptación reportados son 91.9 % con ScholarPeer y 72.1 % con Stanford Agentic Reviewer | Autores, F1/F2 | INSCRITO | Son resultados de evaluadores automatizados; ScholarPeer además participa en el refinamiento del manuscrito |
| A10 | Stanford Agentic Reviewer se describe como evaluador retenido, no usado durante el desarrollo | Autores, F1 | INSCRITO | La independencia, calibración y validez del evaluador requieren examen adicional |
| A11 | Nueve revisores humanos evaluaron 33 artículos generados desde problemas derivados de NeurIPS | Autores, F1 | INSCRITO | Muestra acotada; el procedimiento de selección y asignación requiere auditoría |
| A12 | En la evaluación humana, el resultado comparativo global fue de paridad; en rigor metodológico los artículos humanos tuvieron ligera ventaja | Autores, F1 | INSCRITO | No equivale a aceptación de esos artículos en una conferencia |
| A13 | El artículo reporta auditorías de reproducibilidad de puntuaciones, cumplimiento de especificaciones, referencias y alineación método-código | Autores, F1/F2 | INSCRITO | El alcance, independencia, acceso y repetición externa de esas auditorías no están establecidos |
| A14 | El sistema requiere en promedio 2–3 días y un coste medio reportado de USD 3,765 por ciclo en el análisis de 33 problemas NeurIPS | Autores, F1 | INSCRITO | No generalizar a los 107 problemas ni a otros entornos sin desglose |
| A15 | El artículo demuestra aceptación formal de artículos generados por ScientistTwo en ICLR, ICML o NeurIPS | No se encontró evidencia en F1/F2 consultados | NO ESTABLECIDO | Comparar puntuaciones con artículos aceptados no significa que los artículos generados hayan sido aceptados |
| A16 | Los resultados han sido reproducidos de forma independiente por un equipo externo | No establecido en las fuentes consultadas | NO ESTABLECIDO | Requiere réplica externa con artefactos y procedimientos accesibles |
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

## 9. Tesis provisional

ScientistTwo presenta evidencia reportada de automatización avanzada de investigación computacional en aprendizaje automático: generación y refinamiento de hipótesis, experimentación, ablaciones, escritura y revisión automatizada. El artículo añade una evaluación humana acotada de 33 manuscritos por nueve revisores, cuyos resultados comparativos muestran paridad global con manuscritos humanos y una ventaja humana ligera en rigor metodológico.

La publicación social transforma ese conjunto heterogéneo de resultados en la afirmación simple de que el sistema «supera la revisión por pares». Esa formulación no conserva la distinción entre revisión simulada, evaluación automatizada, evaluación humana del estudio y aceptación editorial formal.

**Conclusión provisional:** no se ha demostrado que ScientistTwo supere la revisión por pares de conferencias reales. Sí se ha reportado una ganancia relativa media de 25.2 % y una mediana de 7.7 % sobre 86 casos exitosos de un conjunto de 107 problemas. El promedio está condicionado al éxito y no representa la media de los 107 intentos. Los autores indican que extrajeron las ganancias de las tablas principales diez veces con Gemini 3.6 Flash y promediaron las extracciones. La fórmula operacional por tarea, la distribución completa, el tratamiento analítico de los 21 casos restantes y la reproducción independiente siguen abiertos.

---

## 10. Historial de versiones

| Versión | Fecha | Cambio |
|---|---|---|
| v0.1 | 7 dic 2026 | Inventario inicial de fuentes, extracción de afirmaciones, distinción entre revisión automatizada y humana, discrepancias, dimensiones y protocolo de verificación. |
| v0.2 | 7 dic 2026 | Auditoría documental del agregado de mejora: 25.2 % de ganancia media y 7.7 % de mediana sobre 86 casos exitosos; se distingue ese subconjunto de los 107 problemas evaluados, se registra el método de extracción tabular repetida declarado por los autores y se mantienen abiertas la fórmula por tarea, la distribución y la réplica independiente. |

---

## 11. Referencias

1. Nam, J. et al. (2026). *ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI*. arXiv:2609.19644v1. En particular, Figure 1, Table 4 y el párrafo inmediatamente posterior a Table 4. https://arxiv.org/abs/2609.19644
2. ScientistTwo project website. https://scientist-two.github.io/
3. @HowToPrompt__, publicación en X aportada como captura por el usuario. URL, fecha y texto original pendientes de recuperación.

**Clasificación:** CASE STUDY / EMPIRICAL / PROVISIONAL  
**A-DIST-001:** No evaluada ni validada por este expediente.  
**Incorporación normativa:** NO REALIZADA.  
**Cierre del caso:** NO CERRADO.
