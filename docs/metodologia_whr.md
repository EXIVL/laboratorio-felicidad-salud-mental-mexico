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
