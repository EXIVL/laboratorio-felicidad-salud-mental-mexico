# Datos procesados

Esta carpeta contiene documentación metodológica relacionada con el procesamiento de los microdatos del Módulo de Bienestar Autorreportado (BIARE) del INEGI, correspondientes a noviembre de 2024.

## Procesamiento realizado

El trabajo de integración contempló:

- Vinculación de las bases de personas y cuestionario.
- Incorporación de información de vivienda y variables de diseño muestral.
- Normalización de identificadores para realizar los cruces.
- Revisión de registros duplicados y correspondencia entre bases.
- Construcción local de una base integrada para el análisis descriptivo.

## Archivos disponibles

- `METODOLOGIA_INTEGRACION.md`: documenta el procedimiento de integración, las decisiones técnicas y las limitaciones metodológicas.

La base integrada y los microdatos originales no se distribuyen en este repositorio. Se conservan exclusivamente en el entorno local de investigación.

## Consideraciones metodológicas y de protección de datos

Los procedimientos deben conservar la trazabilidad respecto de las fuentes originales, sus diccionarios y la documentación del INEGI.

Los resultados descriptivos no deben confundirse con estimaciones de varianza ajustadas al diseño muestral. La reproducción de errores estándar e intervalos de confianza requiere disponer de la información completa del diseño.

El repositorio publica documentación, código y resultados agregados, no registros individuales ni bases integradas que contengan microdatos.