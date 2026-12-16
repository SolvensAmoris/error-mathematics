# Fichas de indicadores — CÁLCULO-ANTECESOR-001

**Versión:** 0.1-draft  
**Estado:** ESPECIFICACIÓN PARA PRUEBA DE MEDIBILIDAD / NO VALIDADA  
**Relación:** `MATRIZ_OPERACIONALIZACION_v0.1.md` y `PROTOCOLO_PILOTO_v0.1.md`

## Reglas comunes

Cada registro corresponde a una relación organización–proveedor–capa–carga–periodo. Mantener los valores por capa y por organización. No agregar gasto, volumen, criticidad o número de llamadas en una única medida.

Campos obligatorios en todas las fichas:
- identificador seudónimo de caso;
- capa y proveedor;
- carga de trabajo;
- periodo observado;
- fecha de extracción;
- valor y unidad;
- numerador y denominador, cuando aplique;
- fuente y localizador;
- categoría de evidencia (MEDIDO / DOCUMENTADO / DECLARADO / NO DISPONIBLE / NO APLICABLE);
- corroboración;
- responsable y método;
- costo/tiempo de obtención;
- limitaciones, exclusiones y desviaciones.

## F-01. Concentración de carga crítica por proveedor

- **Constructo:** dependencia.
- **Unidad:** porcentaje de unidades de carga crítica asignadas al proveedor dentro de una capa y periodo.
- **Denominador:** total de unidades de carga crítica definidas para esa capa y periodo.
- **Regla:** (unidades asignadas al proveedor / total de unidades elegibles) × 100.
- **Unidad de conteo:** definir antes del registro (tareas, ejecuciones o carga ponderada); no cambiar entre numerador y denominador.
- **Periodo:** ventana fija declarada, recomendación piloto: últimos 90 días completos, si los registros lo permiten.
- **Fuente:** telemetría, registros de uso o inventario conciliado.
- **Aceptación:** numerador y denominador reconstruibles; cobertura temporal completa o porcentaje de cobertura declarado.
- **Limitación:** no sustituir por gasto o número de llamadas. Si solo hay gasto, registrar un indicador monetario separado.

## F-02. Sustitutos técnicamente viables

- **Constructo:** dependencia / sustituibilidad.
- **Unidad:** número de alternativas que superan la misma puerta de aceptación para una carga y capa.
- **Denominador:** no aplica como cociente; registrar también el universo de alternativas evaluadas y el método de selección.
- **Regla:** contar únicamente alternativas que cumplen todos los requisitos obligatorios de función, calidad, seguridad, cumplimiento, capacidad y costo/plazo máximo definidos antes de probar.
- **Periodo:** fecha de evaluación y vigencia de precios/capacidad consultados.
- **Fuente:** prueba técnica, documentación contractual y técnica fechada.
- **Aceptación:** cada alternativa debe tener resultado trazable por criterio; una ficha comercial o disponibilidad nominal no basta.
- **Limitación:** el número depende del universo examinado. Informar alternativas no evaluadas y razón.

## F-03. Acoplamiento técnico

- **Constructo:** dependencia / especificidad técnica.
- **Unidad:** componente o interfaz dentro del alcance de migración predefinido.
- **Denominador:** total de componentes/interfaces inventariados dentro de ese alcance.
- **Regla:** informar dos resultados: (a) proporción que requiere modificación y (b) severidad de modificación por componente en escala ordinal documentada. No combinar ambos sin justificación.
- **Periodo:** arquitectura y versiones vigentes al inicio de la prueba.
- **Fuente:** diagrama, inventario técnico, diff de cambios y registro de ingeniería.
- **Aceptación:** alcance y regla de conteo congelados antes de migrar; cada componente tiene evidencia.
- **Limitación:** el conteo simple no pondera complejidad. Las categorías de severidad requieren manual y acuerdo interevaluador.

## F-04. Costo de salida

- **Constructo:** dependencia / costo de migración.
- **Unidad:** moneda y porcentaje del costo anual de operación de la carga afectada.
- **Denominador:** costo anual documentado de la misma carga y alcance, periodo de referencia de 12 meses.
- **Regla:** costo de salida total = ingeniería + pruebas + transferencia + capacitación + asesoría + doble operación + penalizaciones/terminación + otros costos directos documentados. Reportar componentes por separado. Razón = costo de salida / costo anual de la carga × 100.
- **Periodo:** prueba de migración; costo anual referido a los 12 meses previos o estimación presupuestal claramente identificada.
- **Fuente:** hojas de tiempo, facturas, contrato, presupuesto y registro de tareas.
- **Aceptación:** no sumar horas y dinero sin tarifa explícita; declarar tipo de cambio, fecha y método de valoración.
- **Limitación:** costo de oportunidad y costos evitados pueden no ser observables. No presentar estimaciones como gastos pagados.

## F-05. Tiempo de salida

- **Constructo:** dependencia / capacidad de migración.
- **Unidad:** días naturales y horas efectivas de trabajo.
- **Denominador:** no aplica como cociente principal; informar el periodo completo de prueba y horas por perfil.
- **Regla:** inicio = autorización y disponibilidad de recursos para comenzar migración; fin = alternativa supera todos los criterios de aceptación congelados. Si no los supera, registrar CENSURADO/NO COMPLETADO y último estado verificable.
- **Periodo:** duración completa de la prueba.
- **Fuente:** bitácora fechada, sistema de tickets, commits y resultados de pruebas.
- **Aceptación:** hitos y pausas documentados; no excluir esperas sin reportarlas.
- **Limitación:** una prueba acotada mide ese alcance, no el tiempo para migrar toda la organización.

