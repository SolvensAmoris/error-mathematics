# SMITH CHART: COMPENSACIÓN DE INDUCTANCIA PARÁSITA EN UNA ADAPTACIÓN EN PARALELO

**Autor:** Luis Alberto Burciaga Miker  
**Proyecto:** Solvens Amoris · error-mathematics  
**Tipo:** derivación matemática y caso numérico de RF  
**Versión:** v0.1  
**Estado:** DERIVACIÓN ANALÍTICA / MODELO IDEALIZADO / NO ES VALIDACIÓN EXPERIMENTAL  
**Fecha:** 11 de diciembre de 2026

## 1. Objetivo

Cuantificar cómo una inductancia serie parásita modifica una adaptación en paralelo diseñada con un capacitor ideal, y derivar el valor compensado del capacitor para recuperar la adaptación a una frecuencia especificada.

El caso utiliza una carga normalizada \(z_L=0.5+j0.5\), una impedancia característica \(Z_0=50\,\Omega\), frecuencia \(f=1\,\text{GHz}\) e inductancia parásita serie \(L_s=0.5\,\text{nH}\).

La derivación principal supone \(R_s=0\). Esta hipótesis permite aislar el efecto de \(L_s\). No representa un capacitor físico completo ni certifica un resultado medido.

## 2. Adaptación ideal de referencia

La impedancia normalizada de carga es:

\[
z_L=0.5+j0.5
\]

Su admitancia normalizada:

\[
y_L=\frac{1}{z_L}
=\frac{1}{0.5+j0.5}
=1-j1
\]

Para adaptar a \(z=1\), se requiere \(y_T=1+j0\). Por tanto, la rama en paralelo debe aportar:

\[
y_p=+j1
\]

Con \(Z_0=50\,\Omega\), la admitancia característica es:

\[
Y_0=\frac{1}{Z_0}=0.02\,\text{S}
\]

La susceptancia física requerida es:

\[
B_p=+0.02\,\text{S}
\]

Para un capacitor ideal, \(B_C=\omega C\), de modo que:

\[
C_{ideal}=\frac{0.02}{2\pi f Z_0}
=\frac{1}{2\pi f Z_0}
\]

Con \(f=1\,\text{GHz}\):

\[
C_{ideal}=3.183098862\,\text{pF}
\]

Este valor produce adaptación exacta únicamente en el modelo sin parásitos.

## 3. Modelo con inductancia serie parásita

Se modela la rama capacitiva mediante una inductancia serie \(L_s\) y una capacitancia \(C\), sin resistencia serie:

\[
Z_p=j\omega L_s+\frac{1}{j\omega C}
=j\left(\omega L_s-\frac{1}{\omega C}\right)
\]

La rama debe conservar la susceptancia física requerida \(+j0.02\,\text{S}\). Para una rama puramente reactiva, esto equivale a:

\[
Z_p=-j50\,\Omega
\]

Por tanto:

\[
\omega L_s-\frac{1}{\omega C}=-50
\]

Despejando \(C\):

\[
\frac{1}{\omega C}=50+\omega L_s
\]

\[
\boxed{C_{comp}=\frac{1}{\omega(50+\omega L_s)}}
\]

Sustituyendo \(\omega=2\pi\times10^9\,\text{rad/s}\) y \(L_s=0.5\times10^{-9}\,\text{H}\):

\[
X_L=\omega L_s=3.141592654\,\Omega
\]

\[
C_{comp}
=\frac{1}{2\pi(10^9)(50+3.141592654)}
\]

\[
\boxed{C_{comp}=2.994922341\,\text{pF}}
\]

El valor compensado es aproximadamente 5.9117 % menor que el valor ideal:

\[
\frac{C_{comp}-C_{ideal}}{C_{ideal}}\times100
=-5.9117\%
\]

## 4. Verificación de la adaptación

Con el capacitor compensado:

\[
X_C=-\frac{1}{\omega C_{comp}}
=-53.141592654\,\Omega
\]

La reactancia total de la rama es:

\[
X_p=X_L+X_C
=3.141592654-53.141592654
=-50\,\Omega
\]

Así:

\[
Z_p=-j50\,\Omega
\]

\[
Y_p=\frac{1}{Z_p}=+j0.02\,\text{S}
\]

La admitancia física de la carga original es:

\[
Y_L=Y_0(1-j1)=0.02-j0.02\,\text{S}
\]

Al conectar la rama en paralelo:

\[
Y_T=Y_L+Y_p
=(0.02-j0.02)+j0.02
=0.02\,\text{S}
\]

Entonces:

\[
Z_T=\frac{1}{Y_T}=50\,\Omega
\]

\[
\Gamma=\frac{Z_T-Z_0}{Z_T+Z_0}=0
\]

**Resultado analítico:** la compensación recupera la adaptación exacta en el modelo especificado.

## 5. Contraste: usar el capacitor ideal sin compensar

Si se conserva \(C_{ideal}=3.183098862\,\text{pF}\) y se incorpora \(L_s=0.5\,\text{nH}\):

\[
X_p=3.141592654-50=-46.858407346\,\Omega
\]

La susceptancia de esa rama es:

\[
B_p=-\frac{1}{X_p}
=0.0213408875\,\text{S}
\]

Por tanto:

\[
Y_T=0.02+j0.0013408875\,\text{S}
\]

La impedancia total calculada es:

\[
Z_T\approx49.7763-j3.3372\,\Omega
\]

Y el coeficiente de reflexión:

\[
|\Gamma|\approx0.0335034
\]

\[
S_{11}=20\log_{10}|\Gamma|
\approx-29.50\,\text{dB}
\]

La discrepancia respecto de la adaptación ideal es pequeña, pero no nula. El cálculo coincide con el orden y los valores del ejemplo numérico sin compensación.

## 6. Límite del modelo: resistencia serie

Un capacitor físico puede requerir un modelo como:

\[
Z_C=R_s+j\left(\omega L_s-\frac{1}{\omega C}\right)
\]

Si \(R_s>0\), la rama ya no es puramente reactiva. Ajustar \(C\) para corregir la susceptancia no elimina la conductancia adicional:

\[
\Re\left\{\frac{1}{R_s+jX}\right\}
=\frac{R_s}{R_s^2+X^2}>0
\]

Por ello, un único ajuste de capacitancia no garantiza simultáneamente la conductancia y susceptancia objetivo. La adaptación exacta puede requerir otro grado de libertad en la red, o un modelo y una optimización que incluyan pérdidas, geometría de pistas, vías, encapsulado y frecuencia.

La frecuencia de autorresonancia aproximada del conjunto \(L_s-C\) es:

\[
f_{SRF}=\frac{1}{2\pi\sqrt{L_sC}}
\]

Para \(L_s=0.5\,\text{nH}\) y \(C_{ideal}=3.1831\,\text{pF}\), resulta aproximadamente \(3.99\,\text{GHz}\). Esta cifra caracteriza el modelo LC concentrado; no sustituye la hoja de datos ni la caracterización S-parameter del componente y su montaje.

## 7. Registro epistemológico

| Afirmación | Estado | Alcance |
|---|---|---|
| \(y_L=1-j1\) | VERIFICADO | Identidad algebraica para la carga especificada |
| \(C_{ideal}=3.1831\,\text{pF}\) | VERIFICADO | Modelo ideal, 50 Ω y 1 GHz |
| \(C_{comp}=2.9949\,\text{pF}\) | VERIFICADO | Modelo serie \(L_s-C\), \(R_s=0\) |
| \(\Gamma=0\) con \(C_{comp}\) | VERIFICADO | Resultado analítico bajo las hipótesis declaradas |
| Adaptación de un componente comercial real | NO DEMOSTRADO | Requiere datos del componente, layout y medición |
| Adaptación de banda ancha | NO DEMOSTRADO | El cálculo corresponde a un solo punto de frecuencia |

## 8. Conclusión

La Carta de Smith y la suma de admitancias resuelven la adaptación ideal. Al introducir una inductancia serie parásita, la susceptancia de la rama cambia y el punto deja de coincidir con el centro. En el modelo LC idealizado, la compensación se obtiene reduciendo el capacitor de 3.1831 pF a 2.9949 pF.

La conclusión no es que un capacitor comercial de 2.995 pF garantice adaptación perfecta. La conclusión demostrada es más precisa: **para el circuito concentrado especificado, con \(R_s=0\), \(L_s=0.5\,\text{nH}\), \(Z_0=50\,\Omega\) y \(f=1\,\text{GHz}\), ese valor compensa exactamente la reactancia serie y produce \(\Gamma=0\).**

El paso experimental posterior debe sustituir los parámetros hipotéticos por el modelo medido o publicado del componente y del montaje, y contrastar el resultado mediante S-parameters o VNA.
