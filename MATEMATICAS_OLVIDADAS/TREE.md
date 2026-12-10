# Árbol y grafo de Matemáticas Olvidadas

## Árbol documental

```text
MATEMATICAS_OLVIDADAS/
├── README.md                         # Carta de investigación y reglas
├── TREE.md                           # Este mapa: árbol + grafo
├── 00_FRAMEWORK/
│   ├── TAXONOMY.md                   # Mecanismos de pérdida/atribución
│   ├── RESEARCH_MATRIX.md            # Matriz común de reconstrucción
│   └── EVIDENCE_PROTOCOL.md          # Protocolo de evidencia y fuentes
├── 01_CASES/
│   ├── NAK-001_NAKASAWA/
│   │   ├── CASE.md                   # Expediente principal
│   │   ├── SOURCE_REGISTER.md        # Registro bibliográfico
│   │   ├── MATHEMATICAL_RECONSTRUCTION.md
│   │   └── ATTRIBUTION_TIMELINE.md
│   └── KER-001_KERALA/
│       ├── CASE.md
│       ├── SOURCE_REGISTER.md
│       ├── MATHEMATICAL_RECONSTRUCTION.md
│       └── TRANSMISSION_HYPOTHESES.md
├── 02_COMPARATIVE/
│   ├── NAKASAWA_vs_KERALA.md
│   └── MECHANISM_COMPARISON.md
├── 03_PRIMARY_SOURCES/
│   ├── BIBLIOGRAPHY.md
│   └── SOURCE_CRITICISM.md
├── 04_ANALYSIS/
│   ├── CLAIM_LEDGER.md
│   ├── OPEN_QUESTIONS.md
│   └── COUNTEREVIDENCE.md
└── 99_ARCHIVE/
    ├── REJECTED_HYPOTHESES.md
    └── SUPERSEDED_VERSIONS.md
```

Los directorios aún no materializados se crearán cuando exista contenido que justifique su apertura. Git no conserva carpetas vacías.

## Grafo de dependencias epistemológicas

```mermaid
flowchart TD
    A[00 Framework] --> B[01 Case studies]
    C[03 Primary sources] --> D[Claim ledger]
    D --> B
    B --> E[02 Comparative analysis]
    E --> F[Mechanism comparison]
    D --> G[04 Analysis]
    G --> H[Counterevidence]
    G --> I[Open questions]
    H --> E
    I --> B
    J[99 Archive] -. preserves .-> G
```

## Reglas de dependencia

- Ninguna conclusión comparativa puede preceder a la reconstrucción individual de los casos.
- Cada afirmación factual de un expediente debe apuntar a una entrada del registro de fuentes.
- Cada hipótesis de transmisión debe especificar evidencia positiva esperada, evidencia contraria y condiciones de refutación.
- La reconstrucción matemática debe distinguir transcripción, traducción, interpretación moderna y equivalencia demostrada.
- La cronología no prueba causalidad.
- La semejanza de resultados no prueba contacto ni transmisión.
- El archivo conserva hipótesis rechazadas sin devolverles estatus de afirmación vigente.

## Convención de nodos

- `FW`: framework metodológico.
- `NAK`: expediente Nakasawa.
- `KER`: expediente Kerala.
- `CMP`: análisis comparativo.
- `SRC`: fuente.
- `CLM`: afirmación individual.
- `HYP`: hipótesis.
- `CTR`: contraevidencia.

El grafo representa dependencias documentales y lógicas, no una afirmación de causalidad histórica.