## F-06. Restricciones contractuales

- **Constructo:** dependencia / restricciones formales.
- **Unidad:** cláusula o disposición aplicable por contrato, proveedor y versión.
- **Denominador:** conjunto de documentos contractuales aplicables revisados; reportar cobertura documental, no porcentaje de cláusulas aisladas como índice.
- **Regla:** codificar por separado terminación, exportación, portabilidad, uso de datos, cambios de precio, límites, suspensión, soporte y jurisdicción. Registrar texto, localizador, vigencia y ambigüedad.
- **Periodo:** versión contractual vigente durante el periodo observado.
- **Fuente:** contrato firmado, anexos, términos incorporados y avisos de cambio.
- **Aceptación:** confirmar aplicabilidad y jerarquía documental; términos públicos sin prueba de incorporación se marcan como referencia, no obligación confirmada.
- **Limitación:** disposición contractual no prueba que se haya ejercido ni que el proveedor pueda imponerla en la práctica.

## F-07. Capacidad de salida demostrada

- **Constructo:** autonomía efectiva.
- **Unidad:** tareas o componentes del alcance de migración que superan la rúbrica en el destino.
- **Denominador:** total de tareas/componentes incluidos en el alcance congelado.
- **Regla:** (unidades que superan todos los criterios / total de unidades evaluadas) × 100; reportar también tareas excluidas y fallidas.
- **Periodo:** prueba de portabilidad.
- **Fuente:** resultados reproducibles, artefactos, logs y rúbrica.
- **Aceptación:** mismo criterio funcional, seguridad y calidad que el origen; registrar diferencias de supervisión y recursos.
- **Limitación:** resultado acotado al alcance probado; no equivale a migración organizacional completa.

## F-08. Continuidad ante indisponibilidad

- **Constructo:** autonomía efectiva / continuidad.
- **Unidad:** función crítica y ventana de indisponibilidad.
- **Denominador:** total de funciones críticas predefinidas que debían operar en el escenario.
- **Regla:** (funciones que mantienen el nivel mínimo definido / funciones críticas incluidas) × 100. Registrar tiempo de recuperación por función y degradación.
- **Periodo:** simulacro o incidente fechado.
- **Fuente:** registros de failover, monitorización, bitácora de incidente.
- **Aceptación:** escenario, duración, umbral de servicio y criterio de recuperación fijados antes de la prueba.
- **Limitación:** una declaración de redundancia o SLA no es prueba de continuidad observada.

## F-09. Capacidad de negociación observada

- **Constructo:** autonomía efectiva / poder de negociación.
- **Unidad:** episodio de cambio contractual, de precio, acceso, cuota o condición.
- **Denominador:** episodios identificados dentro del periodo y universo documental definido; no convertir ausencia de episodios en capacidad de negociación alta.
- **Regla:** registrar propuesta/cambio, respuesta de la organización, resultado, alternativas disponibles, consecuencias y evidencia de cada paso. Codificar resultado como aceptado, rechazado, renegociado, salida, sin respuesta o no verificable.
- **Periodo:** periodo documental definido por caso; reportar longitud.
- **Fuente:** comunicaciones, versiones contractuales, actas y entrevistas corroboradas.
- **Aceptación:** al menos una fuente contemporánea o dos fuentes independientes para reconstruir un episodio; entrevistas solas quedan como DECLARADO.
- **Limitación:** no observar un episodio no permite concluir ausencia de poder ni incapacidad para negociar.

## F-10. Eficiencia por tarea aceptada (separada)

- **Constructo:** eficiencia, no dependencia.
- **Unidad:** costo total por tarea que supera criterios de aceptación.
- **Denominador:** número de tareas aceptadas; reportar también tasa de aceptación sobre todas las ejecuciones.
- **Regla:** costo total atribuible a la ejecución / número de tareas aceptadas. Reportar costo de inferencia/API, herramientas, infraestructura y supervisión humana por separado.
- **Periodo:** conjunto de ejecuciones comparables dentro de la ventana de prueba.
- **Fuente:** facturación, telemetría, hojas de tiempo y rúbrica.
- **Aceptación:** misma tarea, insumos, límite, rúbrica y política de supervisión; declarar configuración y versiones.
- **Limitación:** si las tareas o condiciones difieren, no comparar costos unitarios como si fueran equivalentes.

## Registro de observabilidad por indicador

Para cada ficha, completar:
1. ¿El dato existe?
2. ¿Quién lo controla?
3. ¿Puede obtenerse sin revelar información sensible?
4. ¿Qué porcentaje del periodo/alcance cubre?
5. ¿Es reproducible por un segundo evaluador?
6. ¿Cuánto cuesta obtenerlo (horas, perfiles y dinero)?
7. ¿Qué sesgo introduce la fuente?
8. ¿Qué decisión metodológica cambiaría si no está disponible?

## Estados de salida

- **OBSERVABLE:** regla aplicada con dato medido/documentado suficiente.
- **OBSERVABLE CON LIMITACIÓN:** dato utilizable con cobertura o corroboración parcial explícita.
- **SOLO DECLARADO:** depende de testimonio no corroborado.
- **NO DISPONIBLE:** no se obtuvo.
- **NO APLICABLE:** justificación registrada.
- **REDEFINIR:** la unidad, denominador o regla no puede aplicarse consistentemente.

**Advertencia:** la observabilidad de un indicador no demuestra por sí sola que mida adecuadamente el constructo. La validez y confiabilidad requieren evaluación posterior.
