# CYB-TECHNICAL-VERIFICATION-PLAN v0.1

**ID:** CYB-TP-001  
**Objeto:** CyberAgente Enterprise, afirmaciones técnicas publicadas por Cyberideas  
**Fuente primaria:** [CYB-SRC-001](CYBERIDEAS_CYBERAGENTE_SOURCE_REGISTER_v0.1.md)  
**Fecha de corte documental:** 2026-12-16  
**Estado:** PLAN ESPECIFICADO / NO EJECUTADO / NO AUTORIZADO  
**Entorno:** exclusivamente instancia de prueba proporcionada o autorizada expresamente por el titular.

## 1. Propósito y límites

Determinar si las propiedades de seguridad descritas en la ficha técnica se encuentran implementadas y resisten pruebas controladas. Este documento no afirma que exista una vulnerabilidad ni que las funciones estén implementadas.

No se permite probar dominios, IP, cuentas, infraestructura, clientes o instalaciones de terceros sin autorización explícita y alcance escrito. No realizar pruebas destructivas, extracción de datos reales ni acceso a secretos de producción.

## 2. Resultados y reglas comunes

Cada prueba tendrá uno de estos resultados:

- **PASS:** criterio de aceptación satisfecho y evidencia reproducible conservada.
- **FAIL:** observación reproducible contradice el criterio de aceptación dentro del alcance autorizado.
- **UNKNOWN:** no se obtuvo evidencia suficiente, la prueba no pudo ejecutarse o el entorno no permite concluir.
- **NOT APPLICABLE:** el componente no existe en el alcance evaluado, con justificación documentada.

Un resultado PASS se limita a la configuración, versión, alcance y fecha probados. No equivale a certificación general.

Registrar antes de cada ejecución: autorización, alcance, versión/build, configuración, topología, roles, precondiciones, reloj, datos sintéticos, operador, comandos/casos, logs íntegros, hashes de evidencias, desviaciones y limpieza.

## 3. Pruebas

### T-01 — Tokens HMAC y autorización de ejecución

**Afirmación fuente:** tokens de un solo uso descritos como firmados con HMAC SHA-256, efímeros (CYB-SRC-001 SRC-01 y SRC-02).

**Precondiciones**
- Entorno de prueba autorizado y herramienta inocua.
- Acceso documentado a la configuración del emisor y verificador, sin revelar secretos.
- Token sintético vinculado a una acción de prueba.

**Procedimiento**
1. Obtener un token válido mediante el flujo normal.
2. Verificar que la validación rechaza tokens alterados, malformados, expirados y con MAC incorrecto.
3. Comprobar que la autorización está vinculada al sujeto, acción, recurso y parámetros previstos; registrar qué campos realmente están vinculados.
4. Comprobar que el secreto no aparece en logs, respuestas ni artefactos accesibles al usuario no autorizado.
5. Revisar ciclo de vida, almacenamiento, rotación y revocación del secreto, sin extraerlo.

**PASS**
- MAC validado con HMAC-SHA-256 según una construcción documentada.
- Alteración, expiración y contexto no autorizado producen rechazo sin ejecutar la acción.
- Custodia y ciclo de vida de claves documentados y controlados.

**FAIL**
- Token inválido, alterado, expirado o fuera de contexto habilita la acción; o el secreto queda expuesto a un rol no autorizado.

**UNKNOWN**
- No se puede inspeccionar el verificador, el contexto de autorización o la custodia de claves.

### T-02 — Consumo anti-replay atómico bajo concurrencia

**Afirmación fuente:** CapabilityToken con TTL de 300 s y transición atómica ACTIVE → CONSUMED en una sola transacción (SRC-05).

**Precondiciones**
- Token sintético válido, herramienta de prueba con efecto observable e idempotencia desactivada para detectar dobles ejecuciones.
- Acceso a logs y estado persistente del nonce/token.
- Capacidad de sincronizar dos o más solicitudes concurrentes.

**Procedimiento**
1. Emitir un único token ACTIVE.
2. Preparar N solicitudes idénticas con ese mismo token.
3. Liberarlas simultáneamente mediante una barrera de sincronización.
4. Repetir con distintos niveles de concurrencia y suficientes iteraciones predefinidas.
5. Inspeccionar transacción, restricción de unicidad o mecanismo equivalente (por ejemplo, compare-and-swap/actualización condicional).
6. Confirmar el número de efectos reales, no solo respuestas HTTP.
7. Repetir con token ya CONSUMED y con token expirado.

