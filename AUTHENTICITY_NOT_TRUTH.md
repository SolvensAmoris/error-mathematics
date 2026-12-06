# AUTHENTICITY ≠ TRUTH
**Documento fundacional de restricción epistemológica**  
*StarkCore Labs // Solvens Amoris*

---

## 1. Propósito y alcance

Este documento establece una restricción formal para la auditoría de sistemas, registros y representaciones. Su objetivo es prevenir la inferencia de la verdad de un contenido a partir de la autenticidad del soporte que lo contiene.

**Alcance:** documento conceptual. No describe una implementación técnica existente en los sistemas de StarkCore. Define límites lógicos que cualquier implementación futura deberá respetar.

> Un sistema puede demostrar que algo fue registrado auténticamente sin demostrar que aquello que registra ocurrió realmente.

## 2. REPRESENTATION ≠ STATE — Separación ontológica

Esta regla establece que la representación no es el estado que representa.

- **Pregunta:** ¿El registro es el fenómeno?
- **Implicación:** código, matrices, logs y documentos son representaciones. El fenómeno físico, el evento o la realidad material que describen no son intercambiables con ellas.

La regla no afirma que las representaciones sean inútiles ni que no puedan aportar evidencia. Impide identificarlas con el estado representado.

## 3. AUTHENTICITY ≠ TRUTH — Restricción epistemológica

Esta regla establece que la autenticidad de un registro no garantiza la verdad de sus afirmaciones.

- **Pregunta:** ¿La autenticidad demuestra la verdad del contenido?
- **Implicación:** un documento puede ser auténtico, en el sentido de no ser falsificado y tener una procedencia identificable, y aun así contener afirmaciones falsas, imprecisas o no validadas.

## 4. Diferencias formales

Las reglas operan en niveles distintos y deben evaluarse por separado.

| Regla | Dominio | Pregunta fundamental |
|---|---|---|
| **REPRESENTATION ≠ STATE** | Ontológico | ¿El registro es el fenómeno? |
| **AUTHENTICITY ≠ TRUTH** | Epistemológico | ¿La autenticidad demuestra la verdad del contenido? |

No son sinónimos ni deben fusionarse en una sola condición.

## 5. Caso de referencia: THE MAGIC CRYSTAL

Se utiliza como caso documental el expediente CIA-RDP96-00787R000500330001-2, titulado THE MAGIC CRYSTAL, atribuido a G. Sergeyev.

El caso permite examinar la diferencia entre la autenticidad y procedencia de un documento, por una parte, y la validación de las afirmaciones que contiene, por otra.

La inclusión del documento en este análisis no constituye validación de sus afirmaciones científicas ni implica que la CIA o la Foreign Technology Division las respaldaran.

## 6. Ficha de procedencia y evidencia

### A. Datos inscritos

Datos que, según la transcripción disponible, aparecen explícitamente en el documento. La transcripción debe cotejarse con el facsímil original antes de elevar cada campo a verificado:

- Identificador: CIA-RDP96-00787R000500330001-2.
- Título: THE MAGIC CRYSTAL.
- Autor atribuido: G. Sergeyev.
- Referencia de traducción: FTD-ID(RS)T-2087-78.
- Fuente citada: Nedelya, Nr. 36(964), 4–10 September 1978, p. 12.
- Sello de liberación: Approved For Release 2002/05/17.
- El texto atribuye a Sergeyev afirmaciones sobre el cerebro como “liquid crystal” y otros fenómenos físicos y psicofísicos.

### B. Corroboración externa y pendientes

- La pertenencia del registro a una colección documental de la CIA puede comprobarse en el catálogo institucional.
- La relación de STARGATE con el esfuerzo de la Comunidad de Inteligencia que utilizó remote viewers debe sustentarse con documentación institucional específica.
- La procedencia FTD, la fecha de traducción, la identificación de Marilyn Olaechea y los datos de microficha/requester deben cotejarse directamente con las páginas originales y, cuando corresponda, con registros independientes.
- La presencia de un sello de liberación acredita lo que el sello declara sobre el trámite documental; no acredita las afirmaciones científicas del texto.

**Nota de clasificación:** “inscrito”, “corroborado” y “pendiente de cotejo” son estados diferentes. La transcripción secundaria no sustituye la inspección del facsímil.

### C. Interpretación

- **Validez de las afirmaciones físicas:** no establecida por este documento.
- **Clasificación provisional:** DOCUMENTO AUTÉNTICO / CONTENIDO NO VALIDADO, sujeta a la verificación de procedencia indicada arriba.
- **Conclusión:** la autoridad del archivo acredita la procedencia del registro en el alcance que pueda verificarse; no demuestra la realidad de lo registrado.

No es necesario resolver si Sergeyev tenía razón para auditar rigurosamente qué afirmó el texto y qué evidencia ofrece.

