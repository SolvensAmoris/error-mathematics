# ADDENDUM 003: OUT-001
## Ambigüedad del grafo de contacto y auditoría de la reimplementación l1Ha

**Expediente:** SCIENTISTTWO · OUT-001  
**Documento examinado:** *Cartan Moving Frames and Discrete Exterior Calculus for Self-Supervised Protein Structure Representation*  
**Proyecto:** Solvens Amoris · error-mathematics  
**Tipo:** Addendum de auditoría topológica y de implementación  
**Estado:** ESPECIFICACIÓN DEL PDF INCOMPLETA / REGLA DE l1Ha IDENTIFICADA / EQUIVALENCIA NO DEMOSTRADA  
**Fecha de corte:** 9 de diciembre de 2026

> **Alcance y procedencia.** Las citas del PDF en este expediente proceden de la extracción textual aportada para la auditoría. No se ha verificado independientemente el binario íntegro del PDF en esta sesión. El código de l1Ha se inspeccionó como reimplementación independiente, no como código fuente de los autores del artículo. Los hallazgos sobre l1Ha describen los archivos y blobs identificados abajo; no se atribuyen automáticamente al artículo.

---

## 1. OBJETIVO

Determinar si el PDF especifica de manera reproducible la construcción del grafo de contacto después del límite de 24 vecinos y documentar qué regla aplica la reimplementación independiente l1Ha.

Este Addendum complementa los Addenda 001 y 002. No los sustituye ni convierte la inspección de una reimplementación en evidencia sobre el código original.

## 2. LO QUE ESPECIFICA EL PDF

Según el texto extraído:

**Sección 3.2**
> “We build a residue contact graph G = (V, E) with edges eij whenever ∥ti −tj∥< rc (default rc = 8 Å)”

La condición de distancia es simétrica antes de aplicar cualquier restricción adicional: si la distancia entre dos posiciones satisface el umbral, la relación geométrica se cumple en ambos sentidos.

**Apéndice A.3**
> “We build the contact graph with a radius cutoff of 8 Å on Cα atoms. To avoid pathological dense subgraphs, we cap the maximum degree of any vertex at 24 by retaining only the 24 nearest neighbors.”

También se indica que el 2-esqueleto se construye mediante el complejo de cliques y que cada triángulo se orienta ordenando sus índices en sentido ascendente.

### Omisiones relevantes

El texto aportado no determina:

1. Si los 24 vecinos se seleccionan independientemente por vértice antes de construir un grafo no dirigido.
2. Si la simetría final se obtiene por unión, intersección u otra regla.
3. Si el límite de grado 24 se aplica antes o después de simetrizar.
4. Cómo se resuelven empates en la distancia del vecino de frontera.
5. Si el desempate es determinista e independiente del orden de entrada.

La frase “cap the maximum degree of any vertex at 24” sugiere que el grado final debe quedar limitado, pero no define un procedimiento que garantice simultáneamente ese límite y una relación de arista no dirigida cuando las selecciones locales no son recíprocas.

**Dictamen sobre el PDF:** la regla geométrica de contacto, el umbral, la intención de limitar el grado y el criterio de clique complex están ESPECIFICADOS. La construcción efectiva del grafo no dirigido después del límite permanece **UNRESOLVED**.

**Corrección terminológica:** la pregunta operativa no es si el propio vértice aparece entre sus vecinos, sino qué ocurre cuando (j) está entre los 24 vecinos seleccionados por (i), pero (i) no está entre los 24 seleccionados por (j). El código inspeccionado excluye explícitamente los autoenlaces.

## 3. REIMPLEMENTACIÓN INDEPENDIENTE l1Ha

Repositorio: `l1Ha/cartan-dec-miae`  
La documentación del propio repositorio declara que es una reimplementación independiente y que no dispuso del código de los autores.

Archivos y blobs inspeccionados:

- `cartan_dec/geometry.py`: `37e20e41fc4fcd6999f0ee7825b467becc8b9cbe`
- `cartan_dec/model.py`: `ed047d000b806d7073118af11c8019699c5a850b`
- `cartan_dec/losses.py`: `e76fd822e157fa6268feaeca592c52983cdb5ce4`
- `docs/method.md`: `a091a394095c29460771f4068ee5af97f8a44fde`
- `tests/test_geometry.py`: `bf1d02d99827915dccfb98081b0e51db1c37a39c`

