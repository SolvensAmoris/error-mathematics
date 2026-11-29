# DB-002 — Puente de segmentos modulares

**Estado:** RECONSTRUCCIÓN; demostración principal verificada. Sigue abierta la búsqueda de mecanismos alternativos.  
**Objetivo:** en toda secuencia de (n\geq1) enteros existe algún segmento consecutivo no vacío cuya suma es divisible por (n).

## 1. Enunciado exacto

Para todo entero (n\geq1) y toda secuencia (a_1,\ldots,a_n\in\mathbb Z), existen índices (1\leq r\leq s\leq n) tales que

\[
n\mid\sum_{k=r}^{s}a_k.
\]

En esta formulación la secuencia tiene exactamente (n) términos. Una secuencia con más de (n) términos también satisface la conclusión al aplicar el teorema a cualquier bloque elegido de sus primeros (n) términos. El enunciado no es válido para secuencias arbitrariamente más cortas.

## 2. Troncos y conectores

### P1 — Conteo finito / principio del palomar

Si se asignan más objetos que categorías, al menos dos objetos quedan en la misma categoría.

### P2 — Congruencia y divisibilidad

Para enteros (x,y,n), con (n\geq1),

\[
x\equiv y\pmod n\quad\Longleftrightarrow\quad n\mid(x-y).
\]

### P3 — Identidad de diferencia de sumas prefijas

Definimos

\[
S_0=0,\qquad S_j=\sum_{k=1}^{j}a_k.
\]

Para (0\leq i<j\leq n),

\[
S_j-S_i=\sum_{k=i+1}^{j}a_k.
\]

Este es un conector entre la representación acumulada y la secuencia original. Es una identidad, no un principio de existencia.

## 3. Ensamblaje A: separar casos

Consideremos (S_1,\ldots,S_n) módulo (n).

- Si algún (S_j\equiv0\pmod n), el prefijo (a_1,\ldots,a_j) es el segmento requerido.
- De lo contrario, los (n) residuos pertenecen a las (n-1) clases no nulas. Por P1, dos coinciden: (S_i\equiv S_j\pmod n) para ciertos (1\leq i<j\leq n).
- Por P2 y P3, (n\mid S_j-S_i=\sum_{k=i+1}^{j}a_k). Como (i<j), el segmento no está vacío.

## 4. Ensamblaje B: incluir la suma inicial

Consideremos (S_0,S_1,\ldots,S_n). Hay (n+1) valores y solo (n) clases de residuos módulo (n). Por tanto, dos tienen el mismo residuo y existen (0\leq i<j\leq n) tales que (S_i\equiv S_j\pmod n). P2 y P3 dan el segmento no vacío requerido.

El ensamblaje B es más compacto. No elimina el principio del palomar; reúne los casos de residuo cero y de repetición de residuos no nulos en un solo conteo.

## 5. Aclaración de dependencias

P2 y P3 cumplen funciones distintas, pero sus fundamentos matemáticos no son completamente ajenos. La congruencia se define mediante la divisibilidad de una diferencia, mientras que P3 identifica esa diferencia con la suma de un segmento consecutivo. Mantener separados sus papeles no exige afirmar independencia lógica absoluta.

## 6. Auditoría de sustitución

Una sustitución propuesta para P1 debe identificar exactamente qué garantiza índices (i<j) con residuos iguales, bajo las hipótesis aplicables.

Preguntas de auditoría:

1. ¿Qué afirma el candidato y bajo qué supuestos?
2. ¿Garantiza un residuo repetido entre las sumas prefijas pertinentes?
3. ¿La garantía vale para todo (n) y toda secuencia de enteros del alcance?
4. ¿Utiliza conteo finito directamente o con otro nombre?
5. Si no, ¿qué propiedad estructural independiente proporciona la garantía?
6. ¿La congruencia resultante sigue produciendo un segmento no vacío mediante P2 y P3?

Clasificación:
- **INVÁLIDO:** no garantiza el par requerido o incumple sus hipótesis.
- **REFORMULACIÓN:** expresa la misma garantía de conteo con otro lenguaje.
- **ORGANIZACIÓN ALTERNATIVA:** cambia la disposición de la demostración, pero conserva la garantía subyacente.
- **CANDIDATO A MECANISMO GENUINO:** una propiedad demostrada por separado garantiza el par sin depender del mismo argumento de conteo finito. La etiqueta es provisional hasta completar la auditoría.

## 7. Mecanismos candidatos examinados

### Lenguaje de grupos: \(\mathbb Z/n\mathbb Z\)

Las sumas prefijas pueden verse como elementos del grupo aditivo finito \(\mathbb Z/n\mathbb Z\). Si dos sumas prefijas coinciden, su diferencia es el elemento identidad. Sin embargo, garantizar un elemento repetido entre (n+1) sumas prefijas en un grupo de orden (n) sigue siendo el argumento de conteo finito. Es una organización algebraica útil, no una sustitución independiente.

### Cociclo de diferencias

Para (D_{ij}=S_j-S_i), donde (i<j<k),

\[
D_{ij}+D_{jk}=D_{ik}.
\]

La identidad es válida sobre los enteros y después de reducir módulo cualquier módulo positivo. Organiza y propaga relaciones, pero por sí sola no fuerza que algún (D_{ij}\equiv0\pmod n).

También se consideró la identidad ponderada

\[
\sum_{0\leq i<j\leq n}D_{ij}
=\sum_{k=1}^{n}k(n+1-k)a_k.
\]

La identidad es válida, pero que una suma de términos sea divisible por (n) no implica que alguno de sus términos lo sea.

### Reflexión de intervalos

Para coordenadas de intervalo (0\leq i<j\leq n), definimos

\[
\rho(i,j)=(n-j,n-i).
\]

Está bien definida y satisface \(\rho^2(i,j)=(i,j)\). Refleja el intervalo de términos (a_{i+1},\ldots,a_j) en (a_{n-j+1},\ldots,a_{n-i}). Para secuencias arbitrarias, sus sumas no necesariamente coinciden. Si la secuencia es palindrómica, los intervalos reflejados sí tienen sumas iguales.

La involución por sí sola no garantiza un intervalo fijo ni un residuo cero.

### Inducción sobre el módulo

El teorema directo para módulo (m) no implica automáticamente el caso (m+1), porque cambia el módulo. Una afirmación de inducción más fuerte debe contener información realmente adicional y una transición válida; no puede limitarse a repetir el objetivo como hipótesis inductiva.

## 8. Resultado actual

**Teorema principal:** demostrado mediante los ensamblajes A y B.  
**Alternativa al conteo finito:** no encontrada.  
**Resultado metodológico útil:** cambiar la representación puede simplificar un argumento sin cambiar su mecanismo subyacente de existencia.  
**¿Se afirma un teorema nuevo?:** No.  
**¿Se afirma una demostración nueva?:** No.

## 9. Pregunta abierta

¿Puede una propiedad algebraica o estructural demostrada por separado forzar que dos sumas prefijas coincidan módulo (n) para toda secuencia de enteros de longitud (n), sin depender del mismo argumento de conteo finito? Todo candidato debe demostrarse y auditarse para detectar conteo oculto.
