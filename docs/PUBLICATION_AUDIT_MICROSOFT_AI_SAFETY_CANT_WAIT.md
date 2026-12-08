# PUBLICATION_AUDIT — Microsoft, “AI Safety Can’t Wait”

**Título:** Convergencia conceptual sin adopción establecida: auditoría documental de *AI Safety Can’t Wait*  
**Autor del expediente:** Luis Alberto Burciaga Miker  
**Proyecto:** Solvens Amoris · error-mathematics  
**Tipo:** Auditoría documental de propuesta institucional y afirmaciones atribuidas  
**Versión:** v1.0  
**Fecha de corte:** 2026-12-08  
**Estado:** AUDITORÍA DOCUMENTAL MANUAL / CONVERGENCIA CONCEPTUAL IDENTIFICADA / ADOPCIÓN NO ESTABLECIDA  
**Fuente primaria:** Microsoft, *AI Safety Can’t Wait: A framework for bold action to protect the public*, diciembre de 2026.  
**URL:** https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/AI-Safety-Cant-Wait.pdf

---

## 0. Alcance y límites

Este expediente contrasta afirmaciones de una publicación secundaria con el documento institucional primario de Microsoft. No evalúa la sinceridad de las intenciones de Microsoft ni afirma que Microsoft haya adoptado, validado o reconocido StarkCore.

**Limitación de captura:** al corte de esta auditoría se dispone del PDF primario, pero no de la URL, captura íntegra ni metadatos verificables de la publicación secundaria original. Por tanto, se auditan las afirmaciones secundarias reproducidas en el material de trabajo, no la integridad completa de la publicación, su autoría ni su contexto editorial.

El PDF consultado tiene 59 páginas. La revisión textual y de secciones se realizó sobre el documento oficial. No se verificaron de forma independiente todas las fuentes subyacentes citadas por Microsoft. Los incidentes descritos por Microsoft se clasifican como **reportados por Microsoft** mientras no se cotejen sus fuentes primarias particulares.

Este expediente es una auditoría documental manual. **No es una ejecución de EPIS-001**, no es una ejecución del adaptador documental y no constituye una prueba adversarial del contrato DOCUMENTARY-CASE-IMPORT-001.

## 1. Identificación de la fuente primaria

| Campo | Registro |
|---|---|
| Institución emisora | Microsoft |
| Título | *AI Safety Can’t Wait: A framework for bold action to protect the public* |
| Fecha inscrita | December 2026 |
| Formato consultado | PDF |
| Extensión consultada | 59 páginas |
| Autoría individual | No establecida en el PDF consultado |
| Atribución a Brad Smith | No corroborada como autoría de este documento |
| Acceso | PDF oficial accesible durante la auditoría |
| Fuentes subyacentes | No todas inspeccionadas de manera independiente |

La búsqueda textual de “Brad Smith” no estableció que sea autor individual del documento. Su aparición en una referencia o nota a otro texto no basta para atribuirle la autoría de este PDF. En consecuencia, este expediente se refiere a **Microsoft como emisor institucional**.

## 2. Matriz de afirmaciones atómicas

