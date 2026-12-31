# Seguimiento histórico del World Happiness Report

## Propósito

Documentar la trayectoria de México en las clasificaciones del *World Happiness Report* (WHR), distinguiendo la posición ordinal, la puntuación media de evaluación de vida, el año de observación y la edición del informe.

## Fuente y trazabilidad

La fuente primaria es la página oficial de datos del WHR: https://www.worldhappiness.report/data-sharing/. El informe publica gratuitamente los datos de la Figura 2.1 y autoriza su reutilización bajo Creative Commons Attribution 4.0 (CC BY 4.0).

Para facilitar la integración reproducible se utiliza una versión tabular derivada de la Figura 2.1 del WHR 2026, mantenida en:
https://github.com/datasets/world-happiness-report

Archivo incorporado: `data/whr/ranking_mundial_2011_2025.csv`. La tabla contiene observaciones por país y año, con posición, evaluación de vida y, para los años disponibles, intervalos de confianza y componentes explicativos. La fuente derivada documenta su correspondencia con el archivo oficial y sus decisiones de armonización.

## Unidad de análisis y variables

Cada fila representa un país en un año de evaluación asociado a una edición del informe.

- `year`: año de evaluación al que corresponde la observación.
- `report_year`: año de publicación/edición del informe que presenta la clasificación.
- `rank`: posición ordinal publicada en esa edición.
- `country`: país o territorio.
- `life_evaluation`: promedio de evaluación de vida en escala de 0 a 10.
- `lower_95`, `upper_95`: límites del intervalo de confianza del 95 %, cuando están disponibles.
- Las variables `explained_by_*` son componentes explicativos presentados por el informe; no deben interpretarse como variables que se suman para construir una medida clínica de felicidad.

## Precauciones de comparabilidad

1. La posición es relativa al conjunto de países y territorios incluidos en cada edición. Un cambio de posición no equivale necesariamente a un cambio de igual magnitud en la evaluación de vida.
2. El número de países participantes puede variar entre ediciones.
3. Desde 2012, los valores anuales se basan generalmente en promedios de tres años que terminan en el año de evaluación y se publican en el informe siguiente. La observación inicial de 2011 tiene un periodo de referencia distinto.
4. No existe una observación para cada año calendario: la ausencia de un año no debe rellenarse ni interpolarse como si fuera un ranking observado.
5. Los intervalos de confianza están disponibles en la serie para los años recientes, pero no para toda la serie histórica.
6. La serie descargada corresponde a la versión retrospectiva asociada al WHR 2026. No debe presentarse como una transcripción inmutable de cada tabla publicada originalmente en su respectivo año. Para estudiar revisiones entre ediciones será necesario archivar y comparar los archivos originales de cada informe.

## Alcance conceptual e interpretación

La variable `life_evaluation` recoge la evaluación que las personas hacen de sus propias vidas mediante la escalera de Cantril, representada en una escala de 0 a 10. Es una dimensión específica del bienestar subjetivo; no constituye por sí sola una medición integral de la felicidad ni de todas las dimensiones del bienestar.

Tampoco es un indicador clínico ni una medida directa de salud mental. Por tanto, los resultados no permiten inferir prevalencias de trastornos, diagnósticos, ni el estado de salud mental de la población mexicana.

La puntuación media y la posición ordinal responden a preguntas distintas. La puntuación expresa el promedio de evaluación de vida registrado para México; la posición expresa su lugar relativo frente a los demás países y territorios incluidos en una edición. Esta última puede cambiar por variaciones en los resultados de otros países o en la cobertura de la clasificación, incluso cuando la puntuación mexicana no cambia en la misma proporción.

Las observaciones deben leerse de acuerdo con sus periodos de referencia. Desde 2012, los valores suelen corresponder a promedios de tres años que terminan en el año de evaluación y se publican en el informe siguiente. En consecuencia, el año de edición no debe confundirse con el año o periodo en que se recogieron las evaluaciones.

Este seguimiento es descriptivo. No identifica por sí mismo las causas de los cambios observados ni permite atribuirlos a políticas públicas, condiciones económicas u otros factores. Los componentes explicativos publicados por el WHR tampoco deben interpretarse como pruebas causales.

## Auditoría de la serie incorporada

La versión local del archivo `data/whr/ranking_mundial_2011_2025.csv` contiene 2,116 observaciones y 15 variables. La revisión de integridad no identificó registros duplicados por combinación de país y año (`country`-`year`).

En el conjunto completo, el número de países y territorios por edición varía entre 137 y 158. Por tanto, las posiciones ordinales deben interpretarse en relación con la cobertura específica de cada edición y no como una escala de magnitud constante.

Para México se identificaron 14 observaciones, correspondientes a los años de evaluación 2011, 2012 y 2014-2025, asociadas a las ediciones 2012, 2013 y 2015-2026. No hay una observación mexicana para el año de evaluación 2013 ni una edición 2014 en el archivo. Estas ausencias se conservan; no se interpolan ni se completan artificialmente.

Los límites inferior y superior del intervalo de confianza del 95 % (`lower_95`, `upper_95`) están disponibles para México en las observaciones de 2019 a 2025. Para los años anteriores, los campos correspondientes están vacíos. En consecuencia, cualquier visualización de incertidumbre debe limitarse a los años con información disponible.

Esta auditoría describe la estructura de la versión derivada incorporada al repositorio. No demuestra que las cifras sean idénticas a las publicadas originalmente en cada edición ni sustituye la consulta de los archivos históricos oficiales.

## Representación de la incertidumbre

La gráfica de evaluación de vida representa los intervalos de confianza del 95 % mediante barras de error, exclusivamente para las ediciones en las que se dispone de ambos límites (`lower_95`, `upper_95`). Las observaciones sin intervalos disponibles se conservan en la serie, pero no se les atribuye una estimación de incertidumbre.

Durante la ejecución, el script comprueba que los límites estén disponibles por pares y que el límite inferior no supere al superior. Si detecta intervalos incompletos o invertidos, detiene el procesamiento para evitar generar una visualización inconsistente.

## Reproducción

Desde la raíz del repositorio:

```cmd
py scripts/02_integracion_whr.py
```

Para descargar la versión más reciente del CSV derivado y regenerar los productos:

```cmd
py scripts/02_integracion_whr.py --actualizar-fuente
```

El script genera:
- `results/whr/mexico_serie_historica.csv`
- `results/whr/figures/mexico_ranking_historico.png`
- `results/whr/figures/mexico_puntuacion_historica.png`

Dependencias: pandas y matplotlib, ya incluidas en las dependencias generales del laboratorio.

## Cita recomendada

Helliwell, J. F., Layard, R., Sachs, J. D., De Neve, J.-E., Aknin, L. B., & Wang, S. (Eds.). (2026). *World Happiness Report 2026*. University of Oxford: Wellbeing Research Centre. https://www.worldhappiness.report/ed/2026/

Atribución de la tabla derivada: *datasets/world-happiness-report*, archivo `data/happiness.csv`, https://github.com/datasets/world-happiness-report. Consultar el repositorio para sus notas de procesamiento y actualización.
