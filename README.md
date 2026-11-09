# Felicidad, bienestar subjetivo y salud mental en México

## Laboratorio de investigación y análisis de datos

**Investigador:** José Eduardo Lazo Vela  
**País:** México  
**Fuente estadística principal:** Instituto Nacional de Estadística y Geografía (INEGI)  
**Base de análisis:** Módulo de Bienestar Autorreportado (BIARE), noviembre de 2024.

---

## 1. Presentación

Este repositorio reúne un proyecto de investigación documental y cuantitativa sobre felicidad, bienestar subjetivo y malestar social en México.

El objetivo es construir un espacio reproducible de análisis de información estadística pública para examinar cómo se mide y distribuye el bienestar autorreportado, así como explorar sus relaciones con las condiciones sociales y culturales.

El proyecto parte de una perspectiva crítica de la bioética y las ciencias sociales, interesada en las formas contemporáneas de producción, medición y gobierno de la felicidad.

## 2. Objetivo general

Analizar las dimensiones del bienestar subjetivo registradas por el INEGI mediante el módulo BIARE de noviembre de 2024, documentando los procedimientos de integración, ponderación, validación y visualización de los microdatos.

## 3. Fuente de información

Se utilizan los microdatos públicos del BIARE correspondientes a noviembre de 2024:

- Base de cuestionario BIARE.
- Base sociodemográfica.
- Base de vivienda.

También se consulta la documentación metodológica y los indicadores oficiales publicados por el INEGI.

## 4. Procesamiento de datos

Se realizó:

1. Revisión de las bases originales.
2. Identificación de variables y claves de integración.
3. Vinculación de registros mediante identificadores comunes.
4. Normalización de identificadores territoriales.
5. Integración de información sociodemográfica y de vivienda.
6. Incorporación de variables relacionadas con el diseño muestral.
7. Cálculo de estadísticos descriptivos simples y ponderados.
8. Elaboración de gráficas y validaciones con cifras oficiales.

La base integrada definitiva contiene 1,999 registros y 67 variables.

## 5. Resultados

El análisis descriptivo identifica diferencias entre los ámbitos personales y los ámbitos colectivos de satisfacción.

Entre los resultados ponderados destacan:

- Vivienda: 8.79.
- Relaciones personales: 8.73.
- Actividad principal: 8.70.
- Logros: 8.66.
- Ciudad: 7.24.
- País: 6.95.
- Seguridad ciudadana: 5.45.

Estos resultados son descriptivos y no permiten establecer relaciones causales.

## 6. Validación estadística

Se comparó el cálculo ponderado de P1 con el indicador publicado por el INEGI para el cuarto trimestre de 2024.

La proximidad de ambos valores constituye una validación favorable del procedimiento de integración y ponderación para ese indicador.

La equivalencia conceptual entre P1 y el indicador oficial requiere confirmación documental adicional.

## 7. Limitaciones metodológicas

La documentación del INEGI describe un diseño probabilístico, estratificado y por conglomerados.

Sin embargo, los microdatos públicos utilizados no contienen una variable explícita que identifique el estrato muestral de cada UPM.

Por esta razón, los resultados presentados no incluyen todavía errores estándar ni intervalos de confianza calculados para todas las variables bajo el diseño complejo.

Se encuentra pendiente obtener del INEGI la correspondencia oficial entre UPM y estratos.

## 8. Estructura del repositorio

```text
data/
  processed/
results/
figures/
```

- `data/processed/`: bases integradas y documentación del procesamiento.
- `results/`: resultados descriptivos y validaciones.
- `figures/`: visualizaciones del análisis.

## 9. Perspectiva de investigación

El proyecto se inscribe en una línea de investigación crítica sobre la felicidad como problema público, la cultura terapéutica, la medicalización de la vida y las formas contemporáneas de gobierno del bienestar.

Entre sus referentes teóricos se encuentran los trabajos de Ashley Frawley, William Davies, Eva Illouz, Edgar Cabanas, Barbara Ehrenreich y Michel Foucault.

Los indicadores de bienestar subjetivo no se consideran diagnósticos clínicos de salud mental.

## 10. Reproducibilidad y ética

El proyecto utiliza información estadística pública y no busca identificar a las personas participantes.

Se procura conservar la trazabilidad de las fuentes, distinguir los datos originales de los procesados y documentar las decisiones metodológicas.

Los resultados deben interpretarse considerando el alcance de la muestra y las limitaciones del diseño estadístico.

## 11. Autoría

**José Eduardo Lazo Vela**

ORCID: https://orcid.org/0009-0003-2110-8520

GitHub: https://github.com/EXIVL
