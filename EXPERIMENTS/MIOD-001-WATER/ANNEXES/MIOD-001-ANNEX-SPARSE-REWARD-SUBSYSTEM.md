# MIOD-001 — Anexo: criterio metodológico comparativo del subsistema de recompensa escasa

**Tipo:** criterio metodológico comparativo  
**Estado:** HIPÓTESIS / PENDIENTE  
**Fecha:** 2026-11-25 (America/Tijuana)  
**Protocolo principal:** `EXPERIMENTS/MIOD-001-WATER/protocol.md` v0.1; este anexo no modifica el protocolo.  
**SHA del archivo del protocolo principal:** `fd5b203545a87af4f546cd946951df2a5ccfd3ba`  
**HEAD principal al crear el anexo:** `4f69be0b484cc99d313557c251683b0a5f48f624`  
**Registrado por:** Luis Burciaga, mediante Zorra

## Referencia externa (únicamente)

Xu, Guowei; Yuksekgonul, Mert; Zou, James. *Sparse Reward Subsystem in Large Language Models*. arXiv:2602.00986. v1 enviada el 1 de febrero de 2026; v3 revisada el 4 de noviembre de 2026; NeurIPS 2026.  
https://arxiv.org/abs/2602.00986  
Código: https://github.com/zou-group/reward_subsystem

Este anexo cita el artículo como estrategia experimental. No incorpora sus resultados como evidencia de MIOD.

## Regla

```
SELECCIÓN_ESTADÍSTICA ≠ SELECCIÓN_FUNCIONAL
```

No confundir la selección estadística con la selección funcional.

## Qué hace el artículo (solo evidencia externa)

1. **Sondeo:** identifica dimensiones predictivas en estados ocultos.
2. **Poda:** identifica un subconjunto compacto; menos del 1 % de las neuronas basta para preservar la predicción de valor (AUC).
3. **Ablación:** prueba dependencia funcional; poner a cero el 1 % superior de neuronas de valor en una sola capa reduce la precisión en MATH500 mucho más que poner a cero un 1 % aleatorio.
4. **Señal de error:** las neuronas de dopamina codifican error TD / de predicción de recompensa por paso, lo que permite estudiar cambios posteriores.

Lo que el artículo **no** demuestra: que un LLM sea consciente de sus errores. Los autores señalan que los términos valor/dopamina son analogías de función computacional, coordenadas del flujo residual seleccionadas mediante sondeo supervisado, no tipos celulares caracterizados biológicamente. También indican que los experimentos de intervención son preliminares y que persisten factores de confusión (por ejemplo, estabilidad del sondeo y magnitudes grandes de activación).

## Hipótesis comparativa (MIOD-001)

Esta es una hipótesis comparativa, **no** un resultado de MIOD. A la fecha de este anexo no se han recopilado ni analizado datos físicos bajo el protocolo v0.1.

Investigar si MIOD-001 y el artículo describen dos aspectos de un fenómeno más general: selección de información y transformación funcional producida por el error. No afirmar que MIOD y el artículo dicen lo mismo.

Mantener separados tres niveles en MIOD-001:

- **Información disponible:** presente / decodificable en el sistema.
- **Información seleccionada:** retenida bajo un criterio de selección definido.
- **Información que modifica la conducta:** cambio que altera la organización o conducta posterior del sistema.

## Dos preguntas independientes

**P1 — Selección:** ¿Qué componente es necesario para producir o mantener la reorganización?

**P2 — Discrepancia:** ¿La diferencia entre el estado esperado y el observado predice una transformación posterior?

## Pregunta adicional (específica de MIOD)

**P3 — Destino de una modificación:** ¿Qué determina si una modificación del sistema se conserva, se descarta o se incorpora a una nueva organización?

El artículo no responde P3. Requiere seguimiento longitudinal: observación después de retirar la perturbación, periodo de recuperación y ensayos repetidos (protocolo §4, §5 y §7), distinguiendo descarte, conservación e incorporación como resultados separados.

## Controles necesarios antes de afirmar necesidad

Antes de interpretar un resultado de supresión como necesidad, se requieren todos los siguientes:

1. **Ablación/supresión aleatoria equivalente:** una supresión de la misma magnitud, aplicada a componentes elegidos al azar, no produce la misma pérdida.
2. **Control de componentes no predictivos:** suprimir un componente no predictivo / no seleccionado no produce la misma pérdida.
3. **Reversibilidad:** el efecto se revierte (o se demuestra que no se revierte, registrando ese resultado) al retirar la supresión, cuando la reversibilidad sea aplicable a la intervención.
4. **Funciones basales intactas:** comprobar que las funciones basales del sistema permanecen intactas durante la intervención.

## Advertencia explícita

> La pérdida de una función tras una supresión no demuestra necesidad específica si la intervención también deteriora las funciones basales del sistema.

La pérdida tras una supresión no constituye, por sí sola, evidencia de necesidad específica.

## Separación de evidencia

- La evidencia de Xu et al. es evidencia externa sobre LLM.
- La evidencia de MIOD-001 es evidencia experimental sobre agua bajo vibración controlada.
- No mezclar ambas. Ninguna afirmación de este anexo cuenta como evidencia experimental de MIOD.
- No adaptar el experimento al resultado que se espera encontrar.

## Orden de trabajo

1. Cerrar primero las definiciones operativas de MIOD-001 (variables del protocolo §3, observables §5 y plan de análisis §7, incluidos resultado primario, criterios de exclusión y criterios de aceptación / limitación / rechazo).
2. Después ejecutar los experimentos.
3. Mantener la hipótesis de este anexo como HIPÓTESIS / PENDIENTE hasta probarla bajo esas definiciones cerradas.
