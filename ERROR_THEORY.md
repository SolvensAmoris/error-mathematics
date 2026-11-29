# Hacia una teoría del error

**Estado:** marco conceptual; todavía no se ha establecido una teoría formal.

## 1. ¿Por qué poner el error en el centro?

Muchos procesos optimizan el rendimiento minimizando las desviaciones respecto de un objetivo. Este proyecto pregunta qué estructura puede aprenderse al examinar las propias desviaciones.

No se presupone que todo error sea informativo, que el error siempre sea intrínseco a un sistema ni que el análisis convencional del error sea inadecuado. Se busca un marco más amplio en el que el origen, las relaciones, la persistencia y las transformaciones de las discrepancias sean objetos primarios de investigación.

## 2. Definición de trabajo

Un error es una diferencia entre dos objetos de comparación especificados explícitamente, bajo un procedimiento declarado de medición e interpretación.

Una forma general provisional es:

`E := Compare(X, Y | C, M)`

X e Y son cantidades o estados comparados; C representa las condiciones de comparación; M representa la medición y la interpretación. La comparación no tiene que ser una resta. Puede ser numérica, temporal, estructural, relacional o categórica.

## 3. Clases candidatas de error

1. Discrepancia respecto de una referencia: observación frente a referencia declarada.
2. Discrepancia predictiva: predicción frente a observación posterior.
3. Discrepancia entre observadores: diferencias entre observadores o sistemas de observación.
4. Discrepancia instrumental: diferencias atribuibles a calibración, resolución, deriva o procedimiento.
5. Discrepancia del modelo: estructura sistemática que el modelo no representa.
6. Discrepancia relacional: cambio o incompatibilidad en las relaciones entre componentes.
7. Discrepancia temporal: diferencias de tiempo, orden, persistencia o transición.
8. Discrepancia de escala: cambios en una relación propuesta al cambiar el nivel de descripción.

Estas clases pueden superponerse. La clasificación debe respaldarse con evidencia.

## 4. El error no es automáticamente información

Una discrepancia se vuelve informativa solo cuando el análisis muestra una estructura reproducible o defendible, pertinente para una pregunta. Entre las pruebas candidatas están la dependencia de condiciones controladas, la persistencia entre ensayos, el valor predictivo en datos independientes, la sensibilidad a cambios de observador o instrumento y la robustez frente a factores de confusión plausibles y modelos alternativos.

## 5. Agenda de formalización

Desarrollar una representación tipada de los objetos de comparación; un operador de comparación explícito; procedencia de la referencia, observador, instrumento y procesamiento; una descomposición cuando sea identificable; medidas de persistencia y estructura; y criterios para distinguir discrepancias informativas de ruido y artefactos.

## 6. Preguntas abiertas

- ¿Puede definirse el error sin una referencia, o todo error requiere una comparación explícita?
- ¿Qué discrepancias son propiedades de un sistema y cuáles son propiedades de la relación entre sistema y observador?
- ¿Pueden dos dominios compartir una transformación del error aunque tengan observables físicos distintos?
- ¿Qué información se necesita para distinguir error, fallo, incertidumbre y novedad?
