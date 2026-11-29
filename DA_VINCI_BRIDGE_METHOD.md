# Da Vinci Bridge: ensamblaje de troncos matemáticos

**Estado:** método de investigación, versión 0.1.  
**Alcance:** construcción y auditoría de argumentos matemáticos a partir de resultados establecidos de manera independiente.

## 1. Idea central

Un *tronco* es un resultado matemático que ya se sostiene por sí mismo: un teorema, lema, identidad, principio o propiedad con demostración válida y condiciones explícitas. No es una tarea inconclusa, un módulo de software ni un marcador de dependencia.

La pregunta de investigación es si varios troncos justificados de manera independiente, ensamblados en una disposición particular, producen una conclusión que ninguno proporciona por sí solo.

La posible novedad puede estar en la selección, compatibilidad, transformación o disposición de resultados establecidos. No debe confundirse con demostrar los propios troncos.

## 2. Forma formal

Una primera forma esquemática es:

`(P_1 ∧ P_2 ∧ ⋯ ∧ P_r) ∧ C ⇒ H`

donde:
- cada P_i es un resultado matemático establecido de manera independiente;
- cada P_i conserva su propio dominio, hipótesis, definiciones y demostración;
- C contiene las condiciones de compatibilidad y las reglas de construcción necesarias para el ensamblaje;
- H es la conclusión objetivo.

Esta notación es solo un esquema. Una demostración real debe declarar todos los cuantificadores, dominios, hipótesis y pasos de inferencia.

## 3. Independencia y ausencia de circularidad

Un tronco es independiente de la conclusión objetivo H cuando su justificación no supone H, no utiliza una reformulación equivalente de H como premisa no demostrada ni depende de un resultado cuya demostración ya dependa de H.

La independencia no significa que los troncos carezcan de relaciones matemáticas entre sí. Significa que su validez se establece sin tomar prestada la conclusión objetivo.

Un tronco puede ser un teorema conocido con prerrequisitos importantes. Estos deben exponerse lo suficiente para demostrar que el resultado es aplicable al contexto objetivo.

## 4. Auditoría de compatibilidad

Para cada tronco, registrar:

1. enunciado exacto;
2. dominio y objetos cuantificados;
3. hipótesis y condiciones de frontera;
4. demostración o referencia autorizada a una demostración;
5. definiciones y notación;
6. transformaciones necesarias para aplicarlo;
7. limitaciones y contraejemplos conocidos;
8. si depende del objetivo o de otro tronco seleccionado.

Antes del ensamblaje, verificar que la salida de un resultado satisface las condiciones de entrada del siguiente. Una notación similar no basta para demostrar compatibilidad.

## 5. Ensamblaje frente a troncos

Mantener separados:
- **Tronco:** resultado justificado de manera independiente.
- **Construcción:** objeto o representación introducida para la demostración objetivo.
- **Conector:** identidad o inferencia válida que transfiere información entre representaciones.
- **Condición de compatibilidad:** requisito que permite aplicar un tronco.
- **Ensamblaje:** uso ordenado de troncos, construcciones y conectores.
- **Objetivo:** conclusión derivada del argumento completo.

Una construcción puede ser el paso creativo decisivo. No debe etiquetarse como tronco establecido si no cuenta con enunciado y demostración independientes.

## 6. Pruebas de eliminación y sustitución

Para cada tronco P_i:
- eliminarlo e identificar el paso exacto de inferencia que deja de estar disponible;
- comprobar si otro tronco seleccionado lo vuelve redundante;
- buscar un resultado sustituto con contenido justificado de manera independiente;
- determinar si la sustitución cambia el mecanismo matemático o solo lo renombra o reformula.

Una prueba de eliminación es diagnóstica, no una demostración de minimalidad. Un tronco es lógicamente necesario solo respecto de la arquitectura de demostración elegida y las alternativas disponibles.

## 7. Clasificación de resultados

- **RECONSTRUCCIÓN:** objetivo conocido y demostración conocida reorganizados en troncos explícitos.
- **ENSAMBLAJE_NUEVO:** troncos conocidos se conectan mediante una disposición o representación demostrablemente distinta.
- **DERIVACIÓN_NUEVA:** se obtiene una derivación válida que no es una mera transcripción de la demostración de referencia seleccionada; la novedad aún requiere revisión bibliográfica.
- **CANDIDATO_A_RESULTADO_NUEVO:** la conclusión objetivo parece no estar establecida en la literatura pertinente; esta etiqueta requiere verificación independiente y revisión experta.
- **ENSAMBLAJE_FALLIDO:** falla una condición de compatibilidad, inferencia o garantía requerida.
- **INCONCLUSO:** la evidencia disponible no permite resolver la clasificación.

No inferir novedad matemática de una disposición desconocida. La revisión bibliográfica y el escrutinio experto son obligaciones separadas.

## 8. Registro requerido

Cada caso Da Vinci Bridge debe incluir:
- enunciado y alcance del objetivo;
- registro de troncos con demostraciones y fuentes;
- construcciones y conectores;
- derivación ensamblada completa;
- auditoría de compatibilidad y circularidad;
- pruebas de eliminación y sustitución;
- contraejemplos e intentos fallidos;
- clasificación y preguntas pendientes.

## 9. Enunciado rector

Un tronco no es una tarea pendiente. Es un resultado que ya se sostiene por sí mismo. La investigación consiste en descubrir si resultados establecidos de manera independiente pueden ensamblarse, bajo condiciones válidas de compatibilidad, en una conclusión que ninguno proporciona por sí solo.

**El puente es el ensamblaje, no el inventario.**
