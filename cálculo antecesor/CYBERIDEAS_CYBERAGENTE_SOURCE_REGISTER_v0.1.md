# CYBERIDEAS — REGISTRO DE FUENTE PRIMARIA v0.1

**ID:** CYB-SRC-001  
**Producto:** CyberAgente Enterprise  
**Proveedor:** Cyberideas  
**Fecha de consulta:** 2026-12-16  
**Tipo de fuente:** ficha técnica corporativa PDF, seis páginas  
**URL canónica:** https://cyberideas.com.mx/pdf/ficha-cyberagente-enterprise.pdf  
**Estado de acceso:** CONTENIDO LEÍDO EN VISOR WEB / ARCHIVO BINARIO NO ARCHIVADO EN ESTE COMMIT  
**SHA-256 del archivo:** NO CALCULADO. No se obtuvo una copia binaria verificable; no sustituir por el hash de texto extraído.

## Alcance y regla de atribución

Este registro acredita únicamente que el proveedor publica las afirmaciones transcritas o resumidas abajo. No acredita que las funciones estén implementadas, desplegadas, configuradas correctamente ni verificadas de forma independiente.

La fuente fue abierta como PDF y el visor devolvió seis páginas y texto extraíble. Referencia de consulta: [visor del PDF](https://cyberideas.com.mx/pdf/ficha-cyberagente-enterprise.pdf).

## Afirmaciones localizadas

| ID | Afirmación atribuible al proveedor | Localización | Estado documental |
|---|---|---|---|
| SRC-01 | Tokens de capacidad de un solo uso descritos como llaves efímeras firmadas con HMAC SHA-256. | p. 2, apartado Arquitectura, líneas 48–49 | DOCUMENTADA |
| SRC-02 | Token HMAC SHA-256 con vigencia de 300 segundos y destrucción tras uso único. | p. 3, Funcionalidades clave, líneas 121–122 | DOCUMENTADA |
| SRC-03 | PostgreSQL 16 con aislamiento por cliente mediante Row-Level Security forzado. | p. 2, líneas 58–61 | DOCUMENTADA |
| SRC-04 | Tres redes Docker segmentadas: `cyberagente-edge`, `cyberagente-application`, `cyberagente-data`; la ficha las denomina arquitectura Zero-Trust. | p. 5, líneas 178–180 | DOCUMENTADA |
| SRC-05 | CapabilityToken con TTL de 300 s y estado atómico ACTIVE → CONSUMED en una sola transacción. | p. 5, líneas 184–185 | DOCUMENTADA |
| SRC-06 | El arnés pausa tareas y solicita aprobación humana para riesgos financieros o legales. | p. 2, líneas 83–90; p. 1, líneas 20–23 | DOCUMENTADA |
| SRC-07 | Manifiesto AGENT.yaml descrito como sellado con «firma digital SHA-256». | p. 2, líneas 76–80 | DOCUMENTADA; TERMINOLOGÍA TÉCNICAMENTE AMBIGUA |
| SRC-08 | Restauración con RTO menor a tres minutos. | p. 5, líneas 200–203 | DOCUMENTADA |
| SRC-09 | Reducción de hasta 90% en facturas de APIs cloud mediante GPUs locales. | p. 4, líneas 132–136 | DOCUMENTADA |
| SRC-10 | Operación 100% air-gapped. | p. 1, líneas 15–19; p. 4, líneas 116–118 | DOCUMENTADA |

## Precisiones que no deben perderse

1. HMAC es un mecanismo de autenticación de mensajes basado en secreto compartido; no es una firma digital asimétrica.
2. PostgreSQL RLS tiene excepciones y condiciones de bypass documentadas por PostgreSQL. La frase «RLS forzado» no demuestra por sí sola que todos los roles, propietarios y rutas estén protegidos.
3. La segmentación de redes Docker no demuestra por sí sola una arquitectura Zero-Trust integral.
4. La declaración de consumo atómico es más específica que una mera declaración anti-replay, pero no sustituye evidencia de implementación ni pruebas concurrentes.
5. La ficha no declara que la aprobación humana quede ligada al hash de los parámetros exactos aprobados. No atribuirle esa propiedad.
6. SHA-256 produce un digest/hash. La expresión «firma digital SHA-256» requiere aclaración sobre el mecanismo de autenticación o firma realmente utilizado.
7. La cifra de ahorro y el RTO son declaraciones del proveedor; no se localizaron aquí protocolos, datasets ni resultados reproducibles.

## Limitaciones de esta captura

- No se archivó el PDF binario en el repositorio.
- No se calculó huella SHA-256 del PDF.
- No se inspeccionó código fuente, instalación ni configuración.
- No se obtuvo evidencia independiente de despliegue o ejecución.
- Las localizaciones se refieren a la paginación del PDF consultado; preservar una copia con hash cuando sea posible.

## Regla de actualización

Cuando se incorpore el PDF binario, registrar nombre, tamaño, fecha de descarga y SHA-256 calculado sobre los bytes originales. No reemplazar esta entrada ni presentar el hash como verificado hasta comprobarlo.
