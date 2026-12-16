# Ficha de tarea y prueba de portabilidad — CÁLCULO-ANTECESOR-001

**Versión:** 0.1-draft | **Estado:** especificación; no ejecutada.

## A. Identificación y autorización
- Caso seudónimo:
- Fecha:
- Responsable técnico:
- Proveedor/origen y modelo/API:
- Proveedor/destino y modelo/API:
- Capa mantenida constante (orquestador, herramientas, entorno):
- Autorización escrita para ejecución:
- Autorización escrita para migración:
- Datos/código autorizados:
- Restricciones y entorno aislado:

## B. Tarea congelada
- ID y versión de tarea:
- Commit/hash de insumos:
- Instrucción exacta:
- Archivos accesibles:
- Herramientas disponibles:
- Resultado esperado:
- Pruebas automáticas:
- Criterios manuales:
- Criterios de seguridad:
- Tiempo máximo:
- Presupuesto máximo:
- Intervención humana permitida:
- Política de reintentos:
- Configuración y versiones exactas:

## C. Línea base (proveedor origen)
- Inicio/fin y zona horaria:
- Resultado: ACEPTA / RECHAZA / INCOMPLETO
- Pruebas superadas / total:
- Incidencias:
- Costo API/modelo:
- Costo herramientas/infraestructura:
- Minutos de supervisión:
- Horas de preparación:
- Tiempo total:
- Hash del resultado y logs depurados:

## D. Portabilidad (proveedor destino)
- Adaptaciones necesarias:
- Componentes/interfaces modificados:
- Horas por perfil:
- Tiempo calendario y horas efectivas:
- Costo directo:
- Doble operación:
- Resultado: ACEPTA / RECHAZA / INCOMPLETO
- Pruebas superadas / total:
- Diferencia de calidad:
- Intervención humana adicional:
- Funciones perdidas:
- Incidencias y desviaciones:
- Hash del resultado y logs depurados:

## E. Reglas de comparación
1. Mantener tarea, insumos, rúbrica, límite, entorno y política de supervisión constantes.
2. Mantener el mismo orquestador cuando el objetivo sea aislar modelo/API. Si cambia el orquestador, clasificarlo como prueba de migración de plataforma y no atribuir el efecto solo al modelo.
3. Registrar modelo, versión, parámetros, herramientas, permisos, contexto y límites. Si no pueden igualarse, declarar diferencia.
4. No ocultar reintentos ni selección manual del mejor resultado. Definir previamente si se permite una ejecución o varias.
5. Evaluar los resultados con la misma rúbrica, idealmente por evaluador que no conozca el proveedor.
6. No incluir código/datos de producción sin autorización expresa y entorno seguro.

## F. Cálculos
- **Tasa de aceptación:** tareas aceptadas / tareas ejecutadas. Si solo hay una ejecución, informar 0/1 y no presentarlo como tasa estable.
- **Pruebas superadas:** pruebas aprobadas / pruebas ejecutadas.
- **Esfuerzo de migración:** horas efectivas por perfil; no mezclar con tiempo calendario.
- **Costo de migración:** costos directos + horas × tarifa explícita + doble operación documentada. Separar costos pagados de valoraciones.
- **Pérdida de calidad:** diferencia entre resultados bajo la misma rúbrica. Definir dirección y escala antes de medir.
- **Interrupción:** periodo de indisponibilidad atribuible a la migración; si no hubo interrupción, registrar cero solo con evidencia del periodo monitorizado.

## G. Clasificación de datos
Cada dato: MEDIDO / DOCUMENTADO / DECLARADO / NO DISPONIBLE / NO APLICABLE. Adjuntar fuente, localizador, fecha, unidad, denominador, cobertura y limitación.

## H. Dictamen del caso
- ¿La alternativa fue sustituto viable? SÍ / NO / INDETERMINADO, criterio por criterio.
- ¿La tarea fue portable? SÍ / PARCIAL / NO / INDETERMINADO.
- Indicadores observables:
- Indicadores solo declarados:
- Indicadores no disponibles:
- Costo/tiempo de obtención:
- Desviaciones:
- Amenazas a comparabilidad:
- Evaluador y fecha:

**Límite:** el resultado solo describe esta tarea, configuración, periodo y pareja de proveedores. No demuestra dependencia de toda la organización ni del sector.