# MIOD-001 — Evaluación de indicadores sintéticos

**Estado:** piloto computacional; solo datos sintéticos; no constituye evidencia física. Versión 0.1.0.

Este módulo prueba si la correlación de Pearson y la distancia-correlación muestral (dCor) distinguen cambios seleccionados en valores y dependencia estadística. No simula física validada del agua ni puede establecer reorganización física.

## Corrección de C6

C6 compara Y2=X²+ε con Y4=X⁴+ε, donde X~U(-1,1). Ambas son funciones pares, por lo que sus correlaciones poblacionales de Pearson con X simétrica son cero. Sus formas de dependencia difieren. Pearson debería tener poca capacidad para distinguirlas. dCor puede responder a una diferencia en la intensidad de dependencia, pero es una medida escalar de dependencia, no una huella de la función generadora. No distinguir C6 es una limitación informativa, no una razón para ajustar umbrales después de ver los resultados.

## Corrección de calibración

Para cada escenario, la calibración compara muestras independientes generadas por el mismo mecanismo. El percentil 95 de las diferencias absolutas de los indicadores es el umbral del escenario. La evaluación utiliza flujos de semillas deterministas separados. C6 utiliza un nulo combinado de pares cuadrático/cuadrático y cuártico/cuártico del mismo mecanismo. Esto estima la variación de muestra finita bajo el nulo sintético especificado, no un umbral universal ni la incertidumbre de una medición física.

## Casos

- C0 réplica exacta; C1 desplazamientos aditivos; C2 reescalamiento positivo.
- Cnull: muestras independientes del mismo proceso lineal generador de datos, para estimar la tasa de falsos positivos en datos reservados bajo remuestreo.
- C3: aumento de ruido aditivo independiente. Estas filas no están etiquetadas para la matriz de confusión: el mecanismo latente no cambia, aunque la dependencia observada puede cambiar. Las tasas de detección forman una curva de sensibilidad, no una FPR.
- C4: dependencia lineal a cuadrática; C5: dependencia lineal a independencia; C6: dependencia cuadrática a cuártica.

## Indicadores y métricas

Pearson r detecta únicamente asociación lineal. dCor muestral sesgada detecta dependencia más amplia, pero no es un detector universal. Regla de decisión: |métrica_prueba − métrica_referencia| > umbral_calibrado.

FPR=FP/(FP+TN); FNR=FN/(FN+TP); FDR=FP/(FP+TP). El agregado del clasificador utiliza Cnull como negativo y C4-C6 como positivos. C0-C2 son controles de invariancia algebraica, no ensayos independientes del clasificador. C3 se excluye de las métricas de confusión. FDR depende de la prevalencia de casos sintéticos y no es una estimación de campo.

## Compatibilidad de nombres

Se traducen la documentación y los mensajes dirigidos a quien ejecuta el módulo. Se conservan los nombres de funciones, variables, argumentos, claves del JSON/CSV y nombres de archivo en inglés cuando forman parte de la interfaz técnica o del esquema reproducible; cambiarlos podría romper scripts, pruebas o comparaciones históricas. Los valores descriptivos y la interpretación del piloto se presentan en español.

## Ejecución

Requiere Python 3.10+ y NumPy 1.24+.

```bash
python -m unittest -v
python miod_synthetic.py
```

Los valores predeterminados corresponden a un piloto reproducible: n=250, 200 réplicas de calibración y 200 de evaluación por condición. Diseño preliminar más grande:

```bash
python miod_synthetic.py --n 500 --replicates 1000 --calibration-replicates 1000 --seed 20261125 --outdir results
```

Salidas: `summary.json` (parámetros, flujos de semillas, umbrales, métricas por caso y conteos de confusión) y `replicate_results.csv` (una fila por réplica y condición).

## Piloto completado

Configuración: n=250, 200 réplicas de calibración por escenario, 200 réplicas de evaluación reservadas por condición, semilla 20261125.
- Las 7 pruebas unitarias aprobaron.
- C0-C2: 0/200 detecciones para ambos indicadores.
- Cnull: 8/200 detecciones para cada indicador (FPR reservada de 4 %).
- C4 y C5: 200/200 detecciones para ambos indicadores.
- C6: Pearson 8/200 (4 %); dCor 62/200 (31 %). dCor no detectó el 69 % de los cambios C6 diseñados.
- C3: desviación estándar de ruido 0.05 y 0.10: 0/200 detecciones; 0.25 y 0.50: 200/200. Resultados de curva de sensibilidad, no FPR.
- Agregado del clasificador (Cnull negativo, C4-C6 positivos): Pearson TP=408,FN=192,FP=8,TN=192; FPR=4 %, FNR=32 %, FDR≈1.92 %. dCor TP=462,FN=138,FP=8,TN=192; FPR=4 %, FNR=23 %, FDR≈1.70 %.

La configuración mayor (n=500, 1,000 réplicas de calibración y evaluación) excedió la ventana de ejecución disponible y se interrumpió. No se incluye ninguna salida parcial de ese intento. Estas métricas piloto solo aplican a estos generadores, tamaño de muestra, semilla y umbrales.

## Límite de interpretación

Este módulo verifica cálculos y evalúa el comportamiento de indicadores en generadores sintéticos especificados. No valida un modelo físico del agua, no identifica mecanismos causales ni establece MIOD-001 experimentalmente. El protocolo principal `../protocol.md` v0.1 permanece sin cambios.
