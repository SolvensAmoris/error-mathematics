# Principios y método de investigación

## P1. Examinar la discrepancia antes de descartarla
No descartar una discrepancia antes de registrarla e investigar sus fuentes plausibles. Esto no significa tratar toda anomalía como significativa.

## P2. Comparación explícita
Toda medida de error debe especificar las cantidades comparadas, la referencia o expectativa, el sistema de coordenadas y las unidades, la ventana temporal y el método de muestreo, la incertidumbre y calibración, y las reglas para observaciones ausentes o excluidas.

## P3. Separar error, fallo e incertidumbre
- **Error:** diferencia respecto de una referencia o comparación definida.
- **Fallo:** incumplimiento de un requisito definido o pérdida de una capacidad o relación especificada.
- **Incertidumbre:** limitación caracterizada del conocimiento sobre una medición o resultado.

Puede ocurrir un fallo sin error de medición. Una medición puede tener incertidumbre sin que el sistema falle.

## P4. La invariancia debe nombrar su clase de transformaciones
Indicar qué cambia, qué se mantiene fijo, qué propiedad o relación debería permanecer y cuál es la tolerancia o incertidumbre.

## P5. Responsabilidad del observador y del instrumento
Registrar identidad, configuración, calibración, ubicación, muestreo, procesamiento y decisiones dependientes del observador. Cuando corresponda, estimar la perturbación inducida por la medición.

## P6. Pruebas simétricas
Definir de antemano qué respalda, limita o contradice una hipótesis. Informar también los resultados que no la respaldan.

## P7. Replicación y robustez
Distinguir la repetibilidad bajo el mismo montaje de la reproducibilidad al cambiar operadores, instrumentos, ubicaciones o implementaciones.

## P8. No imponer equivalencias entre dominios
La comparación entre dominios requiere un mapeo explícito entre variables y transformaciones definidas operacionalmente. Un lenguaje parecido o una apariencia visual similar no son suficientes.

## P9. Conservar el registro
Retener datos originales, metadatos, código, versiones del protocolo, exclusiones, ejecuciones fallidas y motivos de revisión. Nunca sobrescribir silenciosamente una hipótesis o resultado anterior.

## P10. Separar exploración de confirmación
El análisis exploratorio puede generar hipótesis. El análisis confirmatorio las prueba mediante criterios fijados antes de examinar los resultados pertinentes.

## P11. Troncos matemáticos demostrados de manera independiente
En un argumento Da Vinci Bridge, cada tronco debe ser un resultado matemático establecido, con demostración propia, dominio, hipótesis y limitaciones declarados. La conclusión objetivo no debe utilizarse para justificar un tronco. El ensamblaje debe mostrar sus construcciones, conectores, condiciones de compatibilidad e inferencia final. Véase [Principio Da Vinci Bridge](DAVINCI_BRIDGE_PRINCIPLE.md). Este es un método de investigación, no una afirmación de que ya se obtuvo un teorema nuevo.
