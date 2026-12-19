# ACFI-001 v0.4 — Preregistro: ablación pareada de la posición del reposo

**Estado:** preregistrado en esta rama; pendiente de digest verificado y ejecución CI.  
**Versión del protocolo:** 0.4. No sustituye ni modifica v0.1, v0.2 o v0.3; las versiones anteriores permanecen cerradas.  
**Clasificación:** computación sintética preregistrada dentro del simulador fenomenológico v0.1.  
**Ejecución física:** ninguna.

## 1. Pregunta

¿Un reposo interno en una secuencia escalonada reduce el pico térmico modelado frente a la misma secuencia con todos los slots de reposo desplazados al final o al inicio, manteniendo iguales energía, horizonte, potencia máxima, multiconjunto de potencias, número de slots de reposo y orden relativo de los slots activos?

La comparación es pareada: cada schedule fuente genera exactamente tres schedules relacionados, I, T y L. No se seleccionan subconjuntos ni se deduplican pares.

## 2. Simulador fijo

Sin cambios en las ecuaciones respecto a v0.3:
- ecuaciones del modelo v0.1 en `MODEL.md`;
- energía total 40;
- horizonte 2.4;
- 12 slots de 0.2;
- potencia máxima 20;
- parámetros base de `BASE_PARAMETERS`: ambiente 0, capacidad térmica 10, conductancia 0.5, umbral inferior 1.5, umbral de fusión 5, tasa de cristalización 0.8 y tasa de fusión 1;
- condiciones de latente: L0 = 0 y L1 = 1. L1 es ilustrativa, no calibrada;
- resoluciones temporales: dt = 0.01, 0.005 y 0.0025.

Se permite instrumentar el ledger por paso para describir exportación de calor y cambios de orden durante reposo/actividad. Esa instrumentación no puede alterar las ecuaciones ni el orden de actualización del simulador.

## 3. Conjunto fuente

El conjunto fuente es la familia C de v0.3: exactamente 613 schedules escalonados de 12 slots con al menos un reposo interno, es decir, potencia cero estrictamente entre el primer y último slot activo.

No se seleccionan subconjuntos. Los 613 schedules se emparejan y evalúan.

## 4. Operadores de emparejamiento

Para cada schedule fuente c con vector p = (p1, …, p12):

- **Arm I (interno):** c sin modificación.
- **Arm T (reposo final):** mover todos los slots de potencia cero al final, conservando exactamente el orden relativo de todos los slots activos.
- **Arm L (reposo inicial):** mover todos los slots de potencia cero al inicio, conservando exactamente el orden relativo de todos los slots activos.

Cada c produce un triplete I/T/L y dos pares principales: I-T e I-L.

Propiedades que deben verificarse por prueba automatizada para los 613 tripletes:
- misma suma de energía, con tolerancia absoluta 1e-12;
- mismo horizonte y número de slots;
- mismo multiconjunto de potencias;
- mismo número de slots de reposo;
- mismo orden relativo del vector de potencias positivas;
- T(c) y L(c) no contienen reposos internos y pertenecen a la definición de familia B de v0.3;
- conteo exacto de 613 schedules fuente, 613 pares I-T y 613 pares I-L.

No se deduplican schedules transformados entre pares: la unidad de análisis es el emparejamiento con su schedule fuente.

## 5. Métricas pareadas

Para cada par (I,T) y (I,L):

- Δpico = pico(I) − pico(control);
- Δorden = orden_final(I) − orden_final(control).

Una diferencia material de pico requiere Δpico ≤ −1e-3. La preservación de orden requiere Δorden ≥ −1e-12.

Un par es una **mejora material de I** si cumple ambas condiciones. La fracción de mejora se calcula sobre los 613 pares, sin exclusiones.

## 6. Reglas de decisión preregistradas

Para cada condición de latente L ∈ {L0,L1}:

- **Soporte I frente a T:** fracción de mejoras materiales I-T ≥ 0.75.
- **Soporte I frente a L:** fracción de mejoras materiales I-L ≥ 0.75.
- **Soporte conjunto:** se cumplen ambas fracciones y el mejor schedule global de I tiene pico estrictamente menor que los mejores schedules globales de T y L (diferencia estricta superior a 1e-12), con orden terminal de I no inferior al de cada control por más de 1e-12.

El mejor schedule global de cada brazo se selecciona lexicográficamente: maximizar orden terminal; entre órdenes empatados dentro de 1e-12, minimizar pico térmico; resolver empates restantes por ID.

**Resultado global:**
- **APOYADO** solo si existe soporte conjunto en L0 y L1, y al menos 75% de los 81 escenarios de sensibilidad de cada condición de latente también cumple soporte conjunto.
- **FALSADO** si en L0 o L1 alguna fracción pareada de mejora material es menor que 0.50, o si el mejor schedule de T o L iguala o supera al mejor I en pico térmico y su orden terminal no es inferior al de I dentro de 1e-12.
- **NO CONCLUYENTE** en cualquier otro caso.

La afirmación sometida a prueba es que la posición interna del reposo aporta una ventaja en este modelo, más allá de la mera presencia de slots de inactividad. Un resultado no permite inferir causalidad física ni generalizar fuera del simulador.

## 7. Diagnóstico de mecanismo (descriptivo, no confirmatorio)

Si L1 cumple soporte conjunto, registrar para los 613 tripletes de la condición base L1, por brazo I/T/L:
- calor exportado firmado durante slots de reposo;
- calor exportado firmado durante slots activos;
- instante y tipo de slot (activo/reposo) donde aparece el pico;
- cambio neto del orden durante slots de reposo.

Los diagnósticos se calculan desde el ledger por paso. No se usan para seleccionar schedules ni para decidir el resultado. Si L1 no cumple soporte conjunto, registrar que el diagnóstico no se calculó por no cumplirse su condición preregistrada.

## 8. Sensibilidad y convergencia

**Sensibilidad:** 81 escenarios factoriales (factores 0.5, 1.0 y 1.5 para cada uno de `crystallization_rate`, `melt_rate`, `crystallization_low` y `melt_threshold`). Ejecutar el pipeline pareado completo en cada escenario, de forma independiente para L0 y L1. No fijar schedules seleccionados desde la condición base. Reportar fracciones I-T e I-L, selección global por brazo y soporte conjunto por escenario.

**Convergencia:** para cada L, repetir la evaluación completa de los 613 tripletes en dt = 0.01, 0.005 y 0.0025. Los IDs de los mejores schedules I/T/L deben permanecer estables en las tres resoluciones. Las diferencias absolutas en pico y orden entre dt = 0.005 y dt = 0.0025 deben ser ≤ 1e-3 para los tres brazos.

## 9. Pruebas automatizadas requeridas antes de la ejecución

- fuente C contiene exactamente 613 schedules únicos;
- operadores T y L conservan energía, horizonte, multiconjunto, número de reposos y orden de potencias activas;
- T(c) y L(c) pertenecen a la definición de B para los 613 casos;
- conteo exacto de 613 tripletes, 613 pares I-T y 613 pares I-L;
- digest SHA-256 del preregistro verificado en CI antes de ejecutar la búsqueda;
- toda ejecución preserva JSON crudo con digest, commit fuente, runtime Python, condiciones, resultados pareados y comprobaciones numéricas.

## 10. Límites

- Parámetros adimensionales ilustrativos, no calibrados a ningún material.
- El orden es un proxy fenomenológico, no cristalinidad medida.
- Esta prueba contrasta posiciones del reposo; no compara reposo contra ausencia de reposo.
- Mover los ceros cambia la posición temporal absoluta de los slots activos, aunque conserva su orden relativo y sus valores.
- No hay resultados sobre hardware, consumo real, recuperación de calor, dispersión electrónica ni comportamiento de materiales.
- Solo computación sintética.

## 11. Ejecución y control de cambios

1. Commit de este preregistro.
2. Calcular y registrar su digest SHA-256 en `PREREGISTRATION-v0.4.sha256`.
3. Verificar el digest en CI antes de cualquier búsqueda v0.4.
4. Ejecutar tests, búsqueda base, sensibilidad y convergencia.
5. Preservar el artefacto JSON crudo y la procedencia.
6. Cualquier cambio en ecuaciones, operadores, umbrales, malla, reglas de decisión o sensibilidad exige una versión nueva y un digest nuevo.

No inspeccionar resultados antes de que el preregistro y su digest estén fijados y CI haya completado la ejecución.
