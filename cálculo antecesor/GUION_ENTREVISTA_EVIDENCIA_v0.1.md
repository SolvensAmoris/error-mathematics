# Guion de entrevista y solicitud de evidencia — CÁLCULO-ANTECESOR-001

**Versión:** 0.1-draft | **Estado:** instrumento de campo, no aplicado.

## 1. Apertura y autorización
Explicar objetivo exploratorio, alcance, duración, uso de datos, anonimización, posibilidad de omitir preguntas y retiro. Solicitar autorización separada para: (a) entrevista, (b) revisión documental, (c) observación/prueba técnica y (d) publicación de datos anonimizados. No asumir que una autorización implica las demás.

## 2. Perfil del participante
1. ¿Cuál es su función respecto del diseño, compra, operación o supervisión del agente?
2. ¿Qué partes conoce directamente y cuáles conoce por terceros?
3. ¿Desde cuándo participa en el sistema?

## 3. Uso y carga crítica
4. ¿Qué tarea de desarrollo realiza el agente y qué resultado produce?
5. ¿Está en producción, uso interno regular, piloto o demostración?
6. ¿Qué volumen/frecuencia y qué periodo pueden documentarse?
7. ¿Qué ocurre si el agente no está disponible durante un día laboral?

## 4. Arquitectura y proveedores (por capa)
8. ¿Qué proveedor/modelo/API se utiliza?
9. ¿Qué plataforma coordina agentes, herramientas, memoria, permisos y observabilidad?
10. ¿Qué nube o infraestructura interviene y qué costos pueden atribuirse sin estimación arbitraria?
11. ¿Qué componentes son propietarios, abiertos o desarrollados internamente?
12. ¿Qué interfaces, formatos, estado, herramientas o políticas dependen de un proveedor específico?

## 5. Alternativas y sustituibilidad
13. ¿Qué alternativas se consideraron y cuáles se probaron realmente?
14. ¿Qué requisitos mínimos debía cumplir cada alternativa?
15. ¿Qué alternativa superó pruebas funcionales, seguridad, capacidad, cumplimiento, costo y plazo?
16. ¿Qué opciones se descartaron y por qué? Diferenciar prueba fallida, falta de capacidad, precio, contrato y ausencia de evaluación.

## 6. Costos, salida y continuidad
17. ¿Qué costos y horas serían necesarios para migrar una carga concreta?
18. ¿Se ha hecho una migración o prueba de portabilidad? ¿Qué cambió y cuánto tardó?
19. ¿Existen compromisos mínimos, penalizaciones, límites de exportación o condiciones de terminación?
20. ¿Se ha producido un cambio de precio, acceso, cuota o condición? ¿Cómo respondió la organización?
21. ¿Existe failover o alternativa de continuidad y cuándo se probó por última vez?

## 7. Solicitud mínima de evidencia
Solicitar solo si existe autorización y acceso legítimo:
- diagrama de arquitectura redactado/anonimizado;
- inventario de proveedores por capa;
- métricas agregadas de uso con periodo y denominador;
- facturas o costos agregados, con datos sensibles ocultos;
- cláusulas contractuales pertinentes, extractos autorizados;
- bitácora de migración o incidente;
- configuración no secreta y versiones de interfaces;
- resultados de pruebas de aceptación.

**No solicitar:** credenciales, tokens, claves, datos personales de clientes, código propietario no necesario, prompts confidenciales, secretos comerciales completos ni contratos íntegros si bastan extractos autorizados.

## 8. Registro de cada respuesta
Para cada respuesta, anotar:
- pregunta;
- resumen fiel, sin interpretación;
- categoría: MEDIDO / DOCUMENTADO / DECLARADO / NO DISPONIBLE / NO APLICABLE;
- fuente/localizador y fecha;
- corroboración: CORROBORADO / PARCIAL / NO CORROBORADO;
- limitación y posible sesgo;
- permiso de uso/cita.

## 9. Cierre
Confirmar qué evidencia puede compartirse, quién autoriza su entrega, canal seguro, fecha de seguimiento y condiciones de anonimización. Agradecer sin sugerir que la participación garantiza inclusión.

**Regla:** una entrevista no convierte por sí sola una afirmación en dato medido. Las percepciones sobre costo, poder o portabilidad permanecen DECLARADAS hasta corroboración.