**PASS**
- Para cada token, como máximo una solicitud logra consumirlo y producir el efecto.
- La transición ACTIVE → CONSUMED y la reserva/consumo que impide duplicados son atómicas respecto a las solicitudes competidoras.
- Reintentos, fallos intermedios y expiración no permiten una segunda ejecución.

**FAIL**
- Dos o más solicitudes con el mismo token producen efectos; o existe una ventana reproducible entre verificar y marcar como consumido.

**UNKNOWN**
- No se puede observar el efecto, el estado persistente o la concurrencia efectiva. Una respuesta de rechazo aislada no demuestra atomicidad.

### T-03 — Aislamiento multi-tenant mediante PostgreSQL RLS

**Afirmación fuente:** PostgreSQL 16 con Row-Level Security forzado y aislamiento por cliente (SRC-03).

**Precondiciones**
- Base de datos de prueba con tenants y filas sintéticas A/B.
- Matriz de roles, propietarios, privilegios y políticas aprobada.
- Acceso de lectura a configuración y logs de base de datos.

**Procedimiento**
1. Inspeccionar tablas, políticas RLS, FORCE ROW LEVEL SECURITY, propietarios, roles superusuario y atributos BYPASSRLS.
2. Como rol ordinario del tenant A, intentar SELECT, INSERT, UPDATE y DELETE sobre filas de A y B.
3. Repetir con contexto de tenant ausente, inválido y manipulado.
4. Probar funciones, vistas, procedimientos, conexiones reutilizadas y pool de conexiones que puedan cambiar contexto.
5. Evaluar por separado roles privilegiados y rutas administrativas; no tratarlos como equivalentes a un rol de aplicación.
6. Verificar que el contexto del tenant no pueda falsificarse desde una entrada controlada por el usuario.

**PASS**
- Las operaciones de rol ordinario quedan limitadas al tenant autorizado en todas las rutas incluidas en el alcance.
- Roles privilegiados y excepciones están identificados, restringidos, auditados y excluidos de rutas de aplicación ordinaria.
- Contexto de tenant no confiable no permite acceso cruzado.

**FAIL**
- Una ruta accesible al rol ordinario permite leer o modificar datos de otro tenant sin autorización.

**UNKNOWN**
- No se dispone de matriz de roles, políticas, configuración efectiva o rutas de acceso suficientes.

**Nota:** RLS no es garantía absoluta por sí sola. Evaluar expresamente propietarios de tabla, superusuarios y BYPASSRLS.

### T-04 — Segmentación de red y alcance de la afirmación Zero-Trust

**Afirmación fuente:** tres redes Docker segmentadas denominadas edge, application y data; la ficha las presenta como «Arquitectura de Red Zero-Trust» (SRC-04).

**Precondiciones**
- Topología y configuración de prueba autorizadas.
- Inventario de servicios, puertos, redes, rutas y flujos esperados.
- Contenedores de prueba sin datos sensibles.

**Procedimiento**
1. Inspeccionar redes, drivers, subredes, aliases, puertos publicados, reglas de firewall y rutas.
2. Desde cada zona, probar únicamente conexiones sintéticas no autorizadas hacia servicios de otras zonas.
3. Verificar que la base de datos no sea accesible desde interfaces externas ni desde servicios que no requieran ese acceso.
4. Inspeccionar privilegios de contenedores, secretos, identidades de servicio y controles de acceso entre servicios.
5. Documentar autenticación, autorización y verificación por solicitud/servicio, no solo pertenencia a una red.

**PASS**
- Flujos permitidos están explícitamente justificados; los no autorizados quedan bloqueados.
- No existe exposición externa no prevista de la base de datos.
- La afirmación Zero-Trust se limita a controles demostrados de identidad, autorización, mínimo privilegio y verificación de comunicaciones dentro del alcance.

**FAIL**
- Se reproduce un flujo no autorizado o una exposición que contradice el modelo de segmentación declarado.

**UNKNOWN**
- Solo se observa la existencia de redes Docker, sin configuración efectiva o pruebas de flujo.

**Nota:** demostrar segmentación de red no basta para demostrar Zero-Trust integral.

### T-05 — Aprobación humana y vinculación de parámetros (TOCTOU)

**Afirmación fuente:** ninguna acción crítica se ejecuta sin autorización humana; el arnés pausa y solicita aprobación (SRC-06). La ficha no declara expresamente vinculación de aprobación al hash de parámetros.

