# ACFI-001 — Interfaz de referencia con Emantergia v0.1

## 1. Fuente inspeccionada

Repositorio: https://github.com/SolvensAmoris/emantergia  
Archivos revisados:
- `README.md`
- `DAX_v45_EJECUTABLE.py`
- `AUDITAR_DAX.py`
- `src/dax_core.py`

La implementación declara `TipoCiclo.RECURRENTE` y `TipoCiclo.ESTRUCTURAL`. En el código revisado:
- `desenrollar()` expande un ciclo en una secuencia finita de nodos indexados;
- `condensar_como_super_nodo_cerrado()` conserva nodos internos en un supernodo cerrado;
- `kosaraju_iterative()` identifica componentes fuertemente conexas;
- `kahn()` comprueba si el grafo actual admite orden topológico.

Esto acredita la presencia de esas construcciones en el código inspeccionado. No acredita que el motor represente por sí mismo una dinámica física ni que sus transformaciones preserven magnitudes termodinámicas.

## 2. Correspondencia limitada con ACFI

| Emantergia | Uso candidato en ACFI | Límite |
|---|---|---|
| `RECURRENTE` | Representar procesos que vuelven a ocurrir, mediante eventos indexados si se requiere un plan finito | Desenrollar un ciclo no demuestra equivalencia dinámica ni conserva automáticamente energía |
| `ESTRUCTURAL` | Mantener un cierre relacional como estructura explícita | Un supernodo cerrado no es automáticamente un estado físico estable |
| DAG / orden topológico | Ordenar dependencias del plan de control y verificar precedencias | El plan DAG no sustituye las ecuaciones de evolución temporal |
| SCC | Detectar regiones cíclicas en el grafo de dependencias | Una SCC no identifica por sí sola un ciclo termodinámico |

## 3. Regla de separación

ACFI utilizará dos representaciones conectadas, pero no intercambiables:

1. **Grafo de control:** DAG finito de fases, guardas, precondiciones, postcondiciones y decisiones.
2. **Modelo de dinámica:** evolución física o fenomenológica del estado, que puede incluir recurrencia, relajación y ciclos.

La conexión entre ambas debe ser una función explícita de interfaz. No se inferirá que el DAG es la realidad física.

## 4. Condición para reutilizar código

No importar ni modificar `emantergia` como dependencia de ACFI en esta etapa. Primero se definirá un contrato de datos mínimo:
- identificador de fase;
- estado de entrada y salida;
- precondición y postcondición;
- intervalo o duración;
- flujo de energía de entrada;
- calor exportado con signo;
- incertidumbre y procedencia;
- invariantes comprobados y resultado.

Solo después de probar el contrato con casos sintéticos se evaluará una integración de software.

## 5. Estado epistemológico

- Existencia de las funciones y enumeraciones citadas: **VERIFICADO EN EL CÓDIGO INSPECCIONADO**.
- Correspondencia con la arquitectura ACFI: **PROPUESTA DE INTERFAZ**.
- Equivalencia física o termodinámica: **NO DEMOSTRADA**.
