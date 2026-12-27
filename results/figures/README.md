# Visualizaciones del análisis BIARE 2024

Esta carpeta documenta la organización de las visualizaciones elaboradas durante el análisis descriptivo del Módulo de Bienestar Autorreportado (BIARE) del INEGI, correspondiente a noviembre de 2024.

## Organización de las visualizaciones

Las cinco visualizaciones generadas en etapas anteriores del análisis se conservan en la carpeta [`figures/`](../../figures/) de la raíz del repositorio:

| Archivo | Descripción |
|---|---|
| `grafica_satisfaccion.png` | Distribución de las respuestas sobre satisfacción actual con la vida. |
| `grafica_satisfaccion_ambitos.png` | Comparación de la satisfacción reportada en distintos ámbitos de vida. |
| `grafica_eudaimonia.png` | Indicadores de bienestar eudaimónico. |
| `grafica_eudaimonia_completa.png` | Presentación ampliada de los indicadores de eudaimonía. |
| `grafica_afectos_completa.png` | Indicadores de estados afectivos positivos y negativos. |

Por otra parte, el script `scripts/01_exploracion_biare.py` genera una colección adicional de cinco gráficas y archivos de resultados agregados en [`results/exploracion_automatica/`](../exploracion_automatica/). Ambas colecciones se mantienen separadas para distinguir las visualizaciones elaboradas en etapas anteriores de las salidas producidas mediante el procedimiento automatizado.

## Criterios de interpretación

Las visualizaciones tienen un carácter descriptivo y exploratorio. Los valores representan respuestas autorreportadas y no deben interpretarse como diagnósticos clínicos ni como evidencia de relaciones causales.

En el análisis automatizado, las medias ponderadas se calculan mediante el factor de expansión `FAC_MOD`. Esta ponderación no sustituye la incorporación completa del diseño muestral en los procedimientos de estimación de varianza.

Las gráficas no presentan errores estándar ni intervalos de confianza. Por tanto, sus resultados no deben interpretarse como estimaciones de precisión estadística.

La cobertura del levantamiento corresponde a 32 áreas urbanas. En consecuencia, los resultados no deben generalizarse automáticamente a toda la población de México.

## Reproducibilidad

La reproducción del análisis requiere obtener los archivos originales y la documentación metodológica directamente del INEGI, realizar localmente la integración de los microdatos y ejecutar el script sobre la base integrada.

Los microdatos y las bases individuales no se distribuyen en este repositorio.