| ID | Afirmación examinada | Resultado | Corrección / límite |
|---|---|---|---|
| PA-MSA-001 | Microsoft separa la inteligencia del modelo de la autoridad sobre datos, herramientas, credenciales y acciones consecuenciales. | CORROBORADO | Formulación explícita en p. 33. |
| PA-MSA-002 | Microsoft describe fallos o insuficiencias de control de agentes. | CORROBORADO COMO CONTENIDO DEL DOCUMENTO | Los episodios se presentan como reportados por Microsoft; sus fuentes subyacentes requieren cotejo individual. |
| PA-MSA-003 | El PDF afirma “The AI sector will not save itself”. | NO LOCALIZADO | La frase exacta no se localizó en el PDF consultado. No citarla como frase del documento. |
| PA-MSA-004 | El PDF afirma “Self-regulation, while vital, seldom sustains public trust”. | NO LOCALIZADO | La frase exacta no se localizó en el PDF consultado. No atribuirla a este documento sin otra fuente primaria. |
| PA-MSA-005 | Microsoft sostiene que la seguridad no puede descansar únicamente en desarrolladores de modelos. | CORROBORADO | El documento distribuye responsabilidades entre actores de la cadena de cómputo, plataforma, aplicación y despliegue. |
| PA-MSA-006 | Microsoft propone KYC para proveedores de cómputo y otros actores. | CORROBORADO, CON ALCANCE AMPLIADO | Incluye identidad, beneficiario efectivo/controlador, propósito, actividad posterior, vigilancia y medidas proporcionales. |
| PA-MSA-007 | KYC por sí solo garantiza uso seguro, intención legítima o verdad operativa. | NO SOSTENIDO | El documento propone controles en capas. La identidad y la diligencia debida no demuestran por sí solas la legitimidad de cada acción ni la verdad de sus resultados. |
| PA-MSA-008 | Microsoft propone límites a formas de autonomía en investigación y desarrollo. | CORROBORADO | Distingue investigación dirigida por humanos, autonomía acotada y formas más extensivas de investigación o mejora autónoma. |
| PA-MSA-009 | Microsoft propone prohibir toda auto-mejora recursiva (RSI). | REFUTADO COMO LECTURA DEL PDF | Propone límites graduados, evaluación y posibles requisitos de autorización para actividades de mayor riesgo; no una prohibición general de toda RSI. |
| PA-MSA-010 | La analogía con el sector nuclear afirma equivalencia física o tecnológica entre IA y energía nuclear. | NO SOSTENIDO | La analogía es ilustrativa y regulatoria. No establece equivalencia ontológica o física. |
| PA-MSA-011 | Microsoft solicita intervención y supervisión pública para riesgos de alta consecuencia. | CORROBORADO | El documento contempla autoridad pública y medidas graduadas, justificadas por evidencia y sujetas a revisión. |
| PA-MSA-012 | Microsoft acepta, adopta o valida StarkCore. | NO ESTABLECIDO | La convergencia conceptual no acredita conocimiento, reconocimiento, adopción ni validación del marco. |

**Nota de clasificación:** “no localizado” describe el resultado de la búsqueda en el documento consultado; no demuestra que una frase no exista en ningún otro texto de Microsoft o de sus representantes.

## 3. Hallazgos críticos

### H1. Convergencia conceptual en la separación entre inteligencia y autoridad

En la p. 33, Microsoft sostiene que la inteligencia proporcionada por el modelo debe separarse de la autoridad sobre datos, herramientas, credenciales y acciones consecuenciales. El documento propone controles externos al modelo y a sus instrucciones, identidad diferenciada del agente, responsable identificable, propósito definido, permisos mínimos, límites en distintas capas, monitoreo, registros verificables y mecanismos externos de intervención.

La correspondencia con **AGENCY ≠ AUTHORITY** es fuerte en el plano conceptual. No equivale a una adopción de StarkCore ni demuestra que la propuesta esté implementada o sea eficaz en sistemas desplegados.

### H2. Citas atribuidas no localizadas

No se localizaron en el PDF las expresiones:

- “The AI sector will not save itself”.
- “Self-regulation, while vital, seldom sustains public trust”.

No deben presentarse como citas de este documento. Microsoft sí sostiene que la seguridad no puede descansar únicamente en los desarrolladores de modelos y distribuye responsabilidades entre distintos actores. Esa formulación verificable no debe reemplazarse por una cita más contundente que no aparece en la fuente.

### H3. KYC y controles en capas

La lectura que reduce la propuesta a una comprobación de identidad es incompleta. El documento incluye beneficiario efectivo o controlador, propósito de acceso, vigilancia de actividad, detección de compromiso o evasión y medidas proporcionales, incluida la revocación.

La crítica que permanece válida es más precisa: **KYC y diligencia debida no equivalen a verificación continua de cada acción, ni demuestran por sí solos intención, autorización contextual o verdad operativa**. Microsoft intenta complementar KYC con controles técnicos y organizativos en varias capas.

### H4. Analogía nuclear

El documento recurre a sectores de alto riesgo, incluidos ámbitos nucleares, radiológicos y biológicos, para ilustrar mecanismos de supervisión y límites públicos proporcionales. No afirma que la IA y la energía nuclear sean tecnologías equivalentes. La pregunta crítica adecuada es qué mecanismos regulatorios son transferibles y bajo qué condiciones, no si ambas tecnologías son idénticas.

### H5. Límites a RSI, no prohibición universal

Microsoft diferencia formas de investigación dirigidas por humanos, autonomía acotada y formas más extensivas de investigación o mejora autónoma. La propuesta contempla evaluación, límites y posibles autorizaciones previas para actividades de riesgo elevado. Describirla como una prohibición total de RSI excede lo que establece el PDF.

## 4. Correspondencia conceptual con StarkCore

