# ADDENDUM-001 — Corrección de alcance documental

**Expediente relacionado:** `PUBLICATION_AUDIT_MICROSOFT_AI_SAFETY_CANT_WAIT.md`  
**Versión:** v1.0  
**Fecha de corte:** 2026-12-08  
**Estado:** CORRECCIÓN DOCUMENTAL REGISTRADA / PUBLICACIÓN X PARCIALMENTE INSCRITA / PERMALINK PENDIENTE  
**Autor:** Luis Alberto Burciaga Miker

## 1. Motivo

La versión v1.0 del expediente examinó el PDF institucional de Microsoft y dejó sin identificar la publicación original atribuida a Satya Nadella. Posteriormente se recibió:

- Una captura de pantalla de una publicación en X atribuida visualmente a la cuenta verificada `@satyanadella`.
- La URL del artículo institucional: https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/

La inspección del artículo oficial revela que algunas frases que v1.0 clasificó como no localizadas en el PDF sí aparecen literalmente en el artículo del blog. La diferencia de fuente debe mantenerse explícita.

## 2. Fuentes separadas

### S1 — Artículo institucional de Microsoft

- Título: *AI safety can’t wait — We need bold action now to protect the public*.
- URL: https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/
- Fecha inscrita: 8 de diciembre de 2026.
- Autoría indicada por la página: Brad Smith, President & Vice Chair.
- Estado de inspección: TEXTO DE LA PÁGINA OFICIAL INSPECCIONADO.

### S2 — White paper de Microsoft

- Título: *AI Safety Can’t Wait: A framework for bold action to protect the public*.
- URL: https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/AI-Safety-Cant-Wait.pdf
- Estado de inspección: INSPECCIONADO EN LA AUDITORÍA v1.0.
- Regla: las afirmaciones del artículo web no deben atribuirse automáticamente al PDF. Cada cita requiere localizador propio en el objeto correcto.

### S3 — Publicación en X atribuida a Satya Nadella

- Cuenta visible en la captura: `@satyanadella`, con distintivo de verificación.
- Texto visible: “AI safety can’t wait. That’s why today we’re calling for action on five fronts to help address it”, seguido de cinco frentes.
- Los cinco puntos visibles corresponden al resumen del artículo institucional: límites legales a capacidades peligrosas; regulación y evaluaciones gubernamentales; movilización del ecosistema y conocimiento de clientes por proveedores cloud; resiliencia y respuesta a incidentes; colaboración internacional.
- La captura muestra el comienzo del quinto punto, parcialmente obstruido por la interfaz.
- URL/permalink del post: NO PROPORCIONADO.
- Fecha y hora originales del post: NO VERIFICADAS mediante permalink.
- Integridad del texto completo: PARCIAL; la captura no conserva toda la publicación.
- Estado: INSCRITO COMO CAPTURA PROPORCIONADA; AUTENTICIDAD DE ORIGEN Y METADATOS COMPLETOS PENDIENTES.

La coincidencia textual con el artículo y la identificación visual de la cuenta no sustituyen el permalink ni una captura completa con metadatos.

## 3. Correcciones puntuales a v1.0

| Elemento de v1.0 | Corrección |
|---|---|
| PA-MSA-003: “The AI sector will not save itself” no localizado en el PDF | Mantener el resultado limitado al PDF. La frase sí aparece como encabezado del artículo web oficial, sección “The AI sector will not save itself”. |
| PA-MSA-004: “Self-regulation, while vital, seldom sustains public trust” no localizado en el PDF | Mantener el resultado limitado al PDF. La frase sí aparece en el artículo web oficial, en el apartado sobre evaluaciones gubernamentales y autorregulación. |
| Autoría de Brad Smith no establecida | Precisar: Brad Smith figura como autor del artículo web. No trasladar esta atribución al PDF salvo que el propio PDF la establezca. |
| Publicación secundaria no proporcionada | Se recibió una captura de X atribuida a Satya Nadella. Sigue faltando permalink y captura íntegra. |

Estas correcciones no implican que las frases estén ausentes del PDF en sentido absoluto sin nueva comprobación de su contenido completo; únicamente se establece que fueron verificadas en el artículo web y que la búsqueda anterior se había descrito con un alcance insuficientemente explícito.

## 4. Afirmaciones del artículo web verificadas

La página oficial contiene, entre otras, las siguientes formulaciones:

- “The AI sector will not save itself” como encabezado de sección.
- “Self-regulation, while vital, seldom sustains public trust” dentro del argumento sobre regulación y confianza pública.
- Una propuesta de que el Congreso apruebe legislación integral de seguridad de IA en la primera mitad de 2027.
- Cinco frentes de acción, coincidentes en su estructura con el resumen visible en la captura de X.
- La separación entre la inteligencia de un agente y su autoridad sobre datos, herramientas, credenciales y acciones consecuenciales.
- Controles externos al modelo, permisos explícitos, evidencia verificable y mecanismos de intervención.

**Clasificación:** CORROBORADO COMO CONTENIDO DEL ARTÍCULO OFICIAL. Esto no verifica de manera independiente los incidentes que el artículo reporta ni demuestra la eficacia de las medidas propuestas.

## 5. Relación documental

No fusionar S1, S2 y S3.

Relaciones registrables:

- S3 `SUMMARIZES_AND_LINKS_TO` S1.
- S1 `PRESENTS_FIVE_ACTION_FRONTS_IN` S2, sujeto a cotejo de correspondencia textual completa.
- S1 y S2 son publicaciones distintas de Microsoft, aunque comparten título/tema y fecha.
- El expediente de auditoría es un objeto analítico separado de las tres fuentes.

## 6. Dictamen actualizado

La publicación de X atribuida a Satya Nadella resume cinco frentes que coinciden con los cinco puntos del artículo institucional firmado por Brad Smith. La captura permite inscribir el texto visible y la atribución de cuenta, pero no certificar por sí sola el permalink, la fecha original ni la integridad del post.

Las dos frases antes descritas como no localizadas sí están verificadas en el artículo web oficial. El resultado anterior debe entenderse como limitado al PDF y no como una afirmación sobre todo el material institucional de Microsoft.

La convergencia conceptual con `AGENCY ≠ AUTHORITY` sigue siendo relevante. No constituye adopción ni validación de StarkCore.

## 7. Estado técnico

Este addendum es una corrección documental manual. No se ha ejecutado el adaptador DOCUMENTARY-CASE-IMPORT-001 ni EPIS-001. No se afirma emisión de `DOCUMENTARY_CASE_IMPORTED`, `CLAIM_VALIDATED` ni `AUTHORIZATION_GRANTED`.

**Próximo dato pendiente:** permalink directo del post de X, si se requiere cerrar su procedencia y metadatos.
