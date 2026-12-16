# Protocolo piloto — CÁLCULO-ANTECESOR-001

**Versión:** 0.1-draft  
**Estado:** DISEÑO EXPLORATORIO / NO PREREGISTRADO / NO EJECUTADO  
**Rama:** `research/calculo-antecesor`  
**Fecha de versión:** 2026-12-16

## 1. Propósito y límite inferencial

Comprobar si los indicadores de dependencia y autonomía tecnológica pueden obtenerse de forma confiable en organizaciones que usan agentes de IA para desarrollo de software. El piloto evalúa acceso, disponibilidad, confiabilidad, costo de obtención y comparabilidad de datos.

**No** estima prevalencia sectorial, concentración de mercado ni efectos causales. Los resultados describirán los casos observados y la viabilidad de medición.

## 2. Población objetivo provisional

Organizaciones que, durante los seis meses anteriores a la fecha de selección:

1. hayan utilizado regularmente un sistema de agente de IA en tareas reales de desarrollo de software;
2. integren el sistema en un flujo de trabajo operativo, no solo en demostraciones o pruebas aisladas;
3. permitan identificar al menos una carga de trabajo concreta;
4. dependan de al menos un proveedor externo en la capa de modelo/API o de coordinación;
5. puedan aportar al menos evidencia documental o técnica mínima, con posibilidad de anonimización.

### Definición operativa provisional de agente

Sistema que, a partir de un objetivo, puede ejecutar una secuencia de dos o más acciones relacionadas, utilizar herramientas o modificar artefactos de desarrollo, y producir un resultado que requiere evaluación o supervisión humana. Un chatbot que solo entrega texto sin ejecutar acciones en el flujo no satisface por sí solo esta definición.

La definición es criterio de selección para este piloto, no una definición universal de agente.

### Exclusión o clasificación separada

- demostraciones sin uso operativo;
- proyectos abandonados antes de uso regular;
- uso exclusivo de chatbots sin ejecución de acciones;
- casos sin carga identificable;
- casos sin posibilidad de corroborar siquiera un dato básico.

Registrar exclusiones y motivos. No borrar casos por falta de acceso: clasificarlos como no evaluables y conservar el motivo.

## 3. Unidad de muestreo y unidad de análisis

**Unidad de muestreo:** organización.

**Unidad primaria de análisis:** relación organización–proveedor–capa–carga de trabajo crítica.

La observación de una organización puede producir varias relaciones, pero estas no son organizaciones independientes. No contar cada relación como un caso organizacional distinto ni inflar el tamaño de muestra.

## 4. Selección de casos

Muestreo intencional por criterios y máxima variación. Meta inicial: **seis organizaciones**, con posibilidad de ampliar hasta diez si la diversidad o la disponibilidad de evidencia lo exige. Esta cifra es una meta operativa de piloto, no un cálculo de potencia ni garantía de saturación.

Priorizar dos ejes de contraste:
- **arquitectura:** proveedor único frente a arquitectura con varios proveedores; servicios propietarios frente a componentes portables/abiertos, cuando corresponda;
- **tamaño/capacidad interna:** organizaciones pequeñas/medianas frente a grandes, y capacidad interna de ingeniería baja/alta.

Registrar además madurez del despliegue y tipo de tarea, sin intentar maximizar todas las dimensiones simultáneamente.

No fijar cuotas rígidas que obliguen a incluir casos que no cumplen elegibilidad. Registrar desequilibrios y sesgo de acceso. Contactos y referencias pueden facilitar reclutamiento, pero no constituyen por sí solos criterio de selección.

## 5. Capas dentro del piloto

Capas primarias:
1. modelo/API;
2. plataforma de coordinación/orquestación.

Añadir nube únicamente si se pueden identificar sus costos, contratos, recursos y dependencias por separado. No imputar costos compartidos a una capa sin regla explícita. Energía y conectividad quedan fuera del piloto inicial salvo que una dependencia directa sea observable y material para la carga.

## 6. Carga de trabajo y comparación técnica

Cada organización seleccionará una tarea acotada y representativa, documentada antes de ejecutar comparaciones. La ficha de tarea debe contener:

- objetivo y artefactos de entrada;
- repositorio o entorno aislado y versión/commit;
- estado inicial reproducible;
- resultado esperado;
- pruebas automatizadas y criterios manuales;
- requisitos de seguridad;
- límite de tiempo;
- política de uso de herramientas;
- nivel de supervisión humana;
- configuración de cada proveedor y versiones;
- condiciones de red, hardware y concurrencia relevantes.

La comparación dentro de cada organización usará los mismos insumos, criterios, límite temporal y política de supervisión. Si una alternativa requiere cambios de configuración, registrarlos. No forzar equivalencia cuando las capacidades no sean funcionalmente comparables.

La tarea puede variar entre organizaciones. Por ello, las comparaciones entre proveedores dentro de un caso son primarias; las comparaciones agregadas entre organizaciones serán descriptivas y deberán reconocer la heterogeneidad de tareas.

### Criterios de aceptación

Antes de ejecutar, definir umbrales para:
- corrección funcional;
- pruebas superadas;
- seguridad (vulnerabilidades, secretos, permisos y dependencias);
- cumplimiento de restricciones;
- tiempo máximo;
- intervención humana permitida.

No fijar umbrales universales en este documento. Se deben justificar por tarea y congelar antes de observar resultados. Un resultado que no satisface el mínimo no cuenta como tarea aceptada, aunque haya producido código.

## 7. Prueba de portabilidad acotada

Seleccionar un componente o flujo representativo por caso. Definir alcance, estado inicial y destino antes de migrar. Registrar:

- componentes e interfaces modificados;
- horas por perfil;
- costos directos y costos de doble operación;
- dependencias no migradas;
- interrupciones;
- pérdida de calidad o funcionalidad;
- resultado de pruebas de aceptación;
- tareas que no pudieron migrarse y causa.

Distinguir una prueba de portabilidad parcial de una migración completa. No extrapolar el costo de una parte al sistema entero sin modelo explícito.

## 8. Fuentes y clasificación de evidencia

Cada dato llevará una sola categoría primaria:

- **MEDIDO:** observado mediante prueba o registro técnico reproducible.
- **DOCUMENTADO:** consta en contrato, factura, arquitectura, registro o documento verificable.
- **DECLARADO:** informado por participante sin corroboración independiente.
- **NO DISPONIBLE:** no se obtuvo o no se autorizó acceso.
- **NO APLICABLE:** el indicador no corresponde al caso, con justificación.

Se puede añadir corroboración secundaria: CORROBORADO / PARCIAL / NO CORROBORADO. No convertir una declaración en medición por repetición de entrevistas.

## 9. Ficha de selección por organización

Registrar con identificador seudónimo:
- código del caso;
- fecha y canal de reclutamiento;
- elegibilidad por criterio (sí/no/no verificable);
- evidencia de uso operativo y periodo;
- tipo de agente y tarea;
- capas y proveedores identificados;
- tamaño en categoría amplia, no cifra sensible;
- capacidad interna de ingeniería (regla de clasificación documentada);
- contraste que aporta;
- fuentes disponibles;
- restricciones de acceso/confidencialidad;
- motivo de inclusión, exclusión o no evaluación;
- rechazo de participación, si ocurre, sin inferir su motivo.

## 10. Procedimiento

1. Congelar versión del protocolo y criterios de elegibilidad.
2. Reclutar y evaluar organizaciones candidatas.
3. Registrar selección, exclusiones y limitaciones de acceso.
4. Identificar relaciones proveedor–capa–carga.
5. Completar fichas de indicadores y registrar denominadores.
6. Definir y congelar tarea, rúbrica y configuración.
7. Ejecutar comparación técnica, si está autorizada.
8. Ejecutar prueba de portabilidad acotada, si está autorizada.
9. Triangular datos documentales, técnicos y declarados.
10. Emitir informe de viabilidad por indicador y por caso, incluyendo datos no disponibles y desviaciones.

No iniciar pruebas técnicas ni acceder a sistemas sin autorización explícita de la organización.

## 11. Criterio de viabilidad de indicador

Un indicador se considera **operativamente viable en el piloto** si:
- tiene unidad, denominador, periodo y regla de cálculo inequívocos;
- se obtiene en al menos una fuente identificable;
- la fuente permite clasificar el dato como medido o documentado, o deja explícita la limitación si solo es declarado;
- el costo y tiempo de obtención pueden registrarse;
- dos evaluadores pueden aplicar la regla sin discrepancias no resueltas.

La viabilidad no equivale a validez de constructo ni a confiabilidad demostrada a escala sectorial.

## 12. Salvaguardas y limitaciones

- No publicar nombres, contratos, código, costos sensibles ni arquitectura identificable sin autorización.
- Minimizar datos personales y secretos comerciales.
- Mantener evidencia original bajo acceso restringido; el repositorio público solo contendrá datos anonimizados y metadatos permitidos.
- Registrar conflictos de interés y relación previa con proveedores.
- No interpretar falta de acceso como dependencia alta o baja.
- No confundir ausencia de evidencia con evidencia de ausencia.
- No inferir poder de negociación a partir de concentración sin observar mecanismos y resultados.
- No inferir causalidad de diferencias descriptivas.

## 13. Entregables del piloto

1. Registro de selección y elegibilidad.
2. Fichas de indicadores completadas o marcadas NO DISPONIBLE.
3. Ficha de tarea y rúbrica congeladas por caso.
4. Registro de comparación de proveedores.
5. Registro de portabilidad.
6. Informe de viabilidad, sesgos y revisión de indicadores.
7. Propuesta de versión 0.2 de matriz, sin promoción automática a evidencia confirmatoria.

## 14. Estado

- [x] Sector piloto propuesto.
- [x] Unidad de muestreo y unidad primaria de análisis especificadas.
- [x] Muestreo intencional y meta operativa definidos.
- [x] Criterios provisionales de elegibilidad definidos.
- [x] Capas iniciales acotadas.
- [x] Reglas de evidencia y viabilidad definidas.
- [ ] Seleccionar organizaciones reales.
- [ ] Validar acceso y consentimiento.
- [ ] Definir tareas y rúbricas específicas.
- [ ] Ejecutar pruebas.
- [ ] Evaluar confiabilidad interevaluador.
- [ ] Revisar matriz con resultados del piloto.

**Dictamen:** protocolo exploratorio especificado; no preregistrado, no ejecutado y no validado.
