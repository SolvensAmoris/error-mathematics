# ORG-000 — Caso cero interno

- **Organización:** StarkCore Labs
- **Código:** ORG-000
- **Fecha de aplicación:** 2026-12-16
- **Instrumento aplicado:** FICHA_ELEGIBILIDAD_v0.3.md
- **Evaluador:** Solvensis; evaluación interna, sin independencia respecto de la organización.
- **Finalidad:** depuración del instrumento. No es observación independiente ni estudio de portabilidad.
- **Dictamen:** **PENDIENTE — no elegible todavía para comparación de portabilidad.**

## A. Identificación y arquitectura declarada

Se informó uso de varios asistentes/agentes en tareas de desarrollo y verificación. Los nombres de proveedores, productos y capas deben conservarse en el expediente técnico con versión y fecha; esta aplicación no acredita por sí sola equivalencia entre ellos.

| Capa | Proveedor / servicio informado | Modelo | API / interfaz | Orquestador | Plataforma |
|---|---|---|---|---|---|
| Modelo/asistencia | Muse (Meta) | No precisado | No precisada | No caracterizado | No precisada |
| Modelo/asistencia | Codex / ChatGPT | No precisado para esta prueba | No precisada | No caracterizado | ChatGPT/Codex, detalle pendiente |
| Modelo/asistencia | Meta AI | No precisado | No precisada | No caracterizado | No precisada |
| Alternativa adicional | FreeAI | No precisado | No precisada | No caracterizado | No precisada |

**Nota:** esta tabla reproduce la caracterización preliminar comunicada para ORG-000. No implica que los productos enumerados sean intercambiables, que correspondan a la misma capa técnica o que se hayan ejecutado con la misma configuración. FreeAI se reporta como prueba previa sin entrega; no cuenta como alternativa viable demostrada.

## B. Aplicación de los 13 criterios

Las etiquetas de evidencia reproducen la clasificación del cribado preliminar. Los localizadores concretos de repositorio, registros o configuración no quedaron adjuntos a esta ficha; por tanto, no se elevan aquí a verificación independiente.

| # | Respuesta v0.3 | Evidencia / clasificación | Evaluación |
|---|---|---|---|
| 1 | **SÍ** | Desarrollo y verificación en repositorios; DOCUMENTADA según cribado | Uso real informado. Añadir localizadores concretos de actividad. |
| 2 | **SÍ** | Uso operativo durante meses; DOCUMENTADA según cribado | Actividad no descrita como demostración aislada. Añadir periodo y registro fechado. |
| 3 | **SÍ** | Construcción y verificación de código en repositorios; DOCUMENTADA según cribado | Tarea general identificada; vincular a una carga reproducible concreta. |
| 4 | **SÍ, capacidad** | Fixture sintético propio, sin datos confidenciales; DOCUMENTADA | La disponibilidad del fixture no demuestra que la ejecución aislada ya se haya realizado. |
| 5 | **NO SE SABE** | Uso de varios agentes no demuestra equivalencia; no hay comparación controlada registrada | Criterio esencial sin acreditar. No puede inferirse portabilidad. |
| 6 | **NO SE SABE** | No constan requisitos mínimos de calidad, seguridad y capacidad acordados antes de comparar | Deben acordarse y documentarse durante el cribado, antes de cualquier ejecución comparativa. |
| 7 | **NO** | Cada agente opera con su propio orquestador, según el cribado | No se acredita mantener constante el orquestador entre servicios. |
| 8 | **SÍ, capacidad** | Las diferencias entre agentes pueden registrarse; DOCUMENTADA según cribado | Registrar diferencias no las vuelve equivalentes. Su efecto debe evaluarse expresamente bajo el criterio 5. |
| 9 | **SÍ** | Se distingue modelo/API de plataforma; DOCUMENTADA según cribado | Falta completar el inventario exacto por proveedor, versión e interfaz. |
| 10 | **SÍ** | Fundador con capacidad de aprobar; DECLARADA | La autoridad interna no sustituye el registro de alcance y autorización de cada actividad. |
| 11 | **SÍ** | Repositorios y bitácoras disponibles; DOCUMENTADA según cribado | Incorporar referencias exactas a los registros que se usarían. |
| 12 | **SÍ, capacidad de registro** | Se pueden registrar las cuatro pruebas; DECLARADA | **Resultados no obtenidos:** TASK-CODE-EMPTY-001 no se ha ejecutado en esta comparación. |
| 13 | **NO SE SABE** para costo; tiempo/intervención registrables | Costo no disponible por planes gratuitos y pruebas; NO DISPONIBLE — plan gratuito/prueba. Tiempo e intervención son registrables, aún no medidos en esta tarea | No estimar costo. Registrar uso, límites y cualquier cargo si aparece. |

## C. Dictamen razonado

**PENDIENTE.** ORG-000 no satisface todavía los criterios esenciales para una prueba comparativa:

1. El criterio 5 permanece **NO SE SABE**: no se ha acreditado que proveedor actual y alternativa ejecuten la misma tarea bajo condiciones comparables.
2. El criterio 6 permanece **NO SE SABE**: faltan requisitos mínimos acordados por escrito antes de ejecutar.
3. El criterio 7 es **NO**: no se ha demostrado que pueda mantenerse constante el orquestador.
4. El criterio 8 es **SÍ** solo como capacidad de documentar diferencias. Esa capacidad no sustituye el criterio 5 ni demuestra que las diferencias sean inocuas para la comparación.

El criterio 13 no bloquea por sí mismo la elegibilidad: el costo puede quedar no disponible si se registra la causa y se limita la conclusión correspondiente.

## D. Acciones necesarias para reconsiderar

- Elegir una capa única para la primera comparación, preferentemente modelo/API.
- Identificar proveedor, modelo, interfaz/API, versión y configuración de cada ejecución.
- Definir el mismo harness/orquestador, prompt, fixture, pruebas, herramientas, permisos, límites y timeout; si no es posible, documentar las diferencias y justificar por qué aún permiten una comparación válida.
- Acordar por escrito los umbrales mínimos de calidad, seguridad y capacidad antes de ejecutar.
- Seleccionar al menos una alternativa técnicamente viable; FreeAI no cuenta hasta demostrar que puede completar la tarea bajo los requisitos acordados.
- Obtener autorización explícita para la prueba aislada y para conservar los registros mínimos.
- Ejecutar TASK-CODE-EMPTY-001 y guardar los resultados de las cuatro pruebas, tiempos, intervención y configuración.

## E. Alcance y limitaciones

ORG-000 sirve para depurar comprensión, suficiencia de campos y reglas de decisión. El evaluador es interno y tiene interés directo en el resultado. La información del cribado fue aportada por la propia organización; los localizadores documentales concretos aún deben añadirse para que un tercero pueda reproducir la clasificación.

**No demuestra:** portabilidad entre proveedores, autonomía tecnológica efectiva, dependencia alta o baja, superioridad de un proveedor, ni capacidad de StarkCore Labs para abandonar toda su infraestructura.

**Regla de integridad:** capacidad de ejecutar ≠ comparabilidad acreditada; capacidad de registrar ≠ resultado obtenido; uso de varios agentes ≠ sustitución demostrada.
