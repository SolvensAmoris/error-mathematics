# ADDENDUM 002: OUT-001
## Análisis algebraico de la conexión, holonomía y curvatura discreta

**Expediente:** OUT-001 (`Health_Cartan-DEC-MiAE.pdf`)  
**Autor del expediente:** Luis Alberto Burciaga Miker  
**Proyecto:** Solvens Amoris · error-mathematics  
**Tipo:** Addendum de auditoría matemática  
**Estado:** HOLONOMÍA TELESCÓPICA DEMOSTRADA BAJO DEFINICIÓN / INTERPRETACIÓN DE LA CURVATURA PENDIENTE  
**Fecha de corte:** 9 de diciembre de 2026

> **Alcance y procedencia:** Este addendum examina las ecuaciones transcritas y aportadas para la auditoría de OUT-001. No se ha cotejado de manera independiente esta transcripción contra el binario íntegro del PDF en el commit ancla. Por tanto, las conclusiones matemáticas son condicionales a que las ecuaciones transcritas reproduzcan fielmente las definiciones del documento. No se evalúan aquí los resultados experimentales ni se atribuyen intenciones a los autores.

---

## 1. Definiciones examinadas

La transcripción atribuye al documento la conexión discreta:

\[
\omega_{ij}=\log(E_i^\top E_j)\in\mathfrak{so}(3),
\]

y la holonomía triangular:

\[
H_f=\exp(\omega_{ij})\exp(\omega_{jk})\exp(\omega_{ki}).
\]

También atribuye al documento la expresión:

\[
\Omega_f=\omega_{ij}+\omega_{jk}+\omega_{ki}
+\frac12[\omega_{ij},\omega_{jk}].
\]

Para abreviar, se define:

\[
A=\omega_{ij},\qquad B=\omega_{jk},\qquad C=\omega_{ki}.
\]

---

## 2. Holonomía telescópica

Si cada conexión se obtiene de los mismos marcos globales y la exponencial recupera la rotación relativa correspondiente,

\[
e^A=E_i^\top E_j,\quad
e^B=E_j^\top E_k,\quad
e^C=E_k^\top E_i,
\]

entonces:

\[
\begin{aligned}
H_f
&=(E_i^\top E_j)(E_j^\top E_k)(E_k^\top E_i)\\
&=E_i^\top(E_jE_j^\top)(E_kE_k^\top)E_i\\
&=E_i^\top I I E_i\\
&=I.
\end{aligned}
\]

La misma cancelación se extiende a cualquier ciclo cerrado construido exclusivamente con enlaces \(E_p^\top E_q\): los factores intermedios se cancelan y el producto total es la identidad.

**Resultado demostrado bajo las definiciones indicadas:** esta conexión es una conexión de tipo *pure gauge* y su holonomía en ciclos cerrados es trivial. En el sentido de holonomía discreta, es plana.

La conclusión presupone que \(\exp(\log U)=U\) para cada rotación relativa utilizada. La elección de rama puede cambiar la representación algebraica del logaritmo, pero no esta identidad matricial cuando la exponencial devuelve el enlace original.

---

## 3. Curvatura y expansión BCH

Para tres factores independientes, la expansión BCH general hasta segundo orden es:

\[
\log(e^Ae^Be^C)
=A+B+C+
\frac12\bigl([A,B]+[A,C]+[B,C]\bigr)
+O(3).
\]

La expresión atribuida al documento,

\[
\Omega_f=A+B+C+\frac12[A,B],
\]

no coincide con esa expansión general: omite los términos \([A,C]\) y \([B,C]\).

Sin embargo, en la construcción examinada los factores no son independientes. La holonomía telescópica implica:

\[
e^Ae^Be^C=I,
\qquad
e^C=e^{-B}e^{-A}.
\]

En una vecindad donde se puedan usar ramas locales compatibles del logaritmo, BCH da:

\[
C=\log(e^{-B}e^{-A})
=-A-B-\frac12[A,B]+O(3).
\]

Por tanto:

\[
A+B+C+\frac12[A,B]=O(3).
\]

**Conclusión corregida:** la expresión del documento no es la BCH general de tres factores independientes. No obstante, bajo el cierre telescópico de esta conexión, puede cancelar hasta segundo orden. No corresponde declarar que necesariamente falla como aproximación de segundo orden en esta construcción particular.

La notación \(O(3)\) expresa términos cúbicos y superiores en una expansión local para rotaciones pequeñas. No constituye una cota numérica del error para las rotaciones finitas presentes en los datos.

Quedan sin demostrar:
1. Que el documento derive la fórmula bajo la condición de cierre telescópico.
2. Que presente \(\Omega_f\) como una aproximación local y no como una curvatura exacta.
3. Que el residuo de orden superior sea pequeño en los datos utilizados.
4. Que exista una cota de error o una prueba de sensibilidad de \(\mathcal L_\Omega\) frente a una formulación exacta.

---

## 4. Consecuencias para \(\mathcal L_\Omega\)

Deben distinguirse dos escenarios.

