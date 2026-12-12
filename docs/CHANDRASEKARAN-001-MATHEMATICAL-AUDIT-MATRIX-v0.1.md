# CHANDRASEKARAN-001 | Matriz de auditoría matemática v0.1

**Objeto:** Venkatesa Chandrasekaran, *An algebraic quantization of gravity from the null cone*, arXiv:2611.34924v4.  
**Versión de fuente examinada:** v4, 9 de diciembre de 2026.  
**Fuente primaria:** https://arxiv.org/abs/2611.34924  
**PDF:** https://arxiv.org/pdf/2611.34924v4  
**Estado del expediente:** MATRIZ INICIAL / AUDITORÍA MATEMÁTICA EN CURSO.  
**Estado de la conclusión:** PARCIAL. No se ha establecido una refutación algebraica directa de la prueba de ciclos; tampoco se considera demostrada la conclusión fuerte de finitud dimensional en toda la generalidad sugerida.

> Esta matriz registra obligaciones matemáticas y el estado provisional de su comprobación. No sustituye la fuente primaria ni presenta como verificación independiente completa lo que todavía requiere reconstrucción línea por línea.

## 1. Regla de lectura

La auditoría separa cinco preguntas que no deben colapsarse:

1. **Fidelidad documental:** ¿la ecuación, definición o afirmación está transcrita correctamente desde la versión identificada?
2. **Validez algebraica:** ¿la transformación se sigue de las expresiones y definiciones anteriores?
3. **Validez analítica:** ¿convergencia, dominios, continuidad, positividad, límites y operaciones con operadores están justificados?
4. **Dominio de validez:** ¿el resultado es exacto, perturbativo, a un loop, linealizado o condicionado por hipótesis adicionales?
5. **Alcance inferencial:** ¿la conclusión final es exactamente la que las premisas permiten afirmar?

**Regla:** una identidad algebraica correcta bajo hipótesis no demuestra que las hipótesis estén satisfechas en el régimen requerido.

## 2. Estados controlados

- **VERIFICADO:** el paso concreto ha sido comprobado dentro del alcance indicado.
- **PARCIAL:** existe soporte, pero falta una condición, reconstrucción o extensión relevante.
- **HIPÓTESIS:** interpretación plausible aún no demostrada.
- **PENDIENTE:** no hay comprobación suficiente.
- **NO DEMOSTRADO:** la fuente o el expediente no aporta la obligación probatoria necesaria. No equivale automáticamente a falso.

Los estados se asignan a afirmaciones atómicas, no al artículo completo.

## 3. Matriz principal

| ID | Afirmación / obligación | Localización | Qué debe probarse | Estado inicial | Hallazgo y límite |
|---|---|---|---|---|---|
| CHM-001 | La construcción del reloj está bien definida como forma cuadrática cerrada y produce los operadores requeridos. | §5.1; Apéndice C.2 | Dominio, cerrabilidad/cierre, correspondencia entre forma y operador, y compatibilidad con las operaciones posteriores. | PARCIAL | La construcción se apoya en una forma cuadrática y en C.2. La existencia formal de la construcción no elimina la necesidad de controlar dominios de operadores no acotados en cada paso usado después. |
| CHM-002 | El estado diamante satisface las propiedades que el argumento posterior le atribuye. | §5.2; nota 23 | Reconstruir la aproximación, identificar qué propiedades son exactas y cuáles sobreviven al límite; justificar el tratamiento de operadores no conmutativos. | PARCIAL | La construcción usa aproximantes. La nota 23 reconoce un componente heurístico para operadores no conmutativos; no debe elevarse esa parte a demostración exacta sin una justificación adicional. |
| CHM-003 | El conteo de gravitones proporciona la cota de crecimiento utilizada para restringir la dimensión. | §5.3 | Derivar la cota, comprobar sus variables y constantes relevantes, y fijar el régimen físico/matemático al que aplica. | PARCIAL | La cota reportada es del tipo \(\log d(s)\lesssim 1+(sQ_*)^{3/4}\). Su derivación se presenta en el marco linealizado y a un loop. No se extiende automáticamente a una teoría no perturbativa exacta. |
| CHM-004 | La contradicción basada en ciclos se sigue de la identidad algebraica central. | §5.4, especialmente (5.47) | Reconstruir la sustitución de definiciones, signos, sumas y pasos de límite; verificar qué premisas analíticas se usan. | PARCIAL | La estructura algebraica de la contradicción funciona condicionalmente si se dispone de la positividad requerida. El punto crítico no es una refutación algebraica directa, sino la justificación del paso de positividad en el régimen afirmado. |
| CHM-005 | El término positivo que alimenta (5.47) permanece positivo en el régimen necesario para la conclusión. | §5.4, (5.47), en relación con §5.3 y Apéndice D | Demostrar positividad para la cantidad exacta relevante o controlar explícitamente el resto de órdenes superiores frente al término positivo retenido. | PARCIAL / PUNTO CRÍTICO | El soporte examinado es perturbativo / a un loop. No se ha identificado una cota explícita suficiente de órdenes superiores que permita transferir esa positividad a la amplitud exacta no perturbativa. La conclusión fuerte queda condicionada mientras falte esa cota. |
| CHM-006 | La uniformidad sobre una unión finita de ciclos permite aplicar el argumento a la familia considerada. | Apéndice D.24–D.25 | Verificar la uniformidad de las cotas y que la familia de ciclos cubierta sea efectivamente finita y corresponda al uso en §5.4. | PARCIAL | El apéndice formula control uniforme para una unión finita de ciclos. La conclusión es válida dentro de ese alcance; no debe generalizarse a familias infinitas ni a otros límites sin prueba. |
| CHM-007 | La cantidad \(C_b\) está controlada en el paso que requiere la prueba. | Apéndice D.2 | Identificar la definición de \(C_b\), el bound utilizado y el régimen en que se obtiene. | PARCIAL | El control localizado es perturbativo. Debe conservarse la etiqueta de régimen y no confundirse con una cota exacta no perturbativa. |
| CHM-008 | La reorganización de la serie usada en el argumento está justificada por convergencia absoluta. | §4, ecuación (4.53) | Comprobar la condición de convergencia absoluta que autoriza la reordenación concreta. | VERIFICADO (alcance local) | La convergencia absoluta indicada en (4.53) sí respalda la reordenación examinada. Esta ruta no se registra como objeción abierta. La verificación local no valida por sí sola otros pasos analíticos del artículo. |
| CHM-009 | La finitud de traza invocada en el apéndice está establecida en el régimen declarado. | Apéndice D.3 | Reconstruir el argumento de traza, sus supuestos y el orden perturbativo. Distinguir \(C_D\) de \(C_b\). | PARCIAL | La finitud se establece en el tratamiento a un loop. \(C_D\) y \(C_b\) son cantidades distintas y no deben intercambiarse ni compartir cotas por analogía. |
| CHM-010 | La extensión pura \(\omega\) del §4.5 tiene la unicidad o equivalencia que la interpretación posterior requiere. | §4.5 | Precisar la clase de extensiones, el criterio de equivalencia y demostrar unicidad o la propiedad efectivamente invocada. | PENDIENTE | No se ha establecido que la extensión pura sea única o equivalente en el sentido fuerte requerido. La afirmación debe permanecer delimitada hasta reconstruir el argumento. |

