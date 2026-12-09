# CASE STUDY: Google DeepMind LIMIT

**Título:** Estructura combinatoria y subconjuntos activos en las variantes LIMIT y LIMIT-small  
**Autor:** Luis Alberto Burciaga Miker  
**Proyecto:** Solvens Amoris · error-mathematics  
**Tipo:** auditoría de código de generación y datos publicados. No es una evaluación integral del paper ni una replicación del experimento.  
**Versión:** v0.1  
**Estado:** HALLAZGO DOCUMENTAL REGISTRADO / ALCANCE DEL CONTRASTE DELIMITADO  
**Fecha de corte:** 9 de diciembre de 2026  
**Repositorio auditado:** [google-deepmind/limit](https://github.com/google-deepmind/limit)

> **Tesis del hallazgo:** las variantes publicadas LIMIT-small y LIMIT contienen la misma estructura de qrels (1,000 consultas, dos documentos relevantes por consulta y 46 documentos relevantes únicos), pero utilizan conjuntos de documentos activos completamente disjuntos. LIMIT-small no es un subconjunto literal de LIMIT en cuanto a sus documentos relevantes.

## 0. Resumen ejecutivo

Se contrastó la lógica de generación del notebook `code/generate_limit_dataset.ipynb` con los archivos qrels publicados:

- `data/limit-small/qrels.jsonl`
- `data/limit/qrels.jsonl`

El conteo directo de los archivos arroja 2,000 registros, 1,000 identificadores de consulta y exactamente dos relaciones relevantes por consulta en cada variante. Cada archivo referencia 46 identificadores de corpus únicos.

La intersección entre los conjuntos de documentos relevantes únicos es vacía: 0 documentos compartidos, 46 exclusivos de LIMIT-small y 46 exclusivos de LIMIT. Los documentos ancla visibles desde `query_0` y repetidos en el patrón de pares son Geneva Durben para LIMIT-small y Olinda Posso para LIMIT.

**Conclusión delimitada:** la estructura combinatoria común está verificada en los datos publicados. La disyunción completa de los conjuntos activos también está verificada mediante comparación de los 46 identificadores de cada archivo. La ejecución histórica independiente del generador es compatible con los datos, pero no queda demostrada únicamente por ellos.

## 1. Evidencia inspeccionada

| Objeto | Resultado |
|---|---|
| `code/generate_limit_dataset.ipynb` | Notebook con generadores de matrices qrels y construcción de corpus, consultas y qrels. |
| Celda 9 | Incluye `generate_dense_qrel_matrix()`, que construye combinaciones de k documentos. |
| Celda 10 | Convierte la matriz en corpus, consultas y qrels. |
| Celda 12 | Configura la variante pequeña con `num_docs=46`, `num_queries=1000`, `k_per_query=2`. |
| `data/limit-small/qrels.jsonl` | 2,000 registros; 1,000 consultas; 2 relevantes por consulta; 46 documentos únicos. |
| `data/limit/qrels.jsonl` | 2,000 registros; 1,000 consultas; 2 relevantes por consulta; 46 documentos únicos. |

### Identificadores de los objetos inspeccionados

- Notebook `generate_limit_dataset.ipynb`: blob SHA `6db0f813d02b9038eb9b7cc5690adf1d88d137b8`.
- LIMIT-small qrels: blob SHA `8572095d494d5524e851da66b8006b3a1bbab6db`.
- LIMIT qrels: blob SHA `57f0b8677d1ddd558034f2ed15528fb8e33e0f23`.

Fuentes:
- [Notebook oficial](https://github.com/google-deepmind/limit/blob/main/code/generate_limit_dataset.ipynb)
- [LIMIT-small qrels](https://github.com/google-deepmind/limit/blob/main/data/limit-small/qrels.jsonl)
- [LIMIT qrels](https://github.com/google-deepmind/limit/blob/main/data/limit/qrels.jsonl)

## 2. Contraste cuantitativo de los qrels

| Métrica | LIMIT-small | LIMIT |
|---|---:|---:|
| Registros qrels | 2,000 | 2,000 |
| Consultas únicas | 1,000 | 1,000 |
| Relaciones relevantes por consulta | 2 | 2 |
| Documentos relevantes únicos | 46 | 46 |
| Documento ancla observado | Geneva Durben | Olinda Posso |

Comparación entre conjuntos de documentos relevantes:

| Relación | Conteo |
|---|---:|
| Intersección LIMIT-small ∩ LIMIT | 0 |
| Exclusivos de LIMIT-small | 46 |
| Exclusivos de LIMIT | 46 |

Por tanto, los conjuntos activos no son meramente distintos: son completamente disjuntos según los identificadores de corpus presentes en los qrels publicados.

## 3. Relación con el generador combinatorio

La celda 9 define `generate_dense_qrel_matrix()`. Para una consulta con k=2 documentos relevantes, el número de pares posibles entre 46 documentos es:

\[
\binom{46}{2}=1035
\]

La configuración de 1,000 consultas selecciona 1,000 combinaciones de ese espacio. El patrón observado en los qrels, con un documento ancla común y un segundo documento que varía, es consistente con ese mecanismo y con el orden de las combinaciones generadas.

El notebook documenta una configuración para LIMIT-small. La presencia de subconjuntos activos distintos en los dos archivos publicados es compatible con que cada variante haya sido generada a partir de su propio corpus y asignación de nombres. Sin embargo, los qrels finales no acreditan por sí solos el historial de ejecución ni el orden temporal de esas ejecuciones.

## 4. Dictamen

| Afirmación | Estado | Alcance |
|---|---|---|
| El notebook contiene generación combinatoria de qrels | VERIFICADO | Inspección de celdas 9 y 12. |
| Cada variante contiene 1,000 consultas y 2,000 qrels | VERIFICADO | Conteo directo de los JSONL publicados. |
| Cada consulta tiene exactamente dos documentos relevantes | VERIFICADO | Conteo por `query-id`. |
| Cada variante utiliza 46 documentos relevantes únicos | VERIFICADO | Conteo de `corpus-id` únicos. |
| Los conjuntos activos son diferentes | VERIFICADO | Los identificadores no coinciden. |
| Los conjuntos activos son completamente disjuntos | VERIFICADO | Intersección calculada: 0. |
| El generador se ejecutó independientemente para cada variante | INFERENCIA | Compatible con los datos; historial de ejecución no acreditado. |
| Reproducibilidad integral del dataset | NO DEMOSTRADA | Este contraste no reproduce todas las dependencias y etapas de generación. |

## 5. Límites de interpretación

1. La disyunción de los documentos relevantes no invalida por sí misma el diseño experimental.
2. LIMIT-small no debe describirse como un subconjunto literal de LIMIT en términos de sus documentos relevantes.
3. La identidad de los documentos ancla no demuestra por sí sola independencia de ejecución.
4. Este hallazgo no verifica la cota teórica del paper, no replica los experimentos de embeddings y no demuestra imposibilidad matemática fuera de las condiciones formales del teorema.
5. No se infiere que los 46 documentos activos sean los únicos documentos existentes en cada corpus; son los únicos identificadores que aparecen como relevantes en los qrels examinados.

## 6. Conclusión

Las dos variantes conservan la misma estructura de relevancia combinatoria, pero operan sobre subconjuntos activos completamente disjuntos. El hallazgo corrige la lectura simplificada de que LIMIT-small sería una instancia literal contenida en LIMIT.

La formulación aceptada es: **dos variantes con estructura de qrels equivalente y conjuntos de documentos relevantes únicos disjuntos; la generación independiente es una explicación compatible, todavía no acreditada como hecho histórico.**
