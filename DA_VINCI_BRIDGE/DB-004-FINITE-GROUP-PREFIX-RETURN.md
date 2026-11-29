# DB-004 — Retorno de prefijos en grupos finitos

**Estado:** RECONSTRUCCIÓN / GENERALIZACIÓN ESTRUCTURAL; demostración verificada.  
**Pregunta de investigación:** ¿El teorema de segmentos consecutivos modulares depende esencialmente de la aritmética de enteros o surge de una estructura más general de grupos finitos?

## 1. Teorema objetivo

Sea (G) un grupo finito con elemento identidad (e) y orden (|G|=m\geq1). Para toda secuencia ordenada

\[
g_1,g_2,\ldots,g_m\in G,
\]

existen índices (0\leq i<j\leq m) tales que

\[
g_{i+1}g_{i+2}\cdots g_j=e.
\]

El orden de los factores es el mismo que en la secuencia original. No se supone conmutatividad.

En otras palabras: toda secuencia de (m) elementos de un grupo de orden (m) contiene un bloque consecutivo no vacío cuyo producto ordenado es la identidad.

## 2. Registro de troncos

### P1 — Conteo finito

Una lista de (m+1) elementos elegidos de un conjunto de tamaño (m) contiene un elemento repetido.

Este es el principio del palomar para conjuntos finitos.

### P2 — Inversos y cancelación en grupos

Para todo (x\in G), existe (x^{-1}\in G) tal que

\[
x^{-1}x=e.
\]

En particular, la multiplicación por la izquierda por (x^{-1}) cancela un factor común a la izquierda. Esto vale en todo grupo, incluidos los no abelianos.

### C1 — Descomposición ordenada de productos prefijos

Definimos

\[
P_0=e,\qquad P_k=g_1g_2\cdots g_k\quad(1\leq k\leq m).
\]

La asociatividad da, para (0\leq i<j\leq m),

\[
P_j=P_i(g_{i+1}g_{i+2}\cdots g_j).
\]

Esta identidad conecta los productos prefijos con un bloque consecutivo. Por sí sola no garantiza que exista un par de prefijos adecuado.

## 3. Ensamblaje

Hay (m+1) productos prefijos

\[
P_0,P_1,\ldots,P_m
\]

y solo (m) elementos en (G). Por P1, existen (0\leq i<j\leq m) tales que

\[
P_i=P_j.
\]

Por C1,

\[
P_i=P_i(g_{i+1}\cdots g_j).
\]

Multiplicamos ambos lados por (P_i^{-1}) a la izquierda, usando P2:

\[
e=g_{i+1}g_{i+2}\cdots g_j.
\]

Como (i<j), el bloque no está vacío. Esto demuestra el teorema.

La demostración utiliza asociatividad e inversos, pero nunca conmuta ni reordena factores. Por tanto, es válida para grupos no abelianos.

## 4. Relación con DB-002

Tomemos el grupo cíclico aditivo

\[
G=\mathbb Z/n\mathbb Z,
\]

cuya identidad es (0), y sea (g_k) la clase residual de (a_k). El producto del grupo se expresa entonces como suma. Los productos prefijos se convierten en sumas prefijas y el bloque identidad se convierte en

\[
a_{i+1}+\cdots+a_j\equiv0\pmod n.
\]

Así, DB-002 es el caso de grupo cíclico de DB-004. DB-004 extiende el mismo mecanismo de retorno de prefijos a grupos finitos arbitrarios, incluidos los no abelianos.

Esto amplía genuinamente el alcance matemático, pero no constituye una afirmación de teorema nuevo: el resultado para grupos finitos y su demostración mediante productos prefijos ya aparecen en la literatura citada más adelante.

## 5. Por qué la no conmutatividad no es un obstáculo

La ecuación clave es

\[
P_j=P_iB,\qquad B=g_{i+1}\cdots g_j.
\]

De (P_i=P_j) obtenemos (P_i=P_iB). Multiplicar por (P_i^{-1}) a la izquierda da (e=B).

Ningún paso cambia el orden de los factores de (B). La conmutatividad no es necesaria.

## 6. Prueba de frontera: eliminar los inversos

