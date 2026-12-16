# Inventario de reutilización metodológica

**Expediente:** CÁLCULO-ANTECESOR-001  
**Rama:** `research/calculo-antecesor`  
**Estado:** AUDITORÍA DOCUMENTAL COMPLETADA SOBRE LOS ARTEFACTOS EXAMINADOS  
**Alcance:** inspección de archivos existentes en `main`, sin ejecutar experimentos ni validar empíricamente sus resultados.

## 1. Resultado ejecutivo

El repositorio contiene instrumentos reutilizables para gobernanza de evidencia, falsabilidad, operacionalización, control de incertidumbre, criterios de aceptación y procedencia. No contiene, en los artefactos examinados, una matriz ya validada para medir dependencia de proveedores de infraestructura de IA. Por tanto, se reutilizan reglas metodológicas, no variables ni umbrales sustantivos de otros dominios.

## 2. Artefactos examinados

| Artefacto | Aporte reutilizable | No transferible / límite | Decisión |
|---|---|---|---|
| `MATEMATICAS_OLVIDADAS/00_FRAMEWORK/RESEARCH_MATRIX.md` (MO-FW-001 v0.1.3) | Afirmación atómica, estado epistémico, confianza separada, falsador, fuente/localizador, contraevidencia y registro de desviaciones. | Sus categorías CANAL/TRANSMISIÓN/RECEPCIÓN/ADOPCIÓN/ATRIBUCIÓN pertenecen a investigación historiográfica; no son dimensiones de dependencia de infraestructura. | REUTILIZAR estructura de auditoría; NO reutilizar taxonomía sustantiva. |
| `MATHEMATICAL_MODEL/README.md` | Separar definiciones, supuestos, conjeturas y resultados; declarar dominio, unidades, invariancia e identificabilidad. | No proporciona un modelo cuantitativo listo para este objeto. | REUTILIZAR como regla de formalización. |
| `ERROR_THEORY.md` | Comparación explícita entre objetos bajo condiciones y método; error como relación y no necesariamente resta. | No demuestra que dependencia o autonomía deban expresarse como error matemático ni que exista un operador único adecuado. | REUTILIZAR disciplina comparativa; mantener abierta cualquier formalización. |
| `PRINCIPLES.md` | Pruebas simétricas, separación error/fallo/incertidumbre, responsabilidad del observador, replicación/robustez, conservación de registros y separación exploración/confirmación. | Son principios metodológicos generales; no sustituyen un protocolo específico de migración o continuidad. | REUTILIZAR íntegramente como salvaguardas, adaptadas y citadas. |
| `EXPERIMENTS/MIOD-001-WATER/variables.csv` | Esquema de registro de variable, rol, sensor, unidad, tasa, ventana, calibración y estado primario. | Variables físicas del agua no tienen correspondencia automática con variables económicas u organizacionales. | REUTILIZAR solo el patrón de metadatos para variables. |
| `EXPERIMENTS/MIOD-001-WATER/acceptance_criteria.json` | Placeholders explícitos, nulos con semántica definida, separación entre criterio y autorización de ejecución, lista de procedencia. | Los criterios físicos y sus campos concretos no aplican al presente estudio. | REUTILIZAR el principio de no rellenar vacíos con defaults y el patrón de procedencia. |
| `EXPERIMENTS/MIOD-001-WATER/operationalization.md` y `protocol-v0.2.md` | No fijar umbrales sin instrumento, unidad, ventana, calibración, variabilidad, efecto mínimo y reglas previas. | El protocolo de perturbación/recuperación no es un diseño de migración tecnológica. | REUTILIZAR la obligación de justificar mediciones y criterios antes de confirmar. |
| `EXPERIMENTS/STATUS.md` | Vocabulario controlado para distinguir especificado, reportado, ejecutado, reproducible y replicado; resultados sintéticos separados de físicos. | Los estados no deben asignarse a este proyecto sin evidencia propia. | REUTILIZAR el vocabulario de estados de artefactos y ejecución. |
| `HYPOTHESES/SA-CIC-002-H1-H2-MIOD-FALSIFIABILITY.md` | Formular contrastes que realmente discriminen hipótesis; reconocer límites de identificabilidad y evitar que más datos reparen un diseño no discriminante. | Su objeto H1/H2 de continuidad funcional no guarda equivalencia conceptual con dependencia de proveedores. | REUTILIZAR la lógica de discriminación y límites; no sus hipótesis. |

## 3. Implementaciones examinadas

La implementación sintética MIOD-001 y su rerun reproducible son computaciones sobre indicadores sintéticos. El registro de experimentos declara expresamente que no miden agua, no validan el protocolo físico y no constituyen replicación independiente. No existe fundamento para reutilizar sus resultados, parámetros o código como evidencia sobre proveedores de IA.

**Decisión:** no copiar ni adaptar código de MIOD-001 en esta etapa. Primero se definirá si la investigación será documental/comparativa, estudio de casos con entrevistas, prueba técnica de migración o diseño mixto. La implementación se decidirá después de conocer las unidades de análisis y los datos accesibles.

## 4. Reglas que pasan al nuevo expediente

1. Cada afirmación sustantiva debe tener fuente, alcance, estado y posible falsador.
2. Separar definición conceptual, variable, indicador y método de observación.
3. No confundir datos ausentes con valores cero ni alternativas nominales con sustitutos viables.
4. No inferir poder de mercado solo a partir de concentración; documentar mecanismo y capacidad de imponer condiciones.
5. No inferir causalidad de una comparación transversal sin diseño que la identifique.
6. No construir un índice compuesto antes de examinar validez, escalas, pesos y sensibilidad.
7. Registrar desviaciones, datos negativos, limitaciones y resultados no concluyentes.
8. No promover el expediente a resultado empírico por haber creado una matriz o ejecutado código.

## 5. Hallazgos y pendientes

- **VERIFICADO:** existen instrumentos metodológicos sólidos para matriz de investigación, operacionalización, falsabilidad, procedencia y estados de ejecución.
- **VERIFICADO:** los artefactos MIOD-001 contienen límites explícitos que impiden transferir sus resultados al nuevo objeto.
- **NO DEMOSTRADO:** que una formalización matemática agregue valor frente a una matriz empírica convencional.
- **PENDIENTE:** elegir sector, unidad de análisis, periodo, capas de infraestructura y proveedores.
- **PENDIENTE:** identificar datos públicos, registros organizacionales o acceso técnico suficiente para medir salida, sustitución y continuidad.

## 6. Conclusión de auditoría

La reutilización legítima es principalmente metodológica. El nuevo expediente debe diseñar sus propios constructos e indicadores. La semejanza entre matrices no demuestra equivalencia entre dominios.

**Resultado:** INVENTARIO METODOLÓGICO COMPLETADO; DISEÑO EMPÍRICO AÚN NO DELIMITADO.
