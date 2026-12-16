# Lista de verificación de elegibilidad — CÁLCULO-ANTECESOR-001

**Versión:** 0.2  
**Estado:** instrumento especificado; no aplicado.  
**Finalidad:** determinar si una organización puede participar en una prueba comparativa de portabilidad, o únicamente en un estudio descriptivo.

## A. Identificación

- Código de organización:
- Fecha:
- Persona entrevistada y función (mantener datos identificables fuera del repositorio):
- Evaluador:
- Capa prevista: modelo/API / coordinación-orquestación / nube atribuible por separado / otra:
- Proveedor actual:
- Alternativa propuesta:

## B. Lista de verificación

Para cada pregunta marcar **SÍ / NO / NO SE SABE** y registrar la evidencia o nota. Clasificar cada evidencia como **MEDIDA / DOCUMENTADA / DECLARADA / NO DISPONIBLE**.

| # | Pregunta | Sí | No | No se sabe | Evidencia / nota |
|---|---|:---:|:---:|:---:|---|
| 1 | ¿La organización usa actualmente al menos un agente de IA en una actividad de trabajo real? | ☐ | ☐ | ☐ | |
| 2 | ¿Ese uso está activo y va más allá de una demostración aislada ya concluida? | ☐ | ☐ | ☐ | |
| 3 | ¿Puede describirse una tarea concreta de desarrollo de software que el agente realiza o podría realizar? | ☐ | ☐ | ☐ | |
| 4 | ¿Puede ejecutarse TASK-CODE-EMPTY-001 en un entorno de prueba aislado, sin código, datos ni credenciales confidenciales? | ☐ | ☐ | ☐ | |
| 5 | ¿Puede probarse la misma tarea con el proveedor actual y al menos una alternativa técnicamente viable? | ☐ | ☐ | ☐ | |
| 6 | ¿La alternativa satisface requisitos mínimos previamente acordados de calidad, seguridad y capacidad para esta tarea? | ☐ | ☐ | ☐ | |
| 7 | ¿Pueden mantenerse constantes el orquestador, las instrucciones, el entorno y las pruebas, o registrarse claramente las diferencias inevitables? | ☐ | ☐ | ☐ | |
| 8 | ¿Puede identificarse la capa evaluada —por ejemplo, modelo/API— y distinguirla de la nube o de la plataforma de coordinación? | ☐ | ☐ | ☐ | |
| 9 | ¿Una persona responsable tiene autoridad para aprobar la prueba? | ☐ | ☐ | ☐ | |
| 10 | ¿La organización puede conservar o compartir los registros mínimos autorizados de ejecución, configuración y cambios? | ☐ | ☐ | ☐ | |
| 11 | ¿Pueden registrarse los resultados de las cuatro pruebas de aceptación de la tarea de referencia? | ☐ | ☐ | ☐ | |
| 12 | ¿Pueden registrarse el tiempo, la intervención humana y el costo, cuando esos datos estén disponibles? | ☐ | ☐ | ☐ | |

## C. Evidencia mínima y límites

- **Uso del agente:** descripción del flujo, documentación interna o entrevista con la persona operadora.
- **Proveedor y capa:** configuración anonimizada, registro técnico o confirmación documentada.
- **Comparabilidad:** mismo fixture, instrucciones y pruebas de aceptación; registrar versiones, herramientas, límites y ajustes.
- **Autorización:** aprobación explícita de la persona responsable, con alcance de la prueba y de los registros.
- **Resultados:** salida de las cuatro pruebas, tiempo, costo disponible, intervención humana y cambios de configuración.

No exigir contratos ni costos confidenciales como condición automática de inclusión. Si no se facilitan, marcar **NO DISPONIBLE**, describir qué conclusión queda limitada y no sustituir el dato con una estimación no sustentada.

La prueba no debe requerir producción, repositorios privados, datos sensibles, secretos ni credenciales. No solicitar ni conservar esos materiales. La autorización para entrevista, documentos, prueba técnica y publicación anonimizada debe tratarse por separado.

## D. Regla de decisión

1. **ELEGIBLE PARA COMPARACIÓN DE PORTABILIDAD:** respuestas SÍ en 1–10 y 11; debe existir una alternativa viable y una comparación suficientemente controlada. La pregunta 12 puede quedar en NO SE SABE si el costo no está disponible; se registra como limitación.
2. **ELEGIBLE PARA ESTUDIO DESCRIPTIVO, NO COMPARATIVO:** cumple los criterios pertinentes de uso, tarea, seguridad, trazabilidad y autorización, pero no dispone de una alternativa técnicamente viable o no puede ejecutar la comparación.
3. **NO ELEGIBLE POR AHORA:** no existe uso activo de agente, la prueba no puede realizarse de forma segura, no hay autorización, o no pueden identificarse proveedor y capa de manera suficiente.
4. **PENDIENTE:** hay NO SE SABE en uno o más criterios esenciales. Solicitar aclaración o evidencia antes de emitir dictamen.
5. **NO EVALUABLE:** la información disponible no permite aplicar la regla sin especular.

Una organización sin alternativa viable puede conservar valor descriptivo; no debe presentarse como evidencia de portabilidad comparativa.

## E. Dictamen

- Resultado: ELEGIBLE PARA COMPARACIÓN / ELEGIBLE SOLO DESCRIPTIVO / NO ELEGIBLE POR AHORA / PENDIENTE / NO EVALUABLE
- Criterios esenciales no resueltos:
- Evidencia no disponible y efecto sobre las conclusiones:
- Diferencias de configuración que deberán registrarse:
- Alcance exacto de la autorización:
- Sesgos de selección o acceso:
- Evaluador y fecha:

**Regla de integridad:** la falta de acceso a contratos, costos, registros o sistemas de producción no demuestra dependencia alta ni baja. La prueba de TASK-CODE-EMPTY-001 evalúa transferibilidad de esa tarea en un entorno controlado; no demuestra que toda la organización pueda abandonar su infraestructura.