La hipótesis de grupo no puede debilitarse simplemente a un monoide finito arbitrario.

Sea

\[
M=\{e,z\}
\]

con identidad (e) y elemento absorbente (z), de modo que

\[
ez=ze=z,\qquad z^2=z.
\]

Es un monoide de tamaño dos, pero (z) no tiene inverso. Consideremos la secuencia de longitud dos ((z,z)). Los productos de sus bloques consecutivos no vacíos son

\[
z,\quad z,\quad z^2=z.
\]

Ninguno es (e). Por tanto, el teorema falla para monoides finitos en general.

Los productos prefijos son (P_0=e,P_1=z,P_2=z). La repetición de prefijos no produce un bloque identidad porque no se puede efectuar la cancelación. Esto aísla el papel del tronco de inversos de grupo.

## 7. Agudeza de la cota de longitud

La cota (m) no puede reducirse uniformemente para todos los grupos de orden (m).

En el grupo cíclico (C_m), elijamos un generador (g) y tomemos (m-1) copias de la secuencia

\[
(g,g,\ldots,g).
\]

Todo bloque consecutivo no vacío de longitud (r), con (1\leq r\leq m-1), tiene producto (g^r\neq e). Por tanto, (m-1) términos no bastan en general, mientras que el teorema demuestra que (m) términos sí bastan.

Para (m=1), el enunciado es inmediato porque el único elemento del grupo es la identidad.

## 8. Auditoría de eliminación y sustitución

- **Eliminar P1:** el argumento registrado ya no garantiza un producto prefijo repetido.
- **Eliminar P2:** una repetición de productos prefijos no necesariamente produce un bloque identidad en una estructura sin inversos; el monoide de dos elementos anterior es un contraejemplo.
- **Eliminar C1:** no hay un puente explícito entre la igualdad de prefijos y el producto del bloque intermedio.
- **Sustituir el grupo por un monoide finito:** inválido en general, como muestra la secuencia ((z,z)).

Estas son auditorías locales de esta arquitectura de demostración, no afirmaciones de independencia absoluta entre todos los axiomas de grupo.

## 9. Revisión bibliográfica y de novedad

Existe un antecedente directo en la sección 2, «Productos de subsecuencias que representan la identidad en un grupo», de:

W. R. Alford, Andrew Granville y Carl Pomerance, *There are infinitely many Carmichael numbers*, disponible en:

https://dms.umontreal.ca/~andrew/PDF/carmichael.pdf

Esa sección enuncia el resultado para un grupo de orden (m) y presenta el argumento de colisión de productos prefijos. La demostración expuesta obtiene un bloque consecutivo, aunque utiliza la palabra más amplia «subsecuencia».

Por tanto:

- **Resultado conocido:** SÍ.
- **Mecanismo de demostración:** productos prefijos + conteo finito + cancelación de grupo.
- **Alcance no abeliano:** SÍ; el argumento no usa conmutatividad.
- **Sustitución independiente del conteo:** NO.
- **¿Se afirma un teorema nuevo?:** NO.
- **Clasificación:** GENERALIZACIÓN ESTRUCTURAL / RECONSTRUCCIÓN.

El resultado metodológico útil es separar dos fuerzas: el conteo finito produce un estado repetido; los inversos del grupo convierten esa repetición en un bloque identidad. El contraejemplo de monoide muestra que la segunda fuerza es sustantiva, no decorativa.

## 10. Preguntas siguientes

1. Para un monoide finito, ¿qué condiciones adicionales de cancelación o regularidad bastan para recuperar un teorema de retorno de prefijos?
2. ¿Puede debilitarse el requisito de inversos de grupo a una condición sobre los productos prefijos concretos generados por la secuencia?
3. Para grupos de orden (m), ¿pueden obtenerse conclusiones más fuertes cuando la secuencia tiene más de (m) términos, como varios bloques identidad disjuntos o restricciones sobre sus longitudes?
4. ¿Cuáles de estas preguntas ya están resueltas en teoría de semigrupos o teoría de sumas cero?

Toda continuación debe distinguir bloques consecutivos de subsecuencias arbitrarias y conservar el orden de los factores en el caso no abeliano.
