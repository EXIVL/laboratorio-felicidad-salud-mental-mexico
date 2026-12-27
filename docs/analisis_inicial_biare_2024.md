# Análisis exploratorio de BIARE 2024

## 1. Pregunta de investigación

¿Qué patrones descriptivos se observan entre la satisfacción con la vida, el bienestar eudaimónico, los estados afectivos y la satisfacción con distintos ámbitos de la vida en las áreas urbanas consideradas por el Módulo de Bienestar Autorreportado (BIARE) del INEGI?

Esta pregunta orienta una exploración inicial de las dimensiones autorreportadas del bienestar. No presupone relaciones causales ni establece que las puntuaciones de satisfacción o bienestar expliquen por sí mismas las condiciones de salud mental de la población.

## 2. Fuente de información

**Institución:** Instituto Nacional de Estadística y Geografía (INEGI).

**Fuente:** Módulo de Bienestar Autorreportado (BIARE), noviembre de 2024.

**Consulta oficial:** https://www.inegi.org.mx/investigacion/bienestar/

El análisis utiliza archivos originales obtenidos de la fuente oficial y su documentación metodológica. Los microdatos se conservan localmente y no se distribuyen en este repositorio.

## 3. Unidad de análisis y cobertura

La unidad de análisis corresponde a las personas de 18 años y más seleccionadas para responder el módulo BIARE.

La base integrada utilizada en la exploración contiene 1,999 registros y 67 variables. El levantamiento comprende 32 áreas urbanas consideradas por el INEGI.

La cobertura debe tenerse presente al interpretar los resultados: no corresponde a una muestra de toda la población nacional y no permite presentar automáticamente las cifras como estimaciones representativas de todas las personas residentes en México.

## 4. Variables y dimensiones analizadas

El análisis considera las siguientes dimensiones:

- **P1:** satisfacción actual con la vida.
- **P2:** satisfacción con la vida un año antes.
- **P3_1 a P3_11:** reactivos relacionados con el bienestar eudaimónico.
- **P4_1 a P4_10:** estados afectivos experimentados durante el periodo de referencia del cuestionario.
- **P5_1 a P5_12:** satisfacción con distintos ámbitos de la vida.

Se calculan estadísticas descriptivas por reactivo y, adicionalmente, cuatro indicadores compuestos definidos para la exploración:

1. Eudaimonía: promedio individual de los once reactivos P3.
2. Afectos positivos: promedio individual de P4_1 a P4_5.
3. Afectos negativos: promedio individual de P4_6 a P4_10.
4. Balance afectivo: diferencia individual entre los promedios de afectos positivos y negativos.

Estos indicadores compuestos son decisiones operativas del laboratorio. Su construcción no debe confundirse con una reproducción exacta de las fórmulas oficiales del INEGI.

## 5. Procedimiento de análisis

El trabajo comprende dos etapas diferenciadas:

### 5.1. Integración local de los microdatos

Se integraron localmente los archivos correspondientes al cuestionario básico, el cuestionario de satisfacción y la información de vivienda, utilizando las claves de vinculación y las variables de diseño muestral disponibles.

La integración y sus decisiones técnicas se documentan en `data/processed/METODOLOGIA_INTEGRACION.md`.

La base resultante contiene microdatos y permanece exclusivamente en el entorno local de investigación.

### 5.2. Exploración descriptiva automatizada

El script `scripts/01_exploracion_biare.py` recibe como entrada la base integrada local. Verifica la presencia de las variables requeridas y del factor de expansión `FAC_MOD`, calcula estadísticas descriptivas simples y ponderadas, construye los indicadores compuestos definidos para el proyecto y genera visualizaciones.

La ejecución produce cinco gráficas y dos archivos CSV, que se almacenan en `results/exploracion_automatica/`.

El script no realiza nuevamente la integración de los archivos originales ni calcula errores estándar o intervalos de confianza ajustados al diseño complejo de la muestra.

## 6. Ponderación y validación

Para los promedios ponderados se utiliza el factor `FAC_MOD`.

La media ponderada calculada para P1 es 8.581918, coincidente a seis decimales con la estimación oficial consultada para el cuarto trimestre de 2024.

Esta coincidencia constituye una comprobación favorable del cálculo de P1, pero no valida automáticamente los demás reactivos, los indicadores compuestos ni la reproducción del diseño de estimación de varianza.

La comparación y sus alcances se describen en `results/VALIDACION_INEGI.md`.

## 7. Resultados

Los resultados descriptivos por reactivo, los indicadores compuestos, las gráficas y los archivos de validación se encuentran en la carpeta `results/`.

Los resultados permiten identificar diferencias en las puntuaciones autorreportadas entre dimensiones del bienestar y ámbitos de vida. Su interpretación debe considerar la naturaleza de los indicadores, la cobertura del levantamiento y las decisiones de operacionalización adoptadas.

Los promedios ponderados constituyen estadísticas descriptivas calculadas con `FAC_MOD`. No deben confundirse con estimaciones de precisión estadística que incorporen la estructura completa del diseño muestral.

## 8. Precauciones metodológicas

- Los resultados son descriptivos y no permiten establecer relaciones causales.
- Las asociaciones entre dimensiones no deben interpretarse como explicaciones de la satisfacción con la vida.
- Las respuestas sobre afectos y bienestar no constituyen diagnósticos clínicos de salud mental.
- Los resultados no deben generalizarse automáticamente a toda la población nacional.
- La aplicación de factores de expansión no sustituye el cálculo de errores estándar e intervalos de confianza conforme al diseño complejo de la muestra.
- Los parámetros de precisión publicados para P1 no deben trasladarse a otros reactivos o indicadores.
- Los indicadores compuestos del laboratorio deben distinguirse de las metodologías oficiales cuando sus procedimientos de construcción no sean equivalentes.
- Las decisiones de integración, transformación y ponderación deben conservar su trazabilidad documental.

## 9. Estado y reproducibilidad

La exploración descriptiva automatizada se ejecutó correctamente con una base integrada local de 1,999 registros y 67 variables. El script generó cinco gráficas y dos archivos CSV de resultados agregados.

Para reproducir el análisis es necesario obtener los archivos originales y la documentación directamente del INEGI, realizar localmente la integración descrita en la metodología, conservar la base integrada fuera del repositorio e instalar las dependencias indicadas en `requirements.txt`.

El repositorio distribuye documentación, código, visualizaciones y resultados agregados. No distribuye los microdatos originales ni la base integrada de personas.