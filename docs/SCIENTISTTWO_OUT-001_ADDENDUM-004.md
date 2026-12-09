# ADDENDUM 004: OUT-001
## Inspección del operador de curvatura y prueba sintética de dependencia del orden

**Expediente:** OUT-001 (`Health_Cartan-DEC-MiAE.pdf`)  
**Autor del expediente:** Luis Alberto Burciaga Miker  
**Proyecto:** Solvens Amoris · error-mathematics  
**Tipo:** Addendum de auditoría de implementación y prueba sintética  
**Estado:** INSPECCIÓN ESTÁTICA DOCUMENTADA / RESULTADO SINTÉTICO REEJECUTADO / VALIDACIÓN EN ESTRUCTURAS PROTEICAS PENDIENTE  
**Fecha de corte:** 9 de diciembre de 2026  
**Reimplementación inspeccionada:** `l1Ha/cartan-dec-miae`  
**Blob de `cartan_dec/geometry.py`:** `37e20e41fc4fcd6999f0ee7825b467becc8b9cbe`

> **Alcance y procedencia.** l1Ha es una reimplementación independiente, no el código de los autores de OUT-001. La inspección del archivo es estática. La prueba numérica descrita abajo es sintética y fue reconstruida/re-ejecutada de forma independiente sobre las fórmulas documentadas; no constituye ejecución de la suite original de l1Ha, replicación del entrenamiento ni validación sobre TEDBench. Las conclusiones del Addendum 002 sobre las ecuaciones del artículo siguen condicionadas al cotejo de la transcripción con el PDF íntegro.

---

## 1. OBJETIVO Y DISTINCIÓN ALGEBRAICA

Este addendum examina la operación implementada por `triangle_curvature()` y mide su sensibilidad al orden de los enlaces en un ciclo SO(3) controlado.

Se mantienen separados dos objetos:

1. **Holonomía matricial exacta:** producto ordenado de las rotaciones relativas.
2. **Descriptor algebraico implementado:** suma de logaritmos de enlaces más un término de conmutador truncado.

Que la primera sea identidad por telescopía no obliga a que la suma vectorial truncada sea cero. Tampoco convierte automáticamente el residuo de esa suma en curvatura geométrica intrínseca.

## 2. INSPECCIÓN ESTÁTICA DE l1Ha

En el blob identificado de `cartan_dec/geometry.py`, `triangle_curvature()` construye el descriptor a partir de:

\[
\Omega_f=A+B+C+\frac12(A\times B),
\]

donde los vectores representan elementos de \(\mathfrak{so}(3)\) mediante la identificación usual con vectores de rotación.

En el bloque inspeccionado:

- se suman directamente los tres vectores de conexión;
- el conmutador se representa mediante el producto vectorial de los dos primeros;
- no aparece una operación explícita de transporte paralelo ni una acción adjunta aplicada a los otros enlaces antes de esa suma.

**Límite interpretativo:** esto verifica la ausencia de una operación explícita de transporte/acción adjunta en ese bloque de código. La afirmación de que los términos pertenecen a espacios tangentes distintos, y la transformación exacta que deberían recibir, depende de la trivialización y de la convención de marcos adoptadas. La inspección por sí sola no resuelve esa cuestión geométrica.

La fórmula descrita corresponde a l1Ha. No se atribuye automáticamente al código original del artículo.

## 3. PRUEBA SINTÉTICA SO(3)

### 3.1 Construcción

Se generaron tres marcos SO(3) mediante `numpy.default_rng(7)`, con escala de rotación de 0.25 rad, y se definió el ciclo orientado:

\[
0\rightarrow1\rightarrow2\rightarrow0.
\]

Los enlaces se construyeron como:

\[
A=\omega_{01},\qquad B=\omega_{12},\qquad C=\omega_{20}.
\]

Se evaluaron:

\[
S=A+B+C,\qquad
K=\frac12(A\times B),\qquad
\Omega=S+K.
\]

### 3.2 Magnitudes y residuos

| Medición | Resultado |
|---|---:|
| \(\|A\|\) | 0.342435696951 rad |
| \(\|B\|\) | 0.521651036625 rad |
| \(\|C\|\) | 0.266391190698 rad |
| Residuo de reconstrucción matricial de enlaces | orden \(10^{-16}\) |
| Residuo de holonomía matricial del ciclo | orden \(10^{-16}\) |
| \(\|S\|\) | 0.040632953266 |
| \(\|K\|\) | 0.040772813455 |
| \(\|\Omega\|\) | 0.005703505677 |
| Coseno angular entre \(S\) y \(K\) | -0.990188318001 |

Los residuos de orden \(10^{-16}\) son errores de redondeo de punto flotante compatibles con la identidad matricial exacta; no son una holonomía física pequeña distinta de cero.

### 3.3 Dependencia del orden

Los siguientes residuos son **máximos absolutos componente a componente** entre el descriptor original y el descriptor recalculado bajo la permutación indicada. No son normas vectoriales.

| Comparación | \(S\) | \(K\) | \(\Omega\) |
|---|---:|---:|---:|
| Permutación cíclica | \(6.94\times10^{-18}\) | 0.007416246808 | 0.007416246808 |
| Reversión, comparando con la transformación esperada \(-X\) | \(6.94\times10^{-18}\) | 0.007416246808 | 0.007416246808 |

La suma \(S\) conserva el valor bajo permutación cíclica y satisface la comparación de signo bajo la reversión ensayada, dentro del redondeo. El término \(K\) y la suma \(\Omega\) presentan los residuos indicados bajo esas mismas comparaciones.

La convención exacta de orientación, la identificación de los marcos y la regla de transformación de los componentes deben fijarse antes de convertir esta observación en una afirmación general sobre antisimetría de una 2-forma o covariancia geométrica.

## 4. INTERPRETACIÓN LIMITADA

En esta configuración sintética:

1. La holonomía matricial exacta se cierra por telescopía, con residuo numérico de orden \(10^{-16}\).
2. La suma \(S\) es prácticamente invariante bajo la permutación cíclica ensayada.
3. El término de conmutador \(K\), y por tanto \(\Omega\), muestran dependencia del orden bajo las comparaciones definidas.
4. \(S\) y \(K\) son casi antiparalelos: el coseno angular es -0.9902. Por ello, \(\|\Omega\|\) queda muy por debajo de las magnitudes individuales de ambos términos.

La prueba muestra una propiedad de la expresión vectorial evaluada en este caso controlado. No demuestra por sí sola que el operador sea inválido, que viole necesariamente los axiomas de una discretización exterior, ni que el residuo sea un artefacto en estructuras proteicas. Tampoco demuestra que los vectores deban transportarse mediante una acción adjunta concreta: esa conclusión requiere fijar primero las trivializaciones y las leyes de transformación.

## 5. LÍMITES Y VERIFICACIONES PENDIENTES

Este addendum **no demuestra**:

- que el modelo falle en clasificación o que sus métricas publicadas sean falsas;
- que la misma magnitud de residuo aparezca en estructuras proteicas reales;
- que la pérdida completa del artículo sea equivalente a la operación inspeccionada en l1Ha;
- que la fórmula examinada incumpla necesariamente una propiedad geométrica sin especificar la convención de marcos y orientación;
- que una variante con transporte adjunto corrija el problema.

La prueba exploratoria posterior que habría aplicado transporte adjunto no se incorpora como evidencia aceptada: su formulación exacta, código y procedimiento comparativo no se han reconstruido en este expediente.

**Pendientes:**

1. Recuperar y versionar el script exacto de la prueba sintética y registrar las versiones de dependencias y métricas utilizadas.
2. Fijar formalmente la trivialización, el espacio en que se expresan los enlaces y la ley de transformación bajo cambio de marco.
3. Reconstruir la prueba candidata con acción adjunta, incluyendo la transformación y el orden de composición.
4. Ejecutar una comparación controlada sobre estructuras proteicas reales, con datos, configuración y resultados trazables.
5. Cotejar la implementación y la pérdida con el PDF íntegro y, si existe, con código original de los autores.

## 6. MATRIZ DE ESTADO

| Elemento | Estado | Base |
|---|---|---|
| Suma directa y término cruz en el bloque inspeccionado de l1Ha | VERIFICADO ESTÁTICAMENTE | Blob de `geometry.py` indicado arriba |
| Transporte/acción adjunta explícitos en ese bloque | NO IDENTIFICADOS | Inspección estática |
| Holonomía matricial telescópica | DEMOSTRADA BAJO DEFINICIÓN | Addendum 002 |
| Residuo numérico de holonomía | REEJECUTADO, orden \(10^{-16}\) | Prueba SO(3) sintética |
| Residuos cíclicos y de reversión de \(S,K,\Omega\) | REEJECUTADOS | Métrica componente a componente definida en §3.3 |
| Cancelación angular entre \(S\) y \(K\) | REEJECUTADA | Coseno -0.990188318001 |
| Interpretación geométrica general del residuo | PENDIENTE | Requiere convención de marcos y transporte |
| Validación en estructuras proteicas / TEDBench | PENDIENTE | No ejecutada |
| Equivalencia con el código original del artículo | NO DEMOSTRADA | l1Ha es reimplementación independiente |

## 7. DICTAMEN

La inspección estática establece que el bloque de curvatura de l1Ha suma directamente los vectores de conexión y añade medio producto vectorial, sin una operación explícita de transporte paralelo o acción adjunta en ese bloque. La prueba sintética confirma que, para el ciclo SO(3) construido, la holonomía matricial exacta es identidad hasta redondeo, mientras que el descriptor truncado presenta dependencia del orden y una cancelación angular marcada.

La conclusión admisible es acotada: **la implementación examinada produce un descriptor algebraico cuya dependencia del orden debe justificarse respecto de la convención geométrica adoptada**. La evidencia disponible no permite declarar inválido el operador en general ni extrapolar el residuo a datos proteicos.

**Distinción central:** HOLONOMÍA MATRICIAL EXACTA = IDENTIDAD bajo la construcción indicada; DESCRIPTOR VECTORIAL TRUNCADO ≠ necesariamente cero.

**NO EVIDENCE → NO ACCEPTANCE.**