| Distinción | Correspondencia observada | Límite |
|---|---|---|
| **AGENCY ≠ AUTHORITY** | Separación explícita entre inteligencia del modelo y autoridad sobre recursos y acciones. | Convergencia conceptual; no adopción. |
| **REPRESENTATION ≠ STATE** | Los registros y políticas no sustituyen la comprobación del estado de ejecución. | El PDF no formula esta distinción con esa terminología. |
| **VALID ≠ AUTHORIZED** | La evaluación de seguridad y la autorización para actuar son problemas diferentes. | Correspondencia analítica; no debe atribuirse como formulación textual de Microsoft. |
| **DETECT ≠ VERIFY ≠ AUTHORIZE ≠ EXECUTE** | La propuesta separa monitoreo, evidencia, permisos e intervención. | No demuestra por sí misma que cada etapa esté implementada o sea independiente. |
| **AUTHENTICITY ≠ TRUTH** | Los registros verificables pueden aportar trazabilidad, pero no garantizan la verdad de lo registrado. | Es una lente epistemológica aplicada por este análisis, no una tesis textual atribuible a Microsoft. |

La propuesta de Microsoft es un objeto institucional pertinente para contrastar estas distinciones con una arquitectura concreta de gobernanza. No constituye evidencia de que StarkCore sea correcto, completo, novedoso o eficaz.

## 5. Dictamen

| Dimensión | Resultado |
|---|---|
| Convergencia conceptual | ALTA |
| Adopción institucional de StarkCore | NO ESTABLECIDA |
| Validación empírica de StarkCore | NO ESTABLECIDA |
| Propuesta normativa de Microsoft | CORROBORADA COMO CONTENIDO DEL PDF |
| Autoría individual de Brad Smith | NO ESTABLECIDA |
| Citas sobre autorregulación | NO LOCALIZADAS EN EL PDF |
| Interpretación secundaria inicial | REQUIERE CORRECCIONES |

**Dictamen:** el documento de Microsoft contiene una propuesta explícita de separación entre inteligencia y autoridad, controles externos al modelo, trazabilidad y supervisión pública proporcional. Existe convergencia conceptual relevante con varias distinciones de StarkCore. No hay evidencia suficiente para afirmar adopción, reconocimiento o validación institucional del marco.

La interpretación secundaria debe retirar las dos citas no localizadas, corregir la atribución de autoría, ampliar la descripción de KYC, matizar la analogía nuclear y sustituir la afirmación de prohibición general de RSI por la descripción de límites graduados.

## 6. Registro de fuentes y localizadores

**S1. Fuente primaria institucional**

Microsoft. *AI Safety Can’t Wait: A framework for bold action to protect the public*. Diciembre de 2026.  
https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/AI-Safety-Cant-Wait.pdf

Localizadores consultados:

- pp. 2–5: resumen ejecutivo, contexto y distribución de responsabilidades.
- pp. 8–9: incidentes y límites de control descritos por Microsoft.
- pp. 18–24: investigación autónoma, RSI, límites graduados y analogías regulatorias.
- p. 33: separación entre inteligencia y autoridad, controles externos, permisos, registros e intervención.
- pp. 27–30: KYC, beneficiarios efectivos, propósito y vigilancia de actividad.
- Secciones sobre modelos de pesos abiertos: desplazamiento de visibilidad y responsabilidad hacia hosting, adaptación, ejecución y despliegue.

**S2. Publicación secundaria examinada**

URL y captura íntegra: **NO PROPORCIONADAS EN ESTE EXPEDIENTE**.  
El material de trabajo contenía afirmaciones y citas atribuidas al documento. No se afirma que se haya inspeccionado la publicación original completa ni se certifican su autoría, fecha o contexto.

## 7. Próximos pasos y estado técnico

1. Obtener URL y captura de la publicación secundaria para completar la auditoría de su autoría, contexto, integridad y formulación exacta.
2. Cotejar las fuentes subyacentes de los incidentes descritos por Microsoft antes de elevarlos de “reportados por Microsoft” a hechos corroborados independientemente.
3. Preparar el expediente para el contrato DOCUMENTARY-CASE-IMPORT-001: Publication, DocCase, DocClaim, DocSource, DocRelation, DocDiscrepancy, DocLimitation, AuditRun y ResponseDraft.
4. Implementar y probar el adaptador documental antes de afirmar una importación técnica en EPIS-001.

**Estado de implementación:** expediente documental escrito manualmente. Adaptador EPIS pendiente. No se ha emitido DOCUMENTARY_CASE_IMPORTED, CLAIM_VALIDATED ni AUTHORIZATION_GRANTED.

---

**Autor:** Luis Alberto Burciaga Miker  
**Licencia:** no especificada en esta versión.
