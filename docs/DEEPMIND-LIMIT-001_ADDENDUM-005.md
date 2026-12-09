# ADDENDUM 005: DEEPMIND-LIMIT — Disección formal del Teorema 1

**Expediente:** DEEPMIND-LIMIT-001 — *On the Theoretical Limitations of Embedding-Based Retrieval*  
**Autor:** Luis Alberto Burciaga Miker  
**Proyecto:** Solvens Amoris · error-mathematics  
**Versión:** v0.2  
**Estado:** REVISIÓN MATEMÁTICA CORREGIDA / CONGELADO DOCUMENTALMENTE  
**Fecha de corte:** 9 de diciembre de 2026  
**Fuente primaria:** [Weller et al., ICLR 2026 — OpenReview PDF](https://openreview.net/pdf/43db7db7a837ff1e0af8065943aec2d036382459.pdf)

> **Alcance:** este addendum reconstruye y delimita el Teorema 1 del artículo. No constituye una reproducción integral de los experimentos ni una demostración de que toda arquitectura de recuperación esté sujeta a la misma cota.

## 1. Enunciado formal

Sean documentos $x_1,\ldots,x_n\in\mathbb R^d$ y consultas $q_S\in\mathbb R^d$, todos vectores unitarios. La relevancia se puntúa mediante producto interno. Para cada subconjunto $S\subseteq[n]$ de cardinalidad $k$, se exige una consulta unitaria $q_S$ que lo recupere con margen positivo:

\[
\min_{i\in S}\langle q_S,x_i\rangle
\geq
\max_{j\notin S}\langle q_S,x_j\rangle+2\gamma.
\]

Los parámetros satisfacen $1\leq k<n$ y $0<\gamma\leq1$. La exigencia de cobertura es universal: debe existir una consulta válida para **cada** subconjunto de tamaño (k), no solamente para los subconjuntos observados o probables.

El Teorema 1 establece:

\[
\binom nk\leq\left(1+\frac1\gamma\right)^d,
\qquad
d\geq\frac{\log\binom nk}{\log(1+1/\gamma)}.
\]

Es una **cota inferior necesaria** bajo las hipótesis indicadas. No es una condición suficiente para que exista una representación que alcance la recuperación requerida.

## 2. Reconstrucción de la demostración: sphere packing

La prueba no utiliza dimensión VC ni el lema de Sauer-Shelah. Utiliza un argumento de empaquetamiento de esferas.

1. Considérense dos subconjuntos distintos $S,T\subseteq[n]$, ambos de tamaño $k$. Existen índices $i\in S\setminus T$ y $j\in T\setminus S$.
2. Por la condición de margen aplicada a (S):

\[
\langle q_S,x_i-x_j\rangle\geq2\gamma.
\]

3. Aplicada a (T), la misma condición da:

\[
\langle q_T,x_j-x_i\rangle\geq2\gamma,
\]

equivalentemente,

\[
\langle q_T,x_i-x_j\rangle\leq-2\gamma.
\]

4. Al combinar ambas desigualdades:

\[
\langle q_S-q_T,x_i-x_j\rangle\geq4\gamma.
\]

5. Por Cauchy-Schwarz y porque $x_i,x_j$ son unitarios, \(\|x_i-x_j\|\leq2\). Por tanto:

\[
\|q_S-q_T\|\geq2\gamma.
\]

Así, las \(\binom nk\) consultas unitarias están separadas por una distancia mínima de \(2\gamma\). Las bolas abiertas de radio \(\gamma\) centradas en ellas son disjuntas. Como todos los centros pertenecen a la esfera unitaria, esas bolas están contenidas en la bola de radio \(1+\gamma\) centrada en el origen.

Si \(B_d(r)\) denota una bola euclidiana de radio \(r\) en dimensión \(d\), la comparación de volúmenes produce:

\[
\binom nk\,\operatorname{vol}(B_d(\gamma))
\leq
\operatorname{vol}(B_d(1+\gamma)).
\]

Por la homogeneidad del volumen:

\[
\binom nk\,\gamma^d\leq(1+\gamma)^d,
\]

de donde se obtiene la cota del Teorema 1.

## 3. Comportamiento del margen \(\gamma\)

La cota dimensional es:

\[
d\geq\frac{\log\binom nk}{\log(1+1/\gamma)}.
\]

- Cuando \(\gamma\to0^+\), el denominador tiende a infinito y la cota inferior tiende a cero. Esto significa que la cota deja de imponer una restricción dimensional positiva no trivial. **No demuestra** que una dimensión baja sea suficiente ni que exista una representación que satisfaga las demás condiciones.
- Cuando \(\gamma\) aumenta, el denominador disminuye y la cota inferior aumenta: exigir mayor separación requiere, bajo este modelo, una dimensión mínima mayor.

El resultado es coherente con la interpretación explícita de los autores: un margen más estricto (mayor \(\gamma\)) exige mayor dimensión.

## 4. Hipótesis y alcance

La aplicación directa del teorema requiere conjuntamente:

1. Vectores de documentos y consultas normalizados a norma uno.
2. Puntuación mediante producto interno.
3. Margen positivo uniforme según la desigualdad formal del apartado 1.
4. Cobertura de todos los subconjuntos de tamaño \(k\).
5. Dimensión euclidiana finita \(d\), con \(1\leq k<n\) y \(0<\gamma\leq1\).

Cambiar una de estas condiciones significa que el teorema ya no se aplica automáticamente en su forma original. No significa que el problema alternativo carezca de límites.

## 5. Relajaciones y arquitecturas alternativas

**Consultas probables o distribución sesgada.** Restringir la exigencia a subconjuntos de alta probabilidad elimina la cobertura universal que alimenta el conteo \(\binom nk\). La cota original no se transfiere sin más a ese problema restringido. Tampoco se demuestra que los subconjuntos probables sean fáciles de aprender o recuperar; se necesitaría un análisis que incorpore la distribución y el criterio de rendimiento.

**Multivectores y similitud no lineal.** Si el score deja de ser el producto interno entre un vector unitario de consulta y uno de documento, el teorema no se aplica directamente. Eso no garantiza escapar de cualquier límite. Por ejemplo, si la similitud puede expresarse como producto interno en un espacio de características finito, con vectores normalizados y las demás hipótesis pertinentes, podría establecerse una cota análoga en ese espacio. Los mecanismos multivectoriales requieren analizar su score y sus restricciones concretas.

**Magnitudes no acotadas.** Eliminar la normalización retira la garantía de que los centros de las bolas de empaquetamiento estén contenidos en una región acotada común. El argumento de comparación de volúmenes anterior ya no produce la misma cota. No se deduce capacidad ilimitada: para obtener límites alternativos harían falta hipótesis adicionales, por ejemplo cotas de norma u otras restricciones geométricas.

**Grafos.** La estructura de grafo no constituye por sí sola una excepción. Si los nodos o documentos terminan representados por vectores unitarios en dimensión \(d\), y la recuperación se puntúa mediante producto interno con margen y cobertura universal como en el enunciado, la cota sigue siendo aplicable. Si la recuperación opera directamente sobre adyacencias, caminos u otras relaciones que no se reducen a ese score, el teorema no caracteriza automáticamente ese mecanismo.

## 6. Resultado analítico y evidencia empírica

**Resultado analítico.** El teorema establece una restricción necesaria para una clase definida de sistemas de recuperación: embeddings unitarios de dimensión finita, puntuación por producto interno, margen positivo y capacidad de realizar todos los subconjuntos de tamaño \(k\). No demuestra imposibilidad para cualquier arquitectura ni para cualquier distribución de consultas.

**Evidencia empírica reportada.** El artículo informa dificultades de recuperación en LIMIT para los modelos evaluados y presenta experimentos con embeddings libres optimizados. El fracaso de una configuración de optimización —incluidos su optimizador, presupuesto de iteraciones y criterio de éxito— no demuestra el teorema ni establece un límite práctico universal. Tampoco permite concluir, por sí solo, que el límite práctico sea inferior a la cota teórica. La prueba analítica es independiente de esos experimentos; estos ilustran resultados empíricos bajo las condiciones evaluadas.

El expediente complementario [CASE_STUDY_DEEPMIND_LIMIT.md](CASE_STUDY_DEEPMIND_LIMIT.md) documenta el contraste de los qrels publicados de LIMIT y LIMIT-small. Ese análisis de datos no constituye una verificación del teorema ni una replicación integral de los experimentos.

## 7. Relación con REPRESENTATION ≠ STATE

El Teorema 1 **no demuestra una distinción ontológica universal** entre representación y estado. Demuestra una limitación combinatoria precisa: una clase de representaciones vectoriales unitarias, de dimensión fija y con puntuación lineal, no puede realizar todas las recuperaciones exigidas cuando se excede la capacidad permitida por la cota.

El resultado es compatible con el principio **REPRESENTATION ≠ STATE** y ofrece un caso matemático delimitado en el que una representación no puede codificar, bajo las condiciones impuestas, toda la capacidad de recuperación requerida. No debe presentarse como prueba universal de ese principio ni extrapolarse a toda forma de representación.

## 8. Dictamen

| Afirmación | Estado | Alcance |
|---|---|---|
| El Teorema 1 establece la cota indicada | VERIFICADO | Lectura y reconstrucción de la demostración publicada. |
| La demostración utiliza sphere packing | VERIFICADO | No utiliza Sauer-Shelah ni dimensión VC. |
| La cota es necesaria, no suficiente | VERIFICADO | No garantiza existencia de una representación. |
| Al tender \(\gamma\) a cero, la cota inferior tiende a cero | VERIFICADO | Para \(n,k\) fijos y \(\gamma\to0^+\). |
| El teorema cubre todos los subconjuntos de tamaño \(k\) | VERIFICADO | Es una hipótesis del enunciado. |
| El teorema aplica a cualquier arquitectura de recuperación | REFUTADO | Su alcance depende de las hipótesis formales. |
| Los resultados empíricos demuestran el teorema | REFUTADO | La prueba analítica es independiente. |
| Los resultados empíricos establecen un límite práctico universal | NO DEMOSTRADO | Dependen de configuraciones y criterios evaluados. |
| El teorema demuestra universalmente REPRESENTATION ≠ STATE | NO DEMOSTRADO | Es un resultado formal particular, compatible con la distinción. |

## 9. Cierre documental

**Estado del addendum:** CONGELADO DOCUMENTALMENTE — v0.2.  
**Alcance del cierre:** queda fijada esta reconstrucción y delimitación del Teorema 1 para el expediente DEEPMIND-LIMIT-001. El cierre no certifica una replicación independiente de los experimentos, no valida arquitecturas fuera de las hipótesis y no convierte el resultado particular en una ley universal.

**Criterio de aceptación:** afirmación, evidencia y alcance permanecen separados. Toda extensión a otros mecanismos de recuperación requiere un argumento propio.
