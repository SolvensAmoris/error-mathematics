# MIOD-001 — Agua bajo vibración controlada

**Estado:** borrador de diseño del protocolo; no es un experimento completado.  
**Versión:** 0.1

## 1. Pregunta de investigación
¿Cómo cambia una perturbación mecánica controlada la organización medible de un sistema de agua delimitado, y qué relaciones medidas persisten, desaparecen o emergen después de retirar la perturbación?

## 2. Seguridad y alcance
Usar un recipiente pequeño y estable, y un aparato de vibración de baja energía diseñado para experimentos de mesa. Mantener el equipo eléctrico aislado del agua. No utilizar equipos improvisados conectados a la red eléctrica cerca del agua. Evitar recipientes de vidrio sometidos a tensión mecánica. Asegurar el aparato para que no se deslice ni vuelque. Detener el ensayo si el recipiente, transductor o soporte se vuelve inestable.

Este protocolo es un esquema de diseño, no sustituye las instrucciones del equipo ni una evaluación de riesgos.

## 3. Variables que deben definirse antes de recopilar datos
Geometría y material del recipiente; volumen y temperatura del agua; fuente de vibración y acoplamiento mecánico; frecuencia y amplitud medidas en el recipiente o la interfaz del agua; posiciones de sensores y cámara; vibración ambiental y flujo de aire; frecuencia de muestreo, exposición, iluminación y ajustes de procesamiento de imagen; duración del ensayo y periodo de recuperación.

No usar el ajuste de volumen de un altavoz como sustituto de la vibración mecánica transmitida al recipiente. Medir la entrada pertinente en el sistema o cerca de él.

## 4. Condiciones
Como mínimo, diseñar:
1. línea base sin vibración aplicada;
2. condición simulada con el aparato presente, pero sin vibración aplicada;
3. vibración controlada con ajustes especificados;
4. retirada de la perturbación y observación de recuperación.

Aleatorizar el orden de los ensayos cuando sea viable. Repetir las condiciones. Utilizar un protocolo fijo y conservar todos los ensayos, incluidos los fallidos o inutilizables, con sus motivos.

## 5. Observables candidatos
Elegir un conjunto pequeño antes de la recopilación confirmatoria:
- desplazamiento de la superficie a lo largo del tiempo;
- frecuencias de oscilación dominantes;
- correlación espacial o coherencia entre regiones seleccionadas de la superficie;
- persistencia y tiempo de recuperación tras retirar la perturbación;
- repetibilidad de patrones medidos entre ensayos.

Un patrón visual por sí solo no es suficiente. Especificar la calibración de imagen, segmentación y análisis antes de interpretar los resultados.

## 6. Controles y factores de confusión
Considerar vibración ambiental, resonancia de la mesa, resonancia del recipiente, calentamiento del transductor, temperatura del agua, evaporación, movimiento del aire, movimiento de la cámara, variación de iluminación y cambios en el acoplamiento.

## 7. Plan de análisis
Separar el análisis exploratorio del confirmatorio. Definir el resultado principal, criterios de exclusión, estimación de incertidumbre, comparación con la línea base, modelos en competencia y criterios de aceptación, limitación y rechazo.

No seleccionar una frecuencia o métrica preferida después de inspeccionar los resultados y reportarla luego como predicción preregistrada.

## 8. Datos y procedencia
Para cada ejecución, registrar un identificador único de ensayo, fecha/hora, operador, identificadores del aparato, calibración, condición, mediciones de entrada, condiciones ambientales, hashes de archivos originales, desviaciones y versión del análisis.

Mantener inmutables las grabaciones originales. Almacenar por separado los datos derivados y el código.

## 9. Estado actual
No se han recopilado ni analizado datos físicos bajo este protocolo. Las variables y los criterios de aceptación deben finalizarse antes de los ensayos confirmatorios.
