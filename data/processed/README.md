# Datos procesados

Esta carpeta contiene los archivos derivados del procesamiento
de los microdatos del Módulo de Bienestar Autorreportado (BIARE)
del INEGI, correspondientes a noviembre de 2024.

## Procesamiento realizado

- Integración de las bases de personas y cuestionario.
- Vinculación con la información de vivienda y diseño muestral.
- Normalización de identificadores para realizar los cruces.
- Revisión de registros duplicados y correspondencia entre bases.
- Construcción de una base integrada para el análisis descriptivo.

## Archivos principales

- `biare_personas_integrada_diseno_1124.csv`: base integrada definitiva para el análisis, con variables de personas, cuestionario, vivienda y diseño muestral.
- `METODOLOGIA_INTEGRACION.md`: documentación del procedimiento de integración, las decisiones técnicas y las limitaciones metodológicas.

## Consideraciones

Los archivos procesados deben conservar la trazabilidad
respecto de las bases originales y sus diccionarios.

Los resultados descriptivos no deben confundirse con
estimaciones de varianza ajustadas al diseño muestral.
La identificación de los estratos de selección permanece
pendiente de confirmación documental por parte del INEGI.
