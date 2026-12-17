## 2026-12-17 — MIOD-001: export durable del artifact de reproducibilidad (issue #7, parte A)
- Se exportó el artifact `miod-001-replication-results` del run 48825557587 (artifact ID 16544746899) antes de su expiración (2027-01-10).
- Se añadió `SYNTHETIC/REPLICATION-001/ARCHIVE-001/` con `diff_report.md`, `results/summary.json`, `results/replicate_results.csv`, `results/README.md` y `SHA256SUMS.txt`.
- Se documentó la cadena de procedencia (commits de run y referencia, seed 20261125, digest de imagen base) en `ARCHIVE-001/README.md`.
- Queda pendiente el depósito en Zenodo con DOI y su registro en `REPORT.md` y `STATUS.md` (requiere token de acceso; no se realizó en este cambio).
- El estado del rerun sigue siendo `REPRODUCIBLE`; este cambio no transiciona ningún estado del registry.

## 2026-12-12 — ORGANIZACIÓN DE AUDITORÍAS
- Se creó `auditorías/` como directorio central e índice para los expedientes de auditoría.
- Se trasladó CHANDRASEKARAN-001 desde `docs/` a `auditorías/`, conservando su contenido y estado PARCIAL.
- Se actualizó el mapa del repositorio. El expediente sobre el mamut aún no se ha localizado y no se incorpora hasta verificar su archivo y procedencia.

## 2026-12-12 — CHANDRASEKARAN-001: matriz inicial de auditoría matemática
- Se añadió `auditorías/CHANDRASEKARAN-001-MATHEMATICAL-AUDIT-MATRIX-v0.1.md` para `An algebraic quantization of gravity from the null cone`, arXiv:2611.34924v4.
- Se separaron diez obligaciones matemáticas en fidelidad documental, validez algebraica, validez analítica, régimen de validez y alcance inferencial.
- Se registró como punto crítico la positividad que alimenta (5.47): el soporte localizado es perturbativo / a un loop y falta identificar una cota explícita suficiente de órdenes superiores para extender la conclusión al régimen exacto.
- Se conservaron controles negativos: (4.53) sí respalda la convergencia absoluta de la reordenación examinada; no se registró una refutación algebraica directa de la prueba de ciclos.
- Se distinguieron los argumentos sobre (C_D) y (C_b), y se mantuvieron como parciales las cotas y la finitud de traza a un loop.
- La matriz es inicial y parcial; no afirma refutación del artículo ni auditoría independiente completa.

## 2026-12-11 — SMITH CHART: compensación de inductancia parásita
- Se añadió `docs/SMITH_CHART_PARASITIC_COMPENSATION.md` con la derivación de una adaptación en paralelo para (z_L=0.5+j0.5), (Z_0=50\,\Omega) y (f=1\,\text{GHz}).
- Se distinguió la susceptancia normalizada de la admitancia física requerida y se obtuvo (C_{ideal}=3.1831\,\text{pF}).
- Bajo el modelo serie (L_s-C), con (L_s=0.5\,\text{nH}) y (R_s=0), se derivó (C_{comp}=2.9949\,\text{pF}), que cancela la reactancia parásita en el punto de diseño.
- Se contrastó el capacitor ideal sin compensación: (|\Gamma|\approx0.03350), (S_{11}\approx-29.50\,\text{dB}), (Z_T\approx49.776-j3.337\,\Omega).
- Se delimitó que la adaptación exacta es analítica y condicionada al modelo; resistencia serie, encapsulado, montaje, banda y medición quedan fuera de la demostración.
- Se actualizó el mapa del README. No se modificó `chip-4-elementos`; una transferencia posterior requerirá traducir el caso a contrato, datos y pruebas explícitas.

## 2026-12-09 — GOOGLE DEEPMIND LIMIT: Addendum 005, Teorema 1
- Se añadió `docs/DEEPMIND-LIMIT-001_ADDENDUM-005.md` v0.2 con la reconstrucción formal del Teorema 1 de *On the Theoretical Limitations of Embedding-Based Retrieval*.
- Se corrigió la atribución de la demostración: el argumento es sphere packing, no dimensión VC ni Sauer-Shelah.
- Se desarrolló la separación mínima entre consultas, el empaquetamiento de bolas y la comparación de volúmenes que produce la cota.
- Se corrigió el comportamiento del margen: cuando γ tiende a cero, la cota inferior tiende a cero; esto no demuestra que una dimensión baja sea suficiente.
- Se hicieron explícitas las hipótesis de normalización, producto interno, margen, cobertura universal y dimensión finita.
- Se delimitaron consultas probables, multivectores, similitud no lineal, magnitudes no acotadas y recuperación basada en grafos, sin afirmar evasiones automáticas ni límites universales.
- Se separó el resultado analítico de los resultados empíricos reportados; el fracaso de una configuración de optimización no demuestra el teorema ni establece un límite práctico universal.
- Se delimitó la relación con REPRESENTATION ≠ STATE como compatibilidad y caso formal particular, no como demostración ontológica universal.
- Se actualizó el mapa del README. El addendum queda congelado documentalmente; no certifica replicación independiente de los experimentos.

