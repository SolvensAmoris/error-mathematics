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

## 9. Estado de implementación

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
