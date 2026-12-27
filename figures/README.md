# Visualizaciones del análisis BIARE 2024

Esta carpeta reúne cinco visualizaciones generadas durante el análisis descriptivo del Módulo de Bienestar Autorreportado (BIARE) del INEGI, correspondiente a noviembre de 2024.

Las gráficas presentan información agregada sobre satisfacción con la vida, satisfacción por ámbitos, indicadores de eudaimonía y estados afectivos autorreportados.

## Inventario de visualizaciones

| Archivo | Descripción |
|---|---|
| `grafica_satisfaccion.png` | Distribución de las respuestas sobre satisfacción actual con la vida. |
| `grafica_satisfaccion_ambitos.png` | Comparación de la satisfacción reportada en distintos ámbitos de vida. |
| `grafica_eudaimonia.png` | Indicadores de bienestar eudaimónico. |
| `grafica_eudaimonia_completa.png` | Presentación ampliada de los indicadores de eudaimonía. |
| `grafica_afectos_completa.png` | Indicadores de estados afectivos positivos y negativos. |

## Criterios de interpretación

Las visualizaciones tienen un carácter descriptivo y exploratorio. Los valores representan respuestas autorreportadas y no deben interpretarse como diagnósticos clínicos ni como evidencia de relaciones causales.

En el análisis automatizado, las medias ponderadas se calculan mediante el factor de expansión `FAC_MOD`. La ponderación no sustituye la incorporación completa del diseño muestral en los procedimientos de estimación de varianza.

Estas gráficas no presentan errores estándar ni intervalos de confianza. Por tanto, sus resultados no deben interpretarse como estimaciones de precisión estadística.

La cobertura del levantamiento corresponde a 32 áreas urbanas. En consecuencia, los resultados no deben generalizarse automáticamente a toda la población de México.

## Reproducibilidad y organización

Las imágenes de esta carpeta corresponden a visualizaciones generadas en etapas anteriores del análisis.

El script `scripts/01_exploracion_biare.py` produce una serie adicional de resultados y gráficas en `results/exploracion_automatica/`. Ambas colecciones se conservan separadas para distinguir las salidas previas de las generadas mediante el procedimiento automatizado documentado.

La reproducción del análisis requiere obtener los archivos originales y la documentación metodológica directamente del INEGI, realizar localmente la integración de los microdatos y ejecutar el script sobre la base integrada.

Los microdatos y las bases individuales no se distribuyen en este repositorio.