## 4. Hallazgo central provisional

La auditoría no ha encontrado, en la reconstrucción preliminar, una contradicción algebraica directa en la prueba de ciclos de §5.4. La forma condicional del argumento puede operar si se concede la positividad que alimenta (5.47).

La dificultad sustantiva es de alcance analítico: el soporte de positividad y de los controles auxiliares se presenta en un marco perturbativo / a un loop, mientras que la conclusión fuerte requiere que el paso decisivo esté justificado en el régimen exacto al que se extiende la afirmación. En el material examinado no se ha localizado una cota explícita suficiente de órdenes superiores que cierre esa brecha.

**Conclusión provisional:** resultado condicional / soporte parcial. No equivale a demostrar que el teorema sea falso. Tampoco autoriza a presentar la conclusión fuerte como establecida sin la obligación analítica pendiente.

## 5. Controles negativos: objeciones que no deben formularse

| ID | Objeción descartada o no sustentada | Motivo |
|---|---|---|
| CHN-001 | “La prueba falla porque la serie se reordena sin justificación.” | La convergencia absoluta de (4.53) sí respalda la reordenación examinada. |
| CHN-002 | “La contradicción de ciclos tiene un error algebraico evidente.” | La revisión preliminar no identificó una refutación algebraica directa de (5.47). El problema identificado está en la justificación/alcance de la positividad requerida. |
| CHN-003 | “La finitud de traza y el bound de \(C_b\) son el mismo argumento.” | El expediente distingue \(C_D\) de \(C_b\); deben auditarse por separado. |

Los controles negativos se conservan para evitar repetir objeciones ya examinadas y para impedir que una limitación real se sustituya por una crítica más fácil pero incorrecta.

## 6. Protocolo de ampliación de la matriz

Cada fila nueva o modificada debe incluir:

- **Claim ID:** identificador estable de la afirmación atómica.
- **Fuente:** versión, sección, ecuación, lema o página exacta.
- **Dependencias:** definiciones, hipótesis y resultados previos utilizados.
- **Obligación matemática:** qué debe probarse para aceptar la afirmación.
- **Reconstrucción:** derivación independiente o cálculo reproducible.
- **Régimen:** exacto, perturbativo, un-loop, linealizado, límite, aproximación o hipótesis.
- **Resultado:** VERIFICADO, PARCIAL, HIPÓTESIS, PENDIENTE o NO DEMOSTRADO.
- **Consecuencia:** qué conclusión queda habilitada o bloqueada por el estado actual.
- **Control negativo:** objeciones examinadas y descartadas, con motivo.

No se cambia una fila a VERIFICADO por mera consistencia narrativa, por autoridad del autor ni porque el resultado aparezca publicado.

## 7. Próximas obligaciones de auditoría

1. Reconstruir línea por línea la derivación que conduce a (5.47), con un registro explícito de cada sustitución y cada hipótesis.
2. Aislar el término positivo y escribir la descomposición entre contribución retenida y resto de órdenes superiores.
3. Determinar qué cota cuantitativa sería suficiente para preservar el signo requerido.
4. Comprobar si el artículo demuestra esa cota, si solo la asume, o si no la formula.
5. Revisar por separado los dominios de operadores y el paso de aproximantes del §5.2.
6. Precisar qué versión de finitud dimensional se sigue si la positividad solo está demostrada en el régimen perturbativo.

## 8. Historial de cambios

- **v0.1:** matriz inicial construida a partir de la revisión matemática preliminar de arXiv:2611.34924v4. Registra diez obligaciones, un hallazgo crítico, tres controles negativos y las tareas de reconstrucción pendientes. No afirma auditoría independiente completa ni cierre del resultado.