### 3.1 Selección y simetrización en `contact_adjacency()`

La función:

1. Calcula distancias mediante `torch.cdist`.
2. Construye la adyacencia inicial con `dist < radius).
3. Elimina la diagonal y aplica la máscara de vértices válidos.
4. Si `max_neighbors` está activo, selecciona los vecinos más cercanos por fila mediante `masked_dist.topk(..., largest=False)`.
5. Simetriza con:

```python
adj = (sparse | sparse.transpose(-1, -2)) & adj
```

**Clasificación de la simetrización:** **UNION**.

La unión puede producir un grado final superior a (k): basta con que otros vértices seleccionen a (i), aunque (i) no los haya seleccionado. Por ello, esta operación no garantiza por sí sola un grado máximo final de 24.

El código no define una clave secundaria explícita para resolver empates de distancia en el top-k. No debe suponerse un desempate estable por índice.

### 3.2 Diferencia entre configuración y límite efectivo

En `CartanDECConfig`, el valor predeterminado es:

```python
max_neighbors: Optional[int] = None
```

Por tanto, en la configuración predeterminada de este modelo no se aplica el top-24 dentro de `contact_adjacency()`.

Existe un segundo límite, distinto, en `triangle_curvature()`:

```python
max_neighbor_slots: int = 24
```

La función calcula el grado máximo de la adyacencia recibida y limita los espacios considerados a 24. Para obtener la lista de vecinos usa:

```python
torch.topk(adj.to(torch.uint8), k=slots, dim=-1,
           largest=True, sorted=False)
```

La entrada de esta selección es una matriz binaria de adyacencia, no una matriz de distancias. Cuando un vértice tiene más de 24 vecinos, los candidatos tienen todos el mismo valor binario. El código no conserva necesariamente los 24 vecinos geométricamente más cercanos ni define un desempate por índice.

Después, la función comprueba si cada pareja de vecinos también está conectada, ordena los tres índices y cuenta cada triángulo una sola vez. Esto identifica cliques entre los vecinos retenidos, pero si el grado supera 24 puede omitir triángulos del grafo completo.

### 3.3 Consecuencia

La implementación contiene dos mecanismos diferentes:

- Un top-k geométrico opcional por vértice, seguido de simetrización por unión.
- Un límite de 24 posiciones para enumerar vecinos en el cálculo de triángulos, aplicado sobre la adyacencia binaria.

No son operaciones equivalentes. Con la configuración predeterminada, el primero está desactivado y el segundo permanece activo.

**Resultado:** la reimplementación l1Ha usa unión cuando se activa el top-k de adyacencia, pero su configuración predeterminada no activa ese top-k. El cálculo de triángulos puede truncar vecinos por un mecanismo distinto que no selecciona explícitamente los más cercanos.

## 4. PRUEBAS INSPECCIONADAS

En `tests/test_geometry.py` se encontraron pruebas de ortonormalidad de marcos, ida y vuelta SO(3), conexión relativa, forma y finitud de curvatura, kernel de calor e integración de secuencias.

En el archivo inspeccionado no se encontraron pruebas que establezcan:

- que la unión conserve grado máximo 24;
- que la intersección o unión sea la regla exigida por el PDF;
- un desempate determinista para distancias idénticas;
- que el límite de vecinos usado al enumerar triángulos preserve los 24 más cercanos;
- que todos los cliques del grafo de entrada se enumeren cuando el grado supera 24.

No se ejecutó la suite de pruebas en esta auditoría. La afirmación anterior describe la inspección estática del archivo de pruebas, no un resultado de ejecución.

## 5. SIGUIENTE ESLABÓN: OPERADOR Y PÉRDIDA EN l1Ha

La inspección de los archivos de geometría, modelo y pérdidas permite avanzar al siguiente eslabón, con alcance limitado a esta reimplementación.

### 5.1 Expresión del operador

En `triangle_curvature()`, los triángulos retenidos se ordenan como (a < b < c) y se calcula:

[
Omega_f =
omega_{ab}+omega_{bc}+omega_{ca}
+rac12(omega_{ab}	imesomega_{bc}).
]

El producto vectorial implementa el conmutador en la representación por vectores de rotación. El resultado se acumula en los tres vértices y se promedia por el número de triángulos incidentes.

Esto describe la operación del código l1Ha; no demuestra que el código original del artículo haga lo mismo.

### 5.2 Uso en el objetivo de entrenamiento

En `cartan_loss()`:

- Se calcula un MSE entre los vectores de curvatura predichos y los objetivos.
- Se calcula otro MSE entre sus magnitudes.
- Se combina como:

[
L_{mathrm{curvature}} =
L_{mathrm{vector}} + 0.5L_{mathrm{energy}}.
]

- El término se pondera por `lambda_curvature`, cuyo valor predeterminado es 1.

El decodificador predice un vector de tres componentes por residuo mediante `curvature_head`. Los objetivos proceden de la agregación de los triángulos descrita arriba.

La atención geométrica también usa una similitud por pares entre vectores de curvatura normalizados. La implementación concreta es un producto interno de vectores unitarios, escalado por cabeza de atención.

**Precisión de nomenclatura:** el código llama a este término `l_curvature` y al peso `lambda_curvature`; no utiliza literalmente un identificador `L_Omega`. La correspondencia conceptual con (L_Omega) debe mantenerse como descripción, no como identidad nominal del código.

## 6. MATRIZ DE ESTADO

| Elemento | Estado | Base |
|---|---|---|
| Radio de contacto de 8 Å en el PDF | ESPECIFICADO | Sección 3.2 y Apéndice A.3, según texto aportado |
| Intención de limitar grado a 24 en el PDF | ESPECIFICADA | Apéndice A.3 |
| Regla final de simetrización del PDF | UNRESOLVED | No se indica unión/intersección |
| Desempate de distancias en el PDF | UNRESOLVED | No se indica criterio |
| Grado final después del límite en el PDF | UNRESOLVED | No se define el orden operativo |
| Simetrización de l1Ha cuando top-k está activo | VERIFICADA EN CÓDIGO: UNION | Operación OR entre matriz y transpuesta |
| Top-24 de adyacencia en configuración predeterminada l1Ha | NO ACTIVO | `max_neighbors=None` |
| Límite de vecinos para enumeración de triángulos l1Ha | VERIFICADO EN CÓDIGO: 24 SLOTS | `triangle_curvature()` |
| Selección de esos slots por distancia | NO | Se aplica top-k sobre adyacencia binaria |
| Desempate explícito en l1Ha | NO IDENTIFICADO | No hay clave secundaria en las operaciones inspeccionadas |
| Fórmula de curvatura en l1Ha | VERIFICADA EN CÓDIGO | Suma de enlaces y medio producto vectorial |
| Uso de curvatura en la pérdida l1Ha | VERIFICADO EN CÓDIGO | MSE vectorial + 0.5 MSE de magnitud |
| Equivalencia de l1Ha con el artículo | NO DEMOSTRADA | Reimplementación independiente |

## 7. DICTAMEN

El PDF, según el texto aportado, no especifica completamente cómo se obtiene un grafo no dirigido de grado máximo 24 a partir de selecciones locales de vecinos. La clasificación correcta para simetrización, desempates y grado efectivo posterior es **UNRESOLVED**.

l1Ha resuelve la simetrización mediante unión cuando se activa su parámetro top-k. Sin embargo, la unión puede exceder el grado máximo solicitado. Además, el valor predeterminado del modelo desactiva ese top-k, mientras que la enumeración de triángulos aplica un límite separado de 24 vecinos sobre una matriz binaria.

Por tanto, la implementación inspeccionada no permite cerrar la ambigüedad del PDF ni debe presentarse como reproducción fiel de esa parte del método. Sí permite identificar una decisión concreta de l1Ha y una posible fuente de omisión de triángulos.

La auditoría del operador y de la pérdida en l1Ha queda descrita en la sección 5. La validez matemática de la interpretación geométrica del operador sigue sujeta a las conclusiones del Addendum 002 y a verificaciones adicionales.

**Cadena de dependencia conservada:**

[
	ext{grafo efectivo}
ightarrow
	ext{2-esqueleto efectivo}
ightarrow
	ext{orientación}
ightarrow
Omega
ightarrow
L_{mathrm{curvature}}.
]

**Conclusión central:** una regla identificada en la reimplementación no completa una especificación omitida por el artículo.

**NO EVIDENCE → NO ACCEPTANCE.**
