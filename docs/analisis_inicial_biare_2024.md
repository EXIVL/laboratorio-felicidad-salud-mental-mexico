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

La cobertura debe tenerse presente al interpretar los resultados: no corresponde a una muestra de toda la población nacional y no permite presentar automáticamente las cifras como estimaciones representativas de todas las personas residentes en México ni como estimaciones individuales para cada ciudad.

## 4. Variables y dimensiones analizadas

El análisis considera las siguientes dimensiones:

- **P1:** satisfacción actual con la vida.
- **P2:** satisfacción con la vida un año antes.
- **P3_1 a P3_11:** reactivos relacionados con el bienestar eudaimónico.
- **P4_1 a P4_10:** estados afectivos experimentados durante el periodo de referencia del cuestionario.
- **P5_1 a P5_12:** satisfacción con distintos ámbitos de la vida.

Se calculan estadísticas descriptivas por reactivo y cinco indicadores compuestos definidos para la exploración:

1. **Eudaimonía original:** promedio individual de los once reactivos P3, sin transformación de polaridad.
2. **Eudaimonía con polaridad armonizada:** promedio individual de P3_1 a P3_10 y de P3_11 transformado mediante la fórmula 10 - P3_11.
3. **Afectos positivos:** promedio individual de P4_1 a P4_5.
4. **Afectos negativos:** promedio individual de P4_6 a P4_10.
5. **Balance afectivo:** diferencia individual entre los promedios de afectos positivos y negativos.

El reactivo P3_11 («Cuando algo me hace sentir mal me cuesta mucho volver a la normalidad») tiene polaridad inversa respecto de los otros reactivos P3. La inversión mediante 10 - P3_11 es una decisión operativa del laboratorio para armonizar la dirección de las respuestas; no es una transformación oficial del INEGI ni implica que el indicador resultante constituya una escala psicométrica validada.

Los indicadores compuestos son promedios exploratorios definidos para este proyecto. Su construcción no debe confundirse con una reproducción exacta de las fórmulas oficiales del INEGI ni con la validación de una escala de medición.

## 5. Procedimiento de análisis

El trabajo comprende dos etapas diferenciadas:

### 5.1. Integración local de los microdatos

Se integraron localmente los archivos correspondientes al cuestionario BIARE, el cuestionario sociodemográfico y la información de vivienda, utilizando las claves de vinculación y las variables de diseño muestral disponibles.

La integración y sus decisiones técnicas se documentan en `data/processed/METODOLOGIA_INTEGRACION.md`.

La base resultante contiene microdatos y permanece exclusivamente en el entorno local de investigación.

### 5.2. Exploración descriptiva automatizada

El script `scripts/01_exploracion_biare.py` recibe como entrada la base integrada local. Verifica la presencia de las variables requeridas y del factor de expansión `FAC_MOD`, calcula estadísticas descriptivas simples y ponderadas, construye los indicadores compuestos definidos para el proyecto y genera visualizaciones.

La ejecución produce seis gráficas y archivos CSV de resultados agregados, que se almacenan en `results/exploracion_automatica/`.

El script no realiza nuevamente la integración de los archivos originales ni calcula errores estándar o intervalos de confianza ajustados al diseño complejo de la muestra.

### 5.3. Ponderación

Las medias ponderadas se calculan mediante el factor de expansión `FAC_MOD`. Esta ponderación permite obtener estadísticas descriptivas ponderadas, pero no sustituye la especificación completa del diseño muestral para estimar varianzas.

## 6. Validación

La media ponderada calculada para P1 es 8.581918, coincidente a seis decimales con la estimación oficial consultada para el cuarto trimestre de 2024.

Esta coincidencia constituye una comprobación favorable del cálculo de P1, pero no valida automáticamente los demás reactivos, los indicadores compuestos ni la reproducción del diseño de estimación de varianza.

La comparación y sus alcances se describen en `results/VALIDACION_INEGI.md`.

## 7. Resultados

Los resultados descriptivos por reactivo, los indicadores compuestos, las gráficas y los archivos de validación se encuentran en la carpeta `results/`.

Los indicadores compuestos incluyen dos operaciones distintas para los reactivos P3: el promedio original de los once reactivos y el promedio con polaridad armonizada mediante la inversión de P3_11. Ambos resultados se conservan para hacer explícita la decisión de operacionalización y evitar sustituir el cálculo original.

Los resultados permiten identificar diferencias en las puntuaciones autorreportadas entre dimensiones del bienestar y ámbitos de vida. Su interpretación debe considerar la naturaleza exploratoria de los indicadores, la cobertura del levantamiento y las decisiones de operacionalización adoptadas.

Los promedios ponderados constituyen estadísticas descriptivas calculadas con `FAC_MOD`. No deben confundirse con estimaciones de precisión estadística que incorporen la estructura completa del diseño muestral.

## 8. Precauciones metodológicas

- Los resultados son descriptivos y no permiten establecer relaciones causales.
- Las asociaciones entre dimensiones no deben interpretarse como explicaciones de la satisfacción con la vida.
- Las respuestas sobre afectos y bienestar no constituyen diagnósticos clínicos de salud mental.
- Los resultados se refieren al agregado urbano cubierto por el diseño del levantamiento y no deben generalizarse automáticamente a toda la población nacional ni interpretarse como estimaciones representativas de cada ciudad.
- La aplicación de factores de expansión no sustituye el cálculo de errores estándar e intervalos de confianza conforme al diseño complejo de la muestra.
- Los parámetros de precisión publicados para P1 no deben trasladarse a otros reactivos o indicadores.
- Los indicadores compuestos del laboratorio son promedios exploratorios y deben distinguirse de las metodologías oficiales y de las escalas psicométricas validadas.
- La inversión de P3_11 es una decisión operativa del laboratorio, no una transformación oficial del INEGI.
- Las decisiones de integración, transformación y ponderación deben conservar su trazabilidad documental.

## 9. Estado y reproducibilidad

La exploración descriptiva automatizada se ejecutó correctamente con una base integrada local de 1,999 registros y 67 variables. El script generó seis gráficas y archivos CSV de resultados agregados.

Para reproducir el análisis es necesario obtener los archivos originales y la documentación directamente del INEGI, realizar localmente la integración descrita en la metodología, conservar la base integrada fuera del repositorio e instalar las dependencias indicadas en `requirements.txt`.

El repositorio distribuye documentación, código, visualizaciones y resultados agregados. No distribuye los microdatos originales ni la base integrada de personas.