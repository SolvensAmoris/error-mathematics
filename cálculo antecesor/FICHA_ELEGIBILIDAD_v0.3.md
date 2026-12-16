# Lista de verificación de elegibilidad — CÁLCULO-ANTECESOR-001

**Versión:** 0.3  
**Estado:** instrumento especificado; aplicado solo como caso cero interno (ORG-000).  
**Finalidad:** determinar si una organización puede participar en una prueba comparativa de portabilidad, o únicamente en un estudio descriptivo.  
**Antecedente:** v0.2 se conserva sin sobrescribir. Cambios: criterio 5 exige equivalencia acreditada, no presumida; criterio 6 se acuerda durante el cribado; criterio 7 de v0.2 se divide en dos preguntas; se explicita que registrable no equivale a obtenido.

## A. Identificación

- Código de organización:
- Fecha:
- Persona entrevistada y función (mantener datos identificables fuera del repositorio):
- Evaluador:
- Relación del evaluador con la organización (independiente / interna / otra):
- Capa prevista: modelo/API / coordinación-orquestación / nube atribuible por separado / otra:

### Registro por capa (una fila por proveedor en uso)

| Capa | Proveedor | Modelo | API / interfaz | Orquestador | Plataforma |
|---|---|---|---|---|---|
| | | | | | |

- Alternativa propuesta y capa a la que pertenece:

## B. Lista de verificación

Para cada pregunta marcar **SÍ / NO / NO SE SABE** y registrar la evidencia o nota. Clasificar cada evidencia como **MEDIDA / DOCUMENTADA / DECLARADA / NO DISPONIBLE**.

| # | Pregunta | Sí | No | No se sabe | Evidencia / nota |
|---|---|:---:|:---:|:---:|---|
| 1 | ¿La organización usa actualmente al menos un agente de IA en una actividad de trabajo real? | ☐ | ☐ | ☐ | |
| 2 | ¿Ese uso está activo y va más allá de una demostración aislada ya concluida? | ☐ | ☐ | ☐ | |
| 3 | ¿Puede describirse una tarea concreta de desarrollo de software que el agente realiza o podría realizar? | ☐ | ☐ | ☐ | |
| 4 | ¿Puede ejecutarse TASK-CODE-EMPTY-001 en un entorno de prueba aislado, sin código, datos ni credenciales confidenciales? | ☐ | ☐ | ☐ | |
| 5 | ¿Puede probarse la misma tarea con el proveedor actual y al menos una alternativa técnicamente viable, bajo condiciones comparables cuya equivalencia quede acreditada y no presumida? Usar varios agentes en el trabajo no acredita por sí solo esa equivalencia. | ☐ | ☐ | ☐ | |
| 6 | ¿Pueden acordarse durante el cribado, antes de ejecutar la comparación, requisitos mínimos de calidad, seguridad y capacidad que la alternativa debe satisfacer para esta tarea? No se exige que existan antes del primer contacto. | ☐ | ☐ | ☐ | |
| 7 | ¿Pueden mantenerse constantes el orquestador, las instrucciones, el entorno y las pruebas entre proveedor y alternativa? | ☐ | ☐ | ☐ | |
| 8 | ¿Pueden registrarse claramente las diferencias inevitables de configuración entre proveedor y alternativa? | ☐ | ☐ | ☐ | |
| 9 | ¿Puede identificarse la capa evaluada —por ejemplo, modelo/API— y distinguirla de la nube o de la plataforma de coordinación? | ☐ | ☐ | ☐ | |
| 10 | ¿Una persona responsable tiene autoridad para aprobar la prueba? | ☐ | ☐ | ☐ | |
| 11 | ¿La organización puede conservar o compartir los registros mínimos autorizados de ejecución, configuración y cambios? | ☐ | ☐ | ☐ | |
| 12 | ¿Pueden registrarse los resultados de las cuatro pruebas de aceptación de la tarea de referencia? Poder registrarlos no equivale a haberlos obtenido; hasta ejecutar la prueba, este criterio acredita capacidad de registro, no resultados. | ☐ | ☐ | ☐ | |
| 13 | ¿Pueden registrarse el tiempo, la intervención humana y el costo, cuando esos datos estén disponibles? Si el costo no está disponible, registrar la causa: plan gratuito / restricción de confidencialidad / sin acceso / no medido / otra. | ☐ | ☐ | ☐ | |

## C. Evidencia mínima y límites

- **Uso del agente:** descripción del flujo, documentación interna o entrevista con la persona operadora.
- **Proveedor y capa:** registro por capa de la sección A, configuración anonimizada o confirmación documentada.
- **Comparabilidad:** mismo fixture, instrucciones y pruebas de aceptación; registrar versiones, herramientas, límites y ajustes. La equivalencia de condiciones se acredita con ese registro, no se presume por el uso cotidiano de varios agentes.
- **Requisitos mínimos:** acordados por escrito durante el cribado, antes de ejecutar.
- **Autorización:** aprobación explícita de la persona responsable, con alcance de la prueba y de los registros.
- **Resultados:** salida de las cuatro pruebas, tiempo, costo disponible con su causa de ausencia si aplica, intervención humana y cambios de configuración.

No exigir contratos ni costos confidenciales como condición automática de inclusión. Si no se facilitan, marcar **NO DISPONIBLE** con su causa, describir qué conclusión queda limitada y no sustituir el dato con una estimación no sustentada. La causa importa: un costo ausente por plan gratuito limita conclusiones distintas que uno ausente por confidencialidad.

La prueba no debe requerir producción, repositorios privados, datos sensibles, secretos ni credenciales. No solicitar ni conservar esos materiales. La autorización para entrevista, documentos, prueba técnica y publicación anonimizada debe tratarse por separado.

## D. Regla de decisión

1. **ELEGIBLE PARA COMPARACIÓN DE PORTABILIDAD:** SÍ en 1–6 y 9–12, y SÍ en 7 o en 8. Debe existir una alternativa viable y una comparación suficientemente controlada. La pregunta 13 puede quedar en NO SE SABE si el costo no está disponible, con causa registrada como limitación.
2. **ELEGIBLE PARA ESTUDIO DESCRIPTIVO, NO COMPARATIVO:** cumple los criterios pertinentes de uso, tarea, seguridad, trazabilidad y autorización, pero no dispone de una alternativa técnicamente viable o no puede ejecutar la comparación.
3. **NO ELEGIBLE POR AHORA:** no existe uso activo de agente, la prueba no puede realizarse de forma segura, no hay autorización, o no pueden identificarse proveedor y capa de manera suficiente.
4. **PENDIENTE:** hay NO SE SABE en uno o más criterios esenciales. Solicitar aclaración o evidencia antes de emitir dictamen.
5. **NO EVALUABLE:** la información disponible no permite aplicar la regla sin especular.

Una organización sin alternativa viable puede conservar valor descriptivo; no debe presentarse como evidencia de portabilidad comparativa. La capacidad de ejecutar una prueba no es evidencia de que la comparación ya sea válida.

## E. Dictamen

- Resultado: ELEGIBLE PARA COMPARACIÓN / ELEGIBLE SOLO DESCRIPTIVO / NO ELEGIBLE POR AHORA / PENDIENTE / NO EVALUABLE
- Criterios esenciales no resueltos:
- Evidencia no disponible, causa y efecto sobre las conclusiones:
- Diferencias de configuración que deberán registrarse:
- Alcance exacto de la autorización:
- Sesgos de selección, acceso o independencia del evaluador:
- Estado de ejecución de la tarea de referencia: no ejecutada / ejecutada, con fecha y registro:
- Evaluador y fecha:

**Regla de integridad:** la falta de acceso a contratos, costos, registros o sistemas de producción no demuestra dependencia alta ni baja. La prueba de TASK-CODE-EMPTY-001 evalúa transferibilidad de esa tarea en un entorno controlado; no demuestra que toda la organización pueda abandonar su infraestructura.
