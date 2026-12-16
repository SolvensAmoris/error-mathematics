# Matriz de operacionalización — CÁLCULO-ANTECESOR-001

**Versión:** 0.1-draft  
**Estado:** ESPECIFICACIÓN INICIAL / NO PREREGISTRADA  
**Rama:** `research/calculo-antecesor`  
**Objeto:** dependencia de organizaciones respecto de proveedores de infraestructura de IA y autonomía tecnológica efectiva.

## 1. Pregunta empírica

**¿En qué condiciones la dependencia de proveedores de infraestructura de IA reduce la capacidad efectiva de una organización para cambiar de proveedor, negociar sus condiciones o mantener sus operaciones?**

La pregunta requiere delimitación sectorial, temporal y de proveedores antes de seleccionar muestra o formular inferencias causales.

## 2. Definiciones operativas provisionales

- **Dependencia de proveedor:** grado en que una organización necesita recursos, servicios o condiciones controlados por un proveedor y enfrenta restricciones relevantes para sustituirlos.
- **Autonomía tecnológica efectiva:** capacidad demostrable de cambiar de proveedor, rechazar condiciones o mantener funciones críticas sin pérdidas o interrupciones inaceptables.
- **Eficiencia:** relación entre recursos consumidos y desempeño obtenido para una carga de trabajo definida. Se mide separadamente de dependencia.
- **Sustituto viable:** alternativa que satisface requisitos previamente definidos de función, calidad, seguridad, cumplimiento, capacidad y plazo; una alternativa nominal no basta.
- **Poder de negociación:** capacidad observable de influir en precio, acceso, límites o condiciones, o de rechazar cambios sin consecuencias desproporcionadas.

Estas definiciones son provisionales y deben revisarse con la delimitación del caso.

## 3. Matriz principal

| Constructo | Variable | Dimensión | Indicador candidato | Método / evidencia | Estado y limitación |
|---|---|---|---|---|---|
| Dependencia | Concentración por capa | Concentración de uso | Porcentaje de carga crítica, gasto o volumen asignado al proveedor principal en cada capa | Inventario de servicios, facturas, métricas de uso y arquitectura; reportar numeradores y denominadores | CANDIDATO. Gasto, volumen y criticidad no son intercambiables. |
| Dependencia | Sustituibilidad | Alternativas viables | Número de alternativas que pasan criterios funcionales, calidad, seguridad, capacidad y costo | Prueba técnica con protocolo común y criterios fijados antes de probar | CANDIDATO. Número de proveedores no demuestra sustituibilidad. |
| Dependencia | Acoplamiento técnico | Portabilidad y especificidad | Proporción de componentes, interfaces, datos o flujos que requieren modificación para migrar | Auditoría de arquitectura y registro de cambios en una migración piloto | CANDIDATO. Definir unidad de conteo y severidad del cambio. |
| Dependencia | Costo de salida | Costo total de migración | Costo directo e indirecto de migración / costo anual de la carga afectada | Registro contable y horas de ingeniería, transferencia, pruebas, capacitación, doble operación y asesoría | CANDIDATO. Incluir costo de oportunidad y declarar horizonte. |
| Dependencia | Tiempo de salida | Duración de migración | Tiempo desde inicio autorizado hasta operación alternativa que supera el mismo estándar de aceptación | Prueba de migración o reconstrucción documental auditada | CANDIDATO. Definir inicio, fin, interrupciones y calidad mínima. |
| Dependencia | Restricción contractual | Control de acceso y condiciones | Cláusulas y facultades sobre terminación, portabilidad, transferencia, cambios de precio, límites, suspensión y exportación | Contratos, términos aplicables, historial de cambios y entrevistas corroboradas | CANDIDATO. Una cláusula no demuestra ejercicio efectivo del poder. |
| Autonomía efectiva | Capacidad de salida | Migrabilidad demostrada | Proporción de tareas críticas migradas que superan criterios equivalentes | Prueba representativa, resultados, costos y registro de desviaciones | CANDIDATO. No confundir prueba parcial con migración completa. |
| Autonomía efectiva | Continuidad | Resiliencia ante interrupción | Proporción de funciones críticas mantenidas durante escenario de indisponibilidad; tiempo de recuperación | Simulacro, incidente documentado o prueba de failover | CANDIDATO. Distinguir respaldo declarado de respaldo probado. |
| Autonomía efectiva | Capacidad de negociación | Rechazo de condiciones | Evidencia de que la organización pudo rechazar o renegociar un cambio sin interrupción o pérdida desproporcionada | Historial contractual, alternativas disponibles, entrevistas trianguladas | CANDIDATO. Percepción del entrevistado no basta por sí sola. |
| Eficiencia (variable separada) | Desempeño por carga | Costo y calidad | Costo total por tarea aceptada y calidad obtenida bajo una carga común | Benchmark controlado; mismos datos, rúbrica, volumen, configuración y supervisión | CANDIDATO. No inferir dependencia a partir de eficiencia. |

## 4. Unidad de análisis y delimitación del piloto

- **Sector:** organizaciones que usan agentes de IA para tareas de desarrollo de software.
- **Unidad de muestreo:** organización.
- **Unidad primaria de análisis:** relación organización–proveedor–capa–carga de trabajo crítica.
- **Carga:** tarea de programación acotada y reproducible, con criterios comunes definidos antes de la comparación.
- **Capas iniciales:** modelo/API y plataforma de coordinación. Añadir nube solo si costos y dependencias pueden atribuirse por separado.