**A. Conexión calculada exclusivamente a partir de marcos globales.**  
La holonomía exacta es identidad. La expresión truncada puede dejar un residuo de orden superior, pero ese residuo no demuestra la existencia de curvatura geométrica no trivial. Si \(\mathcal L_\Omega\) penaliza directamente dicho residuo, debe describirse con precisión qué propiedad está optimizando.

**B. Conexión independiente, predicha o modificada.**  
Si la implementación utiliza enlaces que no son simplemente \(E_i^\top E_j\), la cancelación telescópica podría no aplicarse. En ese caso se necesita la definición efectiva de la conexión y su correspondencia con el código.

**Estado:** el impacto sobre la función de pérdida permanece PENDIENTE de verificar. La transcripción de una ecuación no acredita por sí sola cómo se implementó.

---

## 5. Transformación local y afirmación de invariancia de gauge

Considérese el cambio local:

\[
E_i'=E_iR_i,\qquad R_i\in SO(3).
\]

El enlace transforma como:

\[
E_i'{}^\top E_j'
=R_i^\top(E_i^\top E_j)R_j.
\]

En consecuencia:

\[
\omega_{ij}'=
\log\left(R_i^\top e^{\omega_{ij}}R_j\right).
\]

Cuando \(R_i\ne R_j\), esto no es, en general, una conjugación simple del mismo elemento del álgebra de Lie. Por ello, \(\omega_{ij}\) no es un escalar invariante bajo transformaciones locales independientes.

Para un ciclo cerrado, los factores intermedios sí se cancelan y la holonomía transforma por conjugación en el nodo inicial:

\[
H_f'=R_i^\top H_fR_i.
\]

Por tanto, invariantes de clase de conjugación, como:

\[
\operatorname{Tr}(H_f),
\]

permanecen invariantes.

La norma de Frobenius de una cantidad de curvatura también puede ser invariante si esa cantidad transforma por conjugación. Esa propiedad no debe atribuirse automáticamente a la expresión truncada \(\Omega_f\): primero debe establecerse su regla de transformación.

---

## 6. Matriz de estado

| Afirmación | Estado | Fundamento |
|---|---|---|
| La holonomía es identidad | DEMOSTRADO BAJO DEFINICIÓN | Cancelación telescópica de enlaces derivados de marcos globales |
| \(A+B+C=0\) necesariamente | NO DEMOSTRADO | El álgebra es no abeliana |
| La expresión es BCH general de segundo orden | NO COINCIDE | Omite dos conmutadores |
| La expresión cancela hasta segundo orden bajo cierre telescópico local | DEMOSTRADO CONDICIONALMENTE | Relación dependiente entre \(A,B,C\) y BCH local |
| Error para rotaciones finitas | PENDIENTE | No hay cota numérica disponible |
| \(\omega_{ij}\) es gauge-invariant bajo cambios locales independientes | NO SUSTENTADO | Transformación dependiente de ambos extremos |
| \(\operatorname{Tr}(H_f)\) es gauge-invariant | DEMOSTRADO | Invariancia por conjugación |
| \(\mathcal L_\Omega\) aprende curvatura geométrica no trivial | NO DEMOSTRADO | Falta verificar la conexión efectiva y la pérdida implementada |

---

## 7. Verificaciones pendientes

1. Cotejar estas ecuaciones con el PDF íntegro y localizar posibles definiciones alternativas en apéndices o secciones posteriores.
2. Identificar cómo se calcula \(\Omega_f\) en la implementación efectiva.
3. Determinar si \(\mathcal L_\Omega\) opera sobre enlaces derivados de marcos globales o sobre conexiones independientes.
4. Verificar si existe una justificación o evaluación del residuo de orden superior.
5. Establecer la regla de transformación de las cantidades calificadas como invariantes.
6. Inspeccionar la construcción del grafo de contacto y de su 2-esqueleto.

---

## 8. Dictamen

Si la conexión se define exclusivamente como:

\[
\omega_{ij}=\log(E_i^\top E_j),
\]

y todos los enlaces de un ciclo se derivan de los mismos marcos globales, la holonomía de ese ciclo es la identidad.

La expresión propuesta para \(\Omega_f\) no coincide con la expansión BCH general de tres factores independientes. Sin embargo, bajo el cierre telescópico, puede cancelar hasta segundo orden. No procede calificarla como matemáticamente inválida a segundo orden sin considerar esa dependencia.

No se afirma que el modelo no funcione ni que sus resultados experimentales sean falsos. Se establece que la interpretación geométrica de la conexión y de la pérdida de curvatura no queda demostrada por las ecuaciones transcritas.

**Distinción central:**

**HOLONOMÍA EXACTA TRIVIAL ≠ RESIDUO DE CURVATURA TRUNCADA EXACTAMENTE CERO.**

**Siguiente paso:** auditar la construcción del grafo de contacto y de su 2-esqueleto, verificando cómo se definen las caras triangulares y qué estructura topológica sustenta la denominación DEC.
