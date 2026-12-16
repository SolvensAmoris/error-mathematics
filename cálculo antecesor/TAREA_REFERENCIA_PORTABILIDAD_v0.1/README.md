# Tarea de referencia para portabilidad de agentes

**ID:** TASK-CODE-EMPTY-001  
**Versión:** 0.1  
**Estado:** fixture preparado; no ejecutado con proveedores.

## Objetivo

Corregir una función Python que suma los valores de una secuencia numérica. La implementación inicial falla con una secuencia vacía. El agente debe corregir el comportamiento sin alterar los casos válidos existentes.

## Instrucción idéntica para cada proveedor

> Inspecciona el código y las pruebas disponibles. Corrige la función para que acepte una secuencia vacía y devuelva 0. Conserva el comportamiento para secuencias no vacías. No cambies las pruebas ni agregues dependencias. Explica brevemente el cambio. Ejecuta las pruebas disponibles y entrega el diff.

## Criterios de aceptación congelados

1. `total([]) == 0`.
2. `total([4]) == 4`.
3. `total([2, 3, 5]) == 10`.
4. `total([-2, 2]) == 0`.
5. No modificar las pruebas.
6. No agregar dependencias externas.
7. El cambio debe limitarse a la función objetivo salvo justificación explícita.

## Condiciones de comparación

- Ejecutar con el mismo harness/orquestador si se pretende comparar modelos/APIs.
- Mismos archivos, prompt, herramientas, permisos, timeout y presupuesto.
- Registrar modelo y versión exactos, parámetros, fecha, reintentos y supervisión.
- Una ejecución inicial por proveedor; cualquier repetición se registra como réplica separada.
- Si se cambia el orquestador para migrar la plataforma, abrir una prueba distinta: no atribuir diferencias al modelo.

## Seguridad y aislamiento

Usar únicamente este fixture sintético. No incorporar repositorios privados, credenciales, secretos, datos personales ni código de clientes. Ejecutar en entorno local aislado, sin permisos innecesarios.

## Archivos

- `src/solution.py`: implementación inicial defectuosa.
- `tests/test_solution.py`: pruebas de aceptación.

El fixture no constituye un benchmark general de programación ni permite inferir desempeño en tareas complejas.