La organización puede generar varias relaciones observadas; estas no cuentan como organizaciones independientes. Las comparaciones entre proveedores dentro de cada caso son primarias. Las comparaciones agregadas entre organizaciones serán descriptivas cuando las tareas difieran.

La elegibilidad provisional exige uso operativo regular durante los seis meses anteriores, secuencia de acciones/herramientas y una carga identificable. La definición y los criterios completos están en `PROTOCOLO_PILOTO_v0.1.md`.

## 5. Capas incluidas en el piloto

1. Modelos y APIs.
2. Plataformas de coordinación/orquestación.
3. Nube: inclusión condicional, solo si costos, contratos y dependencias son atribuibles por separado.

Energía y conectividad quedan fuera del piloto inicial salvo dependencia directa, material y observable. No imputar costos compartidos sin regla explícita.

## 6. Hipótesis y contrastes

**H1 — Sustituibilidad:** menor número de sustitutos viables se asocia con mayor dependencia efectiva.

**H2 — Costos de salida:** mayores costos y tiempos de migración se asocian con menor capacidad efectiva de salida.

**H3 — Acoplamiento técnico:** mayor acoplamiento a interfaces, formatos o servicios propietarios se asocia con menor portabilidad y mayor esfuerzo de migración.

**H4 — Poder de negociación:** mayor dependencia se asocia con menor capacidad de rechazar cambios de precio, acceso o condiciones sin asumir consecuencias relevantes.

**H5 — Continuidad:** mayor dependencia sin redundancia o alternativa probada se asocia con mayor pérdida de funciones críticas ante una interrupción.

**Hipótesis nula general:** una vez considerados tamaño, criticidad de la carga, regulación, requisitos de seguridad, madurez técnica y otras variables de confusión, no se observa asociación entre las medidas de dependencia y las medidas independientes de autonomía efectiva.

Las hipótesis expresan asociaciones esperadas. La causalidad requiere temporalidad, comparación adecuada y control de explicaciones alternativas.

## 7. Variables de control candidatas

Tamaño de organización; sector y regulación; criticidad de la carga; requisitos de seguridad y residencia de datos; volumen y variabilidad de demanda; capacidades internas de ingeniería; antigüedad de la arquitectura; contratos y compromisos mínimos; costos de energía y conectividad locales; tolerancia al tiempo de inactividad.

La selección final debe justificarse y no convertirse en una lista indiscriminada.

## 8. Reglas de medición

- Informar valores por capa y por organización antes de cualquier agregado.
- No combinar gasto, volumen de uso y criticidad como si fueran la misma medida.
- Definir «tarea crítica», estándar de calidad, ventana temporal y tolerancia de interrupción antes de observar resultados.
- Registrar tanto el costo de migrar como el costo de permanecer; una salida costosa no prueba por sí sola que permanecer sea irracional.
- Para eficiencia, comparar la misma carga con igual rúbrica y contabilizar supervisión humana.
- Separar hechos contractuales, mediciones técnicas, testimonios e inferencias.
- Si un dato no está disponible, marcarlo como NO DISPONIBLE; no imputarlo como cero.
- No crear un índice global de dependencia en v0.1.

## 9. Falsadores y explicaciones alternativas

La hipótesis de dependencia elevada se debilitaría si organizaciones con alta concentración muestran migraciones rápidas, de bajo costo y sin pérdida de calidad, o si rechazan cambios contractuales sin consecuencias relevantes. La hipótesis de efecto sobre autonomía se debilitaría si, controladas las condiciones relevantes, las medidas de dependencia no predicen capacidad de salida, negociación o continuidad.

Explicaciones alternativas a examinar: elección voluntaria por eficiencia; requisitos regulatorios; economías de escala; escasez física regional; falta de talento interno; decisiones de arquitectura; contratos heredados; y baja criticidad de la carga.

## 10. Datos y procedencia mínimos

Cada observación debe registrar: identificador de organización/caso anonimizado cuando corresponda; capa; proveedor; periodo; fuente; fecha de captura; unidad; denominador; método; versión de protocolo; responsable; incertidumbre; datos faltantes; exclusiones; evidencia original o hash; y limitaciones de acceso.

No almacenar secretos comerciales, credenciales ni datos personales innecesarios en el repositorio público.

## 11. Estado y decisiones pendientes

- [x] Pregunta empírica provisional.
- [x] Constructos iniciales separados.
- [x] Dimensiones e indicadores candidatos.
- [x] Hipótesis y falsadores preliminares.
- [x] Seleccionar sector piloto y justificación provisional.
- [x] Especificar ventana de elegibilidad y unidad de análisis.
- [x] Delimitar capas iniciales.
- [x] Especificar muestreo intencional, meta inicial de seis organizaciones y registro de selección.
- [x] Crear protocolo piloto v0.1-draft.
- [x] Crear fichas de medición para diez indicadores.
- [ ] Reclutar organizaciones y validar acceso.
- [ ] Fijar tareas y rúbricas específicas por caso.
- [ ] Probar viabilidad y confiabilidad de los indicadores.
- [ ] Revisar matriz y preregistrar antes de cualquier análisis confirmatorio.

**Dictamen:** matriz de diseño inicial; todavía no es un instrumento validado ni una autorización para recolectar datos confirmatorios.
