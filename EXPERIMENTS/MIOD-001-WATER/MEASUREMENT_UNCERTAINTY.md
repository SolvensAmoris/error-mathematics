# MIOD-001 — Incertidumbre de medición por canal

**Estado:** nota metodológica de trabajo; BORRADOR / NO PREREGISTRADA  
**Alcance:** estimación de incertidumbre para cada canal de medición registrado directamente.  
**Protocolo principal:** `EXPERIMENTS/MIOD-001-WATER/protocol.md` v0.1. Esta nota no modifica dicho protocolo.

## 1. Propósito

Estimar e informar la incertidumbre asociada a cada canal sin inventar especificaciones de sensores ni tratar la incertidumbre como si fuera un error de medición conocido. No puede completarse ningún presupuesto numérico hasta identificar el aparato, los sensores, los registros de calibración, los ajustes de adquisición y los procedimientos de medición.

Tipo A y Tipo B describen métodos para evaluar componentes de incertidumbre. No son sinónimos de efectos aleatorios y sistemáticos, y no deben llamarse «errores Tipo A» o «errores Tipo B».

## 2. Definir primero el resultado de medición

Para cada canal, especificar:
- mensurando y definición operacional;
- unidad, fabricante/modelo/número de serie del sensor, ubicación y orientación;
- rango de adquisición, resolución, frecuencia de muestreo, ancho de banda/tiempo de respuesta y ajustes de exposición cuando corresponda;
- estado de calibración, corrección aplicada, certificado y vigencia;
- si el resultado informado es una lectura individual, una media de un intervalo declarado, un parámetro ajustado u otra cantidad derivada.

No combinar lecturas que correspondan a mensurandos distintos o condiciones materialmente diferentes.

## 3. Evaluación Tipo A: repetibilidad observada

Bajo una condición estable definida, recopilar observaciones repetidas mediante un procedimiento documentado. Para n observaciones independientes x_i, calcular la desviación estándar muestral s.

- Para la dispersión de una lectura individual, informar s como componente de repetibilidad observada.
- Para la incertidumbre de la media aritmética, usar u_A=s/√n, solo cuando las observaciones sean razonablemente independientes y representen la misma condición de medición.
- En series temporales, no asumir que muestras adyacentes son independientes. Examinar deriva y autocorrelación; estimar la información efectiva o utilizar un método de series temporales/ensayos por bloques adecuado al diseño de adquisición. Aumentar el número de muestras no reduce automáticamente la incertidumbre en 1/√n.
- Separar la variación de señal dentro de una ejecución de la repetibilidad entre ejecuciones. Responden preguntas distintas.

Registrar n, intervalo de muestreo, número de ejecuciones, periodo de estabilización, media, s y el método utilizado para tratar dependencia o deriva.

## 4. Evaluación Tipo B: información del instrumento y del método

Construir un presupuesto de componentes a partir de evidencia disponible, como certificados de calibración, especificaciones del fabricante, patrones de referencia, resolución y límites ambientales documentados. Convertir cada contribución en incertidumbre estándar utilizando la distribución y la información de cobertura realmente suministradas.

Ejemplos:

- **Resolución digital:** si el incremento de pantalla es r y el error de redondeo se modela razonablemente como uniforme en [-r/2,r/2], entonces u_res=r/√12. Declarar el supuesto de cuantización uniforme.
- **Especificación acotada:** si una fuente solo da un límite ±a, no asumir automáticamente una distribución uniforme. Si se justifica equiprobabilidad dentro de los límites y no existe información mejor, u=a/√3. Si la fuente proporciona incertidumbre expandida, intervalo de confianza, desviación estándar o factor de cobertura, interpretarla según corresponda; no aplicar la conversión rectangular sin criterio.
- **Calibración:** utilizar la incertidumbre, factor de cobertura, trazabilidad y corrección requerida que indique el certificado. No contabilizar nuevamente la misma contribución de calibración dentro de una especificación del fabricante.

Considerar efectos pertinentes para cada canal: deriva del sensor, linealidad, histéresis, repetibilidad, sensibilidad a temperatura, posicionamiento, incertidumbre temporal/reloj base, ancho de banda, tiempo de respuesta, exposición de cámara, calibración de píxeles, segmentación e influencias ambientales. Incluir solo efectos relevantes para el mensurando y el método.

## 5. Combinar contribuciones

Expresar todos los componentes como incertidumbres estándar en las unidades del mensurando o propagarlos mediante un modelo de medición explícito. Para componentes independientes:

`u_c=√(u_1²+u_2²+⋯+u_m²)`

Si los componentes están correlacionados, incluir términos de covarianza mediante la ley de propagación de incertidumbre; no utilizar la suma cuadrática como si fueran independientes. Aplicar correcciones conocidas relevantes antes de informar el resultado e incluir la incertidumbre asociada a esas correcciones.

Para una cantidad derivada y=f(x_1,…,x_m), documentar la función y los coeficientes de sensibilidad. Usar un método de propagación adecuado; la fórmula de covarianza de primer orden solo es apropiada cuando la aproximación resulta suficiente.

## 6. Informe

Para cada canal y mensurando informado, conservar:
- estimación y unidad;
- indicación de si es lectura individual, estadístico por ejecución o media;
- cada componente de incertidumbre, fuente, método de evaluación (Tipo A/Tipo B), supuesto de distribución y conversión;
- tratamiento de covarianza/dependencia;
- incertidumbre estándar combinada u_c;
- incertidumbre expandida U=k u_c, solo si se informa, junto con k, grados de libertad/método y declaración de cobertura justificados;
- corrección de calibración, fecha, certificados, identificadores de instrumentos y referencia a los datos originales.

No etiquetar x±u_c como intervalo de confianza del 95 % por defecto. La incertidumbre estándar combinada no es automáticamente un intervalo del 95 %; la cobertura depende de la distribución, los grados de libertad y el método.

Mantener las lecturas originales sin redondear. Redondear solo para presentación, de manera coherente con la incertidumbre informada.

## 7. Puerta de decisión MIOD-001

Ningún canal recibe un valor numérico de incertidumbre en esta nota hasta identificar su sensor y configuración de adquisición. Si no se dispone de información de calibración o especificaciones, marcar ese componente como **DESCONOCIDO / NO CUANTIFICADO**, en lugar de asignarle un número conveniente.

Antes de utilizar un canal para afirmar un cambio estructural o relacional, establecer que la diferencia observada se distingue de la variabilidad de línea base y de la incertidumbre de medición del canal bajo el mismo procedimiento de análisis. Esto por sí solo no demuestra reorganización ni causalidad.

Si el aparato no puede resolver la diferencia propuesta con precisión suficiente, informar que MIOD-001 actualmente no puede probar esa distinción. No reinterpretar una medición no resuelta como evidencia de ausencia.

## 8. Referencias

- Nota Técnica NIST 1297, §2, clasificación de componentes de incertidumbre: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-2-classification-components-uncertainty
- NIST TN 1297, §3, evaluación Tipo A: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-3-type-evaluation-standard-uncertainty
- NIST TN 1297, §4, evaluación Tipo B: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-4-type-b-evaluation-standard-uncertainty
- NIST TN 1297, §5, incertidumbre estándar combinada: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty
- NIST TN 1297, apéndice A, propagación y covarianza: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty
