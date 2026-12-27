# Resultados del análisis BIARE — noviembre de 2024

Esta carpeta reúne resultados descriptivos obtenidos a partir de los microdatos del Módulo de Bienestar Autorreportado (BIARE) del INEGI, correspondientes a noviembre de 2024.

Los resultados se organizan en dos conjuntos: archivos generados durante las etapas iniciales del análisis y resultados producidos mediante el script actualizado de exploración descriptiva.

## 1. Resultados de análisis y revisión

| Archivo | Contenido |
|---|---|
| `resultados_descriptivos_BIARE.csv` | Estadísticos descriptivos de satisfacción, eudaimonía y afectos. Incluye una medida de dispersión ponderada. |
| `resultados_satisfaccion_ambitos_BIARE.csv` | Medias simples y ponderadas de satisfacción por ámbitos de vida. |
| `validacion_P1_INEGI_1124.csv` | Comparación de la media ponderada de P1 con la estimación oficial del INEGI. |
| `validacion_balance_afectivo_INEGI_1124.csv` | Resultados exploratorios de estados afectivos y diferencias entre pares de reactivos. |
| `validacion_eudaimonia_INEGI_1124.csv` | Medias ponderadas de los once reactivos de eudaimonía. |
| `VALIDACION_INEGI.md` | Documentación de la comparación de P1 con cifras oficiales y sus limitaciones. |

Los archivos de balance afectivo y eudaimonía contienen resultados del análisis del laboratorio. No constituyen, por sí mismos, validaciones independientes de indicadores oficiales del INEGI.

La desviación ponderada incluida en `resultados_descriptivos_BIARE.csv` tiene una finalidad descriptiva. No equivale a un error estándar ni sustituye una estimación de varianza ajustada al diseño muestral.

## 2. Exploración descriptiva automatizada

La subcarpeta `exploracion_automatica/` contiene los resultados generados por `scripts/01_exploracion_biare.py`.

| Archivo | Contenido |
|---|---|
| `estadisticas_descriptivas.csv` | Estadísticas por reactivo: respuestas válidas, datos faltantes, media simple y media ponderada. |
| `indicadores_compuestos.csv` | Estadísticas de cuatro indicadores compuestos construidos para la exploración. |
| `eudaimonia.png` | Gráfica de los once reactivos P3. |
| `afectos_positivos.png` | Gráfica de los reactivos P4_1 a P4_5. |
| `afectos_negativos.png` | Gráfica de los reactivos P4_6 a P4_10. |
| `satisfaccion_ambitos.png` | Gráfica de los doce reactivos P5. |
| `satisfaccion_vida.png` | Distribución de las respuestas al reactivo P1. |

La ejecución documentada utilizó una base integrada local de 1,999 registros y 67 variables. Los archivos de salida contienen estadísticas agregadas y visualizaciones, no registros individuales.

## 3. Indicadores compuestos

El script actualizado construye cuatro indicadores descriptivos:

- **Eudaimonía:** promedio individual de los once reactivos P3.
- **Afectos positivos:** promedio individual de P4_1 a P4_5.
- **Afectos negativos:** promedio individual de P4_6 a P4_10.
- **Balance afectivo:** diferencia individual entre el promedio de afectos positivos y el de afectos negativos.

Estas operaciones constituyen decisiones de operacionalización del laboratorio. No deben interpretarse automáticamente como una reproducción exacta de las fórmulas oficiales del INEGI.

En la ejecución revisada, los cuatro indicadores tuvieron 1,999 registros válidos y ningún dato faltante.

## 4. Hallazgos descriptivos

En los resultados de satisfacción por ámbitos de vida se observaron promedios ponderados relativamente elevados en dimensiones personales y domésticas, mientras que la seguridad ciudadana presentó un promedio menor.

Entre los valores registrados se encuentran:

- Vivienda: 8.79.
- Relaciones personales: 8.73.
- Actividad principal: 8.70.
- Logros: 8.66.
- País: 6.95.
- Ciudad: 7.24.
- Seguridad ciudadana: 5.45.

Estos valores son resultados descriptivos de la exploración realizada. No demuestran relaciones causales ni constituyen estimaciones de precisión estadística completa.

## 5. Ponderación y alcance estadístico

Para los cálculos ponderados se utilizó `FAC_MOD`, correspondiente al factor de expansión empleado en el análisis BIARE.

La media ponderada propia de P1 fue 8.581918, coincidente a seis decimales con la estimación oficial consultada para el cuarto trimestre de 2024. Esta coincidencia constituye una comprobación favorable para ese indicador, pero no valida automáticamente los demás reactivos ni los indicadores compuestos.

Los resultados descriptivos del laboratorio no incluyen errores estándar ni intervalos de confianza calculados mediante una reproducción completa del diseño complejo de la muestra. La correspondencia entre unidades primarias de muestreo y estratos oficiales permanece pendiente de confirmación documental.

La cobertura del levantamiento corresponde a 32 áreas urbanas. Por tanto, los resultados no deben presentarse como estimaciones representativas de toda la población nacional.

## 6. Criterios de interpretación

Los indicadores de satisfacción vital, afectos y eudaimonía representan dimensiones autorreportadas del bienestar subjetivo. No constituyen por sí mismos diagnósticos clínicos de salud mental.

Su análisis permite explorar cómo se miden distintas dimensiones del bienestar y estudiar sus relaciones con condiciones sociales y culturales. Los resultados no demuestran por sí mismos relaciones causales ni permiten atribuir efectos clínicos a las puntuaciones observadas.

## 7. Protección de datos

Los archivos publicados en esta carpeta contienen resultados agregados y visualizaciones. Los microdatos originales y la base integrada de personas se conservan exclusivamente en el entorno local de investigación y no deben incorporarse al repositorio.

## 8. Reproducibilidad

El proyecto busca documentar los procedimientos de trabajo para facilitar su revisión y reproducción.

Para reproducir el análisis de BIARE es necesario:

1. Obtener los archivos originales y la documentación correspondiente directamente del INEGI.
2. Revisar los diccionarios y las estructuras de los archivos.
3. Realizar localmente la integración de los archivos del cuestionario básico, el cuestionario de satisfacción y vivienda, siguiendo la documentación metodológica del proyecto.
4. Guardar la base integrada localmente con el nombre `biare_personas_integrada_diseno_1124.csv` en `data/processed/`.
5. Instalar las dependencias de Python desde el directorio principal del repositorio:

   ```cmd
   py -m pip install -r requirements.txt
   ```

6. Ejecutar el script de exploración:

   ```cmd
   py scripts\01_exploracion_biare.py
   ```

El script utiliza la base integrada local como entrada y genera los archivos de resultados agregados y las visualizaciones en `results/exploracion_automatica/`.

Los microdatos y la base integrada deben permanecer en el entorno local del investigador. No deben incorporarse a los commits ni a las publicaciones del repositorio.