## 7. Consecuencias para sistemas

La autenticación de una representación no autentica automáticamente el estado que esa representación describe.

- **Criptografía:** un hash válido permite comprobar integridad respecto de una referencia concreta; no demuestra veracidad. Una firma válida acredita una relación criptográfica con una clave; por sí sola no demuestra la legitimidad, exactitud o verdad del contenido firmado.
- **Logs:** un log íntegro acredita que ciertos datos se conservaron sin alteración detectable respecto de la referencia; no demuestra por sí solo que el acontecimiento registrado ocurrió.
- **Sensores:** autenticar un sensor acredita una identidad o relación criptográfica; no demuestra la exactitud de la medición, su calibración ni la correspondencia con el estado físico.
- **Archivos:** la autenticidad y procedencia de un documento no validan automáticamente sus afirmaciones.
- **Agentes de IA:** un token o credencial criptográficamente válido no demuestra por sí solo que una acción esté autorizada, que una inferencia sea verdadera o que el agente tenga permiso para ejecutarla. La autenticación, la autorización, la ejecución y la validación del resultado deben permanecer separadas.

Estas consecuencias son restricciones de razonamiento y requisitos para diseños futuros; no constituyen afirmaciones de que los sistemas existentes ya las implementen.

## 8. Criterios de evaluación

Durante una auditoría, preguntar:

1. ¿Se está asumiendo que un evento ocurrió únicamente porque el log está firmado?
2. ¿Se está asumiendo que una medición es correcta únicamente porque el sensor tiene un certificado válido?
3. ¿Se está asumiendo que una afirmación es verdadera únicamente porque aparece en un documento auténtico, desclasificado o publicado con un DOI?
4. ¿Se está confundiendo autenticación con autorización para ejecutar una acción?
5. ¿Se está tratando una representación íntegra como si fuera el propio estado representado?

Una respuesta afirmativa identifica una inferencia que requiere evidencia adicional. En los casos 1–3, puede constituir una violación de AUTHENTICITY ≠ TRUTH; en el caso 5, de REPRESENTATION ≠ STATE. El caso 4 exige además revisar la separación entre autenticación y autorización.

## 9. Correspondencia técnica externa: identidad, autorización y ejecución

Esta sección registra literatura técnica relacionada con la separación entre autenticación, autorización y capacidad de producir efectos. Su función es establecer correspondencias externas y límites de evidencia. No constituye una validación integral de StarkCore ni demuestra que sus principios estén implementados.

### 9.1. Fuente principal: Delegation Without Trust

**Referencia:** Panduranga Sai Varma Dantuluri y Jyotirmoy Sundi, *Delegation Without Trust: An Empirical Gap Analysis of Identity, Authorization, and Runtime Governance in Multi-Agent LLM Systems*, arXiv:2609.00267, enviado el 31 de agosto de 2026.  
https://arxiv.org/abs/2609.00267

**Contenido inscrito:** el trabajo formula un modelo de amenazas con cuatro adversarios: confused deputy, robo y replay de tokens, escalada de privilegios mediante prompt injection y subagentes comprometidos. Deriva ocho requisitos de seguridad y examina LangGraph, CrewAI, AutoGen y el modelo de autorización de MCP.

**Resultados reportados por los autores:** el broker de autorización evaluado bloqueó las cuatro amenazas del modelo; resistió once ataques dirigidos; aceptó cero de 200,000 tokens falsificados; y limitó las acciones alcanzables por un subagente comprometido a una media de 1.5, frente a 8,100 bajo delegación mediante bearer token, en 2,000 escenarios aleatorizados.

**Alcance real de la evidencia:** los resultados corresponden a una implementación de referencia separada, un entorno de prueba y un modelo abstracto de acciones. El broker no fue integrado de extremo a extremo en los cuatro frameworks ni evaluado con un modelo activo. Los resultados son evidencia experimental reportada y descrita, pero no una prueba universal de seguridad ni una replicación independiente. El propio trabajo reconoce supuestos sobre la infraestructura de broker y las identidades de workload.

**Conflicto de interés:** los autores están vinculados a VotalAI y el artículo indica que los principios también se realizan en el producto LLM Shield de esa empresa. Esta relación comercial debe declararse al valorar el trabajo. No invalida por sí misma el diseño experimental; sí impide describirlo como validación independiente.

**Correspondencia con StarkCore:** el estudio ofrece respaldo técnico directo a la necesidad de separar identidad, delegación y autorización aplicada fuera del modelo. No demuestra la equivalencia entre autenticidad y verdad. Su correspondencia con AUTHENTICITY ≠ TRUTH es indirecta: una credencial auténtica no basta para establecer que una acción esté autorizada ni que su ejecución sea legítima.

### 9.2. Fuente conceptual: Computation Is Not Authority

**Referencia:** Sangam Das, *Computation Is Not Authority: Hardware-Enforced Execution-Finality for Agentic AI, MCP Tool Calls, and Industrial Agents*, Internet-Draft draft-das-hardware-enforced-execution-finality-02, 9 de septiembre de 2026.  
https://datatracker.ietf.org/doc/html/draft-das-hardware-enforced-execution-finality-02

El borrador distingue autenticación, pertenencia a un sandbox, allowlisting de conectores, permisos de sesión y aprobación del modelo de la autoridad para producir una consecuencia concreta. Propone mantener una acción candidata en estado no efectivo hasta que una autoridad acotada sea verificada en el límite de ejecución.

**Clasificación:** propuesta arquitectónica normativa, no estándar aprobado ni evidencia empírica independiente. El propio Datatracker declara que es un Internet-Draft individual, no respaldado por el IETF y sin estatus formal en su proceso de estándares. El documento describe una implementación de referencia y pruebas; esas afirmaciones deben atribuirse a sus autores y no confundirse con certificación de hardware ni con adopción normativa.

**Correspondencia con StarkCore:** alta en el plano conceptual, especialmente con DETECT ≠ VERIFY ≠ AUTHORIZE ≠ EXECUTE y VALID ≠ AUTHORIZED. No es una fuente de corroboración experimental de AUTHENTICITY ≠ TRUTH.

### 9.3. Fuente empírica complementaria: MCP-Secure

**Referencia:** *MCP-Secure: A Runtime Access Control Layer for Privilege-Aware LLM Agent Tooling*, IEEE Open Journal of the Computer Society, vol. 7, pp. 504–513, publicado el 12 de febrero de 2026. DOI: 10.1109/OJCS.2026.3664314.  
https://doi.org/10.1109/OJCS.2026.3664314

El artículo describe una capa de mediación en tiempo de ejecución con acceso acotado, valores predeterminados de solo lectura y elevación de privilegios sujeta a aprobación. Reporta una evaluación de 1,080 ejecuciones en tareas de gestión de repositorios, varios modelos y simulaciones adversariales.

**Clasificación:** evidencia experimental reportada para controles de acceso en MCP dentro del entorno evaluado. No prueba por sí sola la seguridad de MCP en general ni la tesis completa de StarkCore.

### 9.4. Fuentes periféricas y exclusiones

Otros trabajos sobre guardrails multiagente y taxonomías de riesgos MCP pueden aportar contexto. No se incorporan aquí cifras de AgentShield ni conclusiones del SoK de 2025 como evidencia de apoyo: sus registros, métodos y límites requieren cotejo primario específico antes de asignarles una clasificación.

### 9.5. Veredicto de correspondencia

| Proposición | Clasificación |
|---|---|
| Identidad y autorización son propiedades distintas | CORRESPONDENCIA TÉCNICA RESPALDADA |
| La mediación externa al modelo puede limitar acciones delegadas en el entorno probado | RESULTADO EXPERIMENTAL REPORTADO |
| Las métricas de Delegation Without Trust tienen replicación independiente | NO ESTABLECIDO |
| El Internet-Draft es un estándar aprobado por IETF | NO. ES UN BORRADOR INDIVIDUAL |
| La literatura demuestra AUTHENTICITY ≠ TRUTH | NO DIRECTAMENTE |
| La literatura demuestra REPRESENTATION ≠ STATE | NO. LA CORRESPONDENCIA ES INDIRECTA |
| StarkCore implementa estos controles | NO. CONCEPTUAL / NOT IMPLEMENTED |

**Conclusión:** la literatura examinada muestra que la separación entre identidad, autorización y ejecución corresponde a un problema de seguridad concreto y susceptible de evaluación adversarial. No valida la arquitectura completa de StarkCore, no demuestra sus componentes y no convierte una restricción epistemológica en un mecanismo de autorización. La relación debe conservarse como correspondencia técnica externa, no como prueba de equivalencia.

---

## 10. Estado de implementación

**ESTADO:** CONCEPTUAL / NOT IMPLEMENTED

- Este documento no afirma que C4-002, ATANOR Ω u otro componente de StarkCore implemente automáticamente estas distinciones.
- Establece límites, definiciones y preguntas de auditoría antes de cualquier desarrollo técnico.
- La incorporación a HUDs, interfaces o sistemas ejecutables requiere un diseño arquitectónico posterior y evidencia de implementación verificable.

---

**Principios rectores**

- REPRESENTATION ≠ STATE
- AUTHENTICITY ≠ TRUTH

> La autenticación de una representación no autentica automáticamente el estado que esa representación describe.
>
> La autoridad del archivo acredita la procedencia del registro, no la realidad de lo registrado.
