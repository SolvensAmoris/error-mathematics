# DB-003 — Simetría de segmentos palindrómicos

**Estado:** EXPLORATORIO; se refutó una conjetura más fuerte y se demostró una consecuencia sobre órbitas.  
**Pregunta de investigación:** ¿Qué estructura adicional aporta una secuencia palindrómica al teorema de segmentos modulares?

## 1. Alcance y definiciones

Fijemos (n\geq1) y una secuencia palindrómica de enteros

\[
a_k=a_{n+1-k}\qquad(1\leq k\leq n).
\]

Representamos un segmento consecutivo no vacío mediante índices ((i,j)), donde (0\leq i<j\leq n), correspondientes a los términos (a_{i+1},\ldots,a_j). Su suma es

\[
D_{ij}=\sum_{k=i+1}^{j}a_k.
\]

Definimos la reflexión

\[
\rho(i,j)=(n-j,n-i).
\]

## 2. Lema de reflexión

Para todo intervalo válido, (ho(i,j)) también es válido y \(\rho^2(i,j)=(i,j)\).

El intervalo reflejado contiene los términos (a_{n-j+1},\ldots,a_{n-i}). Como la secuencia es palindrómica, la reflexión término a término da

\[
D_{n-j,n-i}=D_{ij}.
\]

Por tanto, la reflexión conserva las sumas de segmentos y, en particular, conserva la propiedad (n\mid D_{ij}).

## 3. Intervalos fijos

Un segmento es fijo bajo la reflexión exactamente cuando

\[
(i,j)=(n-j,n-i),
\]

lo que equivale a (i+j=n).

Estos son precisamente los intervalos simétricos respecto del centro de la secuencia.

La involución divide el conjunto de intervalos cuyas sumas son divisibles por (n) en:
- órbitas unitarias, que corresponden a intervalos centrados;
- órbitas de dos elementos, formadas por dos intervalos reflejados distintos con sumas iguales.

Esta es una descomposición en órbitas. Por sí sola no garantiza que exista un intervalo fijo.

## 4. Una conjetura más fuerte, refutada

**Conjetura C1:** toda secuencia palindrómica de longitud (n) contiene un segmento centrado no vacío cuya suma es divisible por (n).

Contraejemplo: tomemos (n=3) y la secuencia ((1,2,1)). Los intervalos centrados son:
- el término central, cuya suma es (2);
- la secuencia completa, cuya suma es (4).

Ninguna suma es divisible por (3). Por tanto, C1 es falsa.

El teorema general de segmentos modulares sigue siendo válido: los dos segmentos fuera del centro ((1,2)) y ((2,3)) tienen suma (3), y la reflexión los intercambia.

## 5. Corolario de DB-002

Por DB-002, al menos un intervalo tiene suma divisible por (n). En una secuencia palindrómica, su intervalo reflejado también tiene suma divisible por (n).

En consecuencia:

- existe al menos un intervalo centrado con suma divisible; o
- existen al menos dos intervalos divisibles distintos, intercambiados por reflexión.

Más precisamente, si (Q) es el conjunto de intervalos no vacíos cuyas sumas son divisibles por (n), entonces

\[
|Q|\equiv |\operatorname{Fix}(\rho|_Q)|\pmod2.
\]

Esto se sigue porque toda órbita que no es fija contiene exactamente dos elementos.

Es una consecuencia estructural válida, derivada de DB-002 y del lema de reflexión. No es una demostración independiente de DB-002 ni se afirma actualmente que sea un teorema nuevo.

## 6. Auditoría y estado

- La reflexión de índices está bien definida: VERIFICADO.
- La reflexión es una involución: VERIFICADO.
- La propiedad palindrómica iguala las sumas de intervalos reflejados: VERIFICADO.
- Siempre existe un intervalo centrado divisible: REFUTADO por ((1,2,1)) módulo 3.
- Existe al menos un intervalo divisible: HEREDADO de DB-002.
- Si no existe un intervalo centrado divisible, existen al menos dos soluciones reflejadas distintas: VERIFICADO.
- Sustitución independiente del conteo finito: NO ESTABLECIDA.

## 7. Próximas preguntas de investigación

1. ¿Puede la estructura de órbitas producir cotas inferiores útiles para el número de intervalos divisibles bajo condiciones adicionales?
2. ¿Qué restricciones sobre un palíndromo fuerzan la existencia de un intervalo centrado divisible?
3. ¿Puede una condición más débil que la palindromicidad conservar suficiente simetría de sumas para obtener un resultado útil?
4. ¿Puede demostrarse alguno de esos resultados sin importar simplemente el teorema de existencia de DB-002?
5. ¿Ya se conocen los resultados obtenidos? Se requiere una revisión bibliográfica antes de afirmar novedad.

## 8. Clasificación metodológica

**Resultado:** consecuencia válida sobre órbitas y contraejemplo a C1.  
**¿Se afirma un teorema nuevo?:** No.  
**¿Existe un mecanismo independiente de existencia?:** No.  
**Estado de investigación:** exploratorio; continuar solo con conjeturas precisas y búsqueda de contraejemplos.