## 2026-12-09 — GOOGLE DEEPMIND LIMIT: contraste de qrels entre variantes
- Se añadió `docs/CASE_STUDY_DEEPMIND_LIMIT.md` con el contraste del generador del notebook y los qrels JSONL publicados.
- Se verificaron 2,000 registros, 1,000 consultas y dos documentos relevantes por consulta en cada variante.
- Se contaron 46 documentos relevantes únicos en LIMIT-small y 46 en LIMIT.
- Se calculó la intersección de ambos conjuntos: 0 documentos compartidos; los 46 identificadores de cada variante son exclusivos de ella.
- Se registró que la ejecución independiente del generador es una inferencia compatible con los datos, no un hecho histórico demostrado por los qrels.
- Se delimitó que este hallazgo no valida la cota teórica ni constituye una reproducción integral del experimento.

## 2026-12-09 — SCIENTISTTWO OUT-001: Addendum 003, grafo de contacto y auditoría l1Ha
- Se añadió `docs/SCIENTISTTWO_OUT-001_ADDENDUM-003.md` para registrar que el PDF, según la extracción textual aportada, no determina la simetrización del grafo después del límite de 24 vecinos ni el desempate de distancias iguales.
- Se corrigió la formulación del caso no recíproco: el problema es que j seleccione a i entre sus 24 vecinos y que i no seleccione a j; no se trata de incluir un autoenlace.
- Se inspeccionó la reimplementación independiente l1Ha. `contact_adjacency()` simetriza por unión cuando `max_neighbors` está activo, pero esa unión puede superar el grado solicitado.
- Se registró que `CartanDECConfig.max_neighbors` vale `None` por defecto y que `triangle_curvature()` aplica un límite separado de 24 slots mediante top-k sobre adyacencia binaria, no por distancia.
- Se documentaron la fórmula de curvatura y el término de pérdida implementados en l1Ha, sin atribuir esa implementación al artículo original.
- Se inspeccionaron los tests estáticamente; no se ejecutó la suite. La equivalencia de l1Ha con el método original permanece NO DEMOSTRADA.

## 2026-12-09 — SCIENTISTTWO OUT-001: Addendum 002, conexión y curvatura discreta
- Se añadió `docs/SCIENTISTTWO_OUT-001_ADDENDUM-002.md` con el análisis algebraico de la conexión definida mediante rotaciones relativas entre marcos.
- Se demostró, bajo esa definición, la cancelación telescópica de la holonomía en ciclos cerrados.
- Se corrigió el análisis BCH: la fórmula documentada no es la expansión general de tres factores independientes, pero puede cancelar hasta segundo orden bajo el cierre telescópico local.
- Se distinguió la transformación de enlaces bajo cambios locales de marco de la conjugación de la holonomía de ciclo; no se atribuyó invariancia automática a la expresión truncada de curvatura.
- Se mantuvo pendiente el cotejo independiente de las ecuaciones con el PDF íntegro, la implementación de `L_Ω`, la cota de error y la construcción del 2-esqueleto.
- El addendum no valida ni refuta las métricas experimentales y no afirma que la fórmula se haya implementado tal como aparece en la transcripción.

## 2026-12-08 — PUBLICATION AUDIT: Microsoft source separation addendum 001
- Se añadió `docs/PUBLICATION_AUDIT_MICROSOFT_AI_SAFETY_CANT_WAIT-ADDENDUM-001.md` para corregir el alcance de la auditoría v1.0.
- Se separaron como objetos distintos el artículo web oficial firmado por Brad Smith, el white paper PDF y la captura del post atribuido a Satya Nadella.
- Se verificó que “The AI sector will not save itself” y “Self-regulation, while vital, seldom sustains public trust” aparecen en el artículo web oficial; el resultado previo de “no localizado” queda limitado al PDF consultado.
- Se inscribieron los cinco frentes resumidos en la captura de X; permalink, fecha original e integridad completa del post siguen pendientes.
- Se actualizó el mapa del README. El addendum es una corrección documental manual; no se ejecutó EPIS ni el adaptador.

## 2026-12-08 — PUBLICATION AUDIT: Microsoft, AI Safety Can’t Wait v1.0
- Se añadió `docs/PUBLICATION_AUDIT_MICROSOFT_AI_SAFETY_CANT_WAIT.md` como auditoría documental manual del PDF institucional de Microsoft.
- Se separaron 12 afirmaciones atómicas y se registraron convergencias, citas no localizadas, límites de KYC, alcance de la analogía nuclear y la propuesta graduada sobre investigación autónoma/RSI.
- Se corrigió la atribución individual a Brad Smith: no quedó establecida en el PDF consultado.
- Se clasificó la adopción de StarkCore como NO ESTABLECIDA, sin convertir ausencia de evidencia en evidencia de ausencia.
- Se registró que los incidentes descritos por Microsoft son reportados por la institución hasta cotejar sus fuentes subyacentes.
- Se documentó que la URL y captura íntegra de la publicación secundaria no fueron proporcionadas; el expediente no certifica su autoría ni contexto.