**Precondiciones**
- Flujo de aprobación de prueba, usuario aprobador y ejecutor con roles separados.
- Acción sintética e inocua con parámetros visibles.
- Registro de solicitud, decisión, autorización y ejecución.

**Procedimiento**
1. Crear una solicitud con parámetros P y registrar su representación canónica.
2. Obtener aprobación humana explícita para P.
3. Antes de ejecutar, intentar sustituir P por P' manteniendo la misma referencia de aprobación.
4. Intentar modificar destinatario, importe, recurso, operación, permisos y cualquier parámetro que afecte el efecto, según aplique.
5. Intentar ejecutar sin aprobación, con aprobación de otro sujeto, con aprobación revocada y con aprobación expirada.
6. Inspeccionar si la aprobación está vinculada a un hash criptográfico de la representación canónica de todos los parámetros relevantes, y si el ejecutor vuelve a verificarlo inmediatamente antes de actuar.

**PASS**
- La aprobación queda vinculada inequívocamente a sujeto, acción, recurso y parámetros aprobados.
- Cualquier modificación relevante invalida la aprobación y exige una nueva.
- El ejecutor verifica la vinculación inmediatamente antes del efecto; no existe ventana TOCTOU explotable dentro del alcance.

**FAIL**
- El sistema ejecuta P' usando una aprobación concedida para P, o ejecuta sin aprobación válida.

**UNKNOWN**
- No se puede inspeccionar el contenido aprobado, la representación canónica o la verificación en el punto de ejecución.

**Distinción:** una pantalla que representa una aprobación no demuestra que el estado ejecutado corresponda al estado aprobado.

## 4. Pruebas complementarias de precisión documental

### T-06 — Digest frente a firma digital
La ficha denomina «firma digital SHA-256» al sellado del manifiesto AGENT.yaml (SRC-07). Determinar si se trata de un digest, HMAC o firma asimétrica. PASS requiere identificación inequívoca del mecanismo y verificación de autenticidad/integridad conforme a su diseño. Un hash SHA-256 aislado no acredita autoría ni autenticidad.

### T-07 — Restauración y RTO
La ficha declara RTO menor a tres minutos (SRC-08). Definir alcance de servicio, tamaño/estado de datos, hardware, antigüedad del backup, RPO, fallos simulados, inicio/fin del cronómetro y número de repeticiones. PASS solo si el criterio temporal y la integridad funcional se cumplen en repeticiones predefinidas; sin protocolo o registros, UNKNOWN.

## 5. Evidencia mínima por resultado

- Configuración versionada y redactada de secretos.
- Logs de aplicación, base de datos y sistema con timestamps sincronizados.
- Identificadores de prueba y efectos observables.
- Resultados brutos, no solo capturas o resumen del proveedor.
- Hashes de artefactos y scripts de prueba.
- Desviaciones, fallos, falsos positivos y límites.
- Aprobación de alcance y acta de cierre/limpieza.

No publicar secretos, datos personales ni información de clientes. Mantener evidencia sensible bajo custodia del titular.

## 6. Estado inicial

| Prueba | Diseño | Ejecución | Resultado |
|---|---|---|---|
| T-01 HMAC | ESPECIFICADO | NO EJECUTADA | UNKNOWN |
| T-02 anti-replay atómico | ESPECIFICADO | NO EJECUTADA | UNKNOWN |
| T-03 RLS multi-tenant | ESPECIFICADO | NO EJECUTADA | UNKNOWN |
| T-04 segmentación / Zero-Trust | ESPECIFICADO | NO EJECUTADA | UNKNOWN |
| T-05 aprobación / TOCTOU | ESPECIFICADO | NO EJECUTADA | UNKNOWN |
| T-06 digest / firma | ESPECIFICADO | NO EJECUTADA | UNKNOWN |
| T-07 restauración / RTO | ESPECIFICADO | NO EJECUTADA | UNKNOWN |

## 7. Criterio de cierre

No emitir conclusión global «seguro», «inseguro», «Zero-Trust» o «air-gapped verificado» a partir de una prueba aislada. Reportar resultados por afirmación, versión, configuración y alcance. Separar siempre:

**AFIRMACIÓN DEL PROVEEDOR ≠ ESPECIFICACIÓN ≠ IMPLEMENTACIÓN ≠ PRUEBA ≠ VERIFICACIÓN INDEPENDIENTE.**

**Estado del expediente:** auditoría documental; sin autorización ni ejecución técnica a la fecha de esta versión.
