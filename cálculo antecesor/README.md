# Cálculo antecesor

**Estado:** DISEÑO PILOTO ESPECIFICADO / NO EJECUTADO / NO VALIDADO  
**Rama:** `research/calculo-antecesor`  
**Base:** `main` en `64f32808683305aa2342411f810a71ec04d01252`

## Propósito

Investigar la relación entre la concentración del control sobre infraestructura crítica de inteligencia artificial —cómputo, energía, conectividad y plataformas de coordinación—, la dependencia de las organizaciones que despliegan agentes de IA y sus efectos sobre la distribución del poder económico.

## Pregunta de investigación

**¿En qué condiciones la dependencia de proveedores de infraestructura de IA reduce la capacidad efectiva de una organización para cambiar de proveedor, negociar sus condiciones o mantener sus operaciones?**

Pregunta conceptual asociada:

**¿Cuándo la elección formal de un proveedor deja de equivaler a autonomía tecnológica porque los costos de salida, la falta de sustitutos o la interrupción operativa vuelven inviable cambiarlo?**

## Fundamento teórico inicial

- **Oliver E. Williamson:** especificidad de activos y costos de transacción.
- **Jeffrey Pfeffer y Gerald Salancik:** dependencia de recursos.
- **Richard M. Emerson:** relaciones de poder-dependencia.
- **Albert O. Hirschman:** salida, voz y lealtad.

Estas teorías se aplicarán al fenómeno contemporáneo de infraestructura de IA. No se atribuirán a sus autores predicciones sobre agentes de IA que no formularon.

## Distinciones de trabajo

- Dependencia tecnológica ≠ eficiencia.
- Elección formal ≠ autonomía tecnológica efectiva.
- Concentración ≠ poder demostrado.
- Correlación ≠ causalidad.
- Disponibilidad nominal de alternativas ≠ sustituibilidad operativa.

## Dimensiones empíricas candidatas

Concentración por capa, sustituibilidad, acoplamiento técnico, costo y tiempo de salida, continuidad operativa y capacidad de negociación. La operacionalización deberá distinguir indicadores de dependencia de indicadores de autonomía, evitando medir ambos con las mismas variables.

## Reglas metodológicas

1. No presuponer que existe concentración estructural: investigar si ocurre, dónde y mediante qué mecanismos.
2. Delimitar sector, periodo, organizaciones y proveedores antes de formular conclusiones.
3. Comparar cargas de trabajo equivalentes con criterios de calidad comunes cuando se mida eficiencia.
4. Separar evidencia documental, medición técnica, entrevistas e inferencias.
5. Registrar datos faltantes, resultados negativos, limitaciones y explicaciones alternativas.
6. No construir un índice compuesto sin justificar pesos, escalas y sensibilidad.
7. No redactar el artículo de Substack hasta contar con resultados verificables y límites explícitos.

## Relación con el repositorio

Este expediente reutilizará, cuando corresponda, los principios metodológicos de `ERROR_THEORY.md`, `PRINCIPLES.md`, `MATHEMATICAL_MODEL/` y los registros experimentales existentes. No asumirá que las matrices o implementaciones de otras líneas son directamente transferibles: cada reutilización deberá justificarse y documentarse.

## Artefactos del piloto

- `PROTOCOLO_PILOTO_v0.1.md`: elegibilidad, muestreo, unidades, tarea comparable, portabilidad y reglas de evidencia.
- `FICHAS_INDICADORES_v0.1.md`: diez fichas con unidad, denominador, periodo, fuente, cálculo y aceptación.
- `FICHA_ELEGIBILIDAD_v0.1.md`: versión inicial de cribado, sustituida para nuevas aplicaciones por v0.2.
- `FICHA_ELEGIBILIDAD_v0.2.md`: lista Sí/No/No se sabe, evidencia mínima y dictamen separado para comparación de portabilidad o estudio descriptivo.
- `FICHA_ELEGIBILIDAD_v0.3.md`: ficha revisada; exige equivalencia acreditada, separa constancia y registro de diferencias, y distingue capacidad de registro de resultados obtenidos.
- `REGISTRO_ORG-000_CASO_CERO.md`: registro interno de StarkCore Labs como caso de depuración, sin independencia ni resultados de portabilidad.
- `GUION_ENTREVISTA_EVIDENCIA_v0.1.md`: entrevista, solicitud mínima de evidencia y consentimiento por actividad.
- `FICHA_TAREA_PORTABILIDAD_v0.1.md`: registro de línea base, migración, costos, tiempos y comparabilidad.
- `TAREA_REFERENCIA_PORTABILIDAD_v0.1/`: fixture sintético de corrección de código, con implementación inicial defectuosa y pruebas de aceptación.
- `CYBERIDEAS_CYBERAGENTE_SOURCE_REGISTER_v0.1.md`: registro de la ficha técnica pública de CyberAgente Enterprise; las afirmaciones del proveedor se separan de la implementación y verificación. El PDF se consultó en su URL pública, pero su binario y SHA-256 no quedaron archivados en esta versión.
- `CYB-TECHNICAL-VERIFICATION-PLAN_v0.1.md`: plan de pruebas autorizadas para HMAC, anti-replay concurrente, RLS, segmentación de red, aprobación humana/TOCTOU y dos comprobaciones complementarias.

## Estado actual

- [x] Repositorio inspeccionado.
- [x] Rama de investigación creada desde `main`.
- [x] Carpeta inicial registrada mediante este README.
- [ ] Inventario de matrices e implementaciones reutilizables.
- [x] Delimitación piloto: desarrollo de software con agentes de IA; ventana de elegibilidad de seis meses.
- [x] Unidad primaria: relación organización–proveedor–capa–carga de trabajo crítica; organización como unidad de muestreo.
- [x] Diseño inicial de variables e indicadores.
- [x] Protocolo exploratorio de muestreo, comparación y portabilidad (v0.1-draft).
- [x] Fichas de medición para diez indicadores (v0.1-draft).
- [x] Ficha de elegibilidad v0.2.
- [x] Ficha de elegibilidad v0.3 y registro del caso cero ORG-000.
- [x] Registro documental inicial de afirmaciones públicas de CyberAgente Enterprise y plan técnico de verificación (no ejecutado).
- [ ] Reclutamiento, ejecución, análisis y verificación.
- [ ] Artículo de Substack (posterior a resultados verificables).

**No hay resultados empíricos ni conclusiones demostradas en esta etapa.**
