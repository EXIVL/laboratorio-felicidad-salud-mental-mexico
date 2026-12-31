# Laboratorio de investigación sobre felicidad y salud mental en México

**Investigador:** José Eduardo Lazo Vela  
**País:** México  
**Líneas de investigación:** felicidad, bienestar subjetivo, salud mental, bioética, filosofía y políticas públicas.

---

## 1. Presentación

Este laboratorio desarrolla investigación documental, filosófica y cuantitativa sobre la felicidad, el bienestar subjetivo y la salud mental en México.

Su propósito es examinar cómo se definen, investigan, miden y utilizan estas nociones en los ámbitos académico, científico e institucional. El proyecto combina herramientas de análisis de datos con una perspectiva crítica de la filosofía, la bioética y las ciencias sociales.

La investigación no presupone que la medición del bienestar constituya por sí misma una imposición normativa. Busca estudiar sus fundamentos, alcances, límites y posibles implicaciones éticas y políticas.

## 2. Objetivos

- Examinar las formas contemporáneas de conceptualizar y medir la felicidad y el bienestar subjetivo.
- Desarrollar análisis reproducibles a partir de fuentes oficiales y documentación pública.
- Investigar las relaciones entre bienestar subjetivo, salud mental y condiciones sociales.
- Analizar críticamente los presupuestos antropológicos, éticos y normativos presentes en los discursos sobre felicidad.
- Facilitar la trazabilidad de las fuentes, los procedimientos y los resultados.

## 3. Fuentes de información

Una de las fuentes principales de trabajo es el Módulo de Bienestar Autorreportado (BIARE) del Instituto Nacional de Estadística y Geografía (INEGI), particularmente el levantamiento de noviembre de 2024.

La documentación y los datos originales deben obtenerse directamente de la fuente oficial:

- [INEGI — Investigación sobre bienestar autorreportado (BIARE)](https://www.inegi.org.mx/investigacion/bienestar/)

Los microdatos originales se utilizan localmente para los ejercicios de procesamiento y análisis. **Este repositorio no distribuye microdatos individuales ni bases integradas a nivel de persona.**

## 4. Análisis de BIARE 2024

El trabajo inicial comprende la revisión e integración de los archivos de cuestionario básico, cuestionario de satisfacción y archivo de vivienda correspondientes al levantamiento de noviembre de 2024.

Los procedimientos incluyen:

- Revisión de estructuras, variables y diccionarios.
- Identificación y comprobación de claves de integración.
- Revisión de consistencia entre archivos.
- Exploración de indicadores de satisfacción con la vida, eudaimonía, estados afectivos y satisfacción con distintos ámbitos.
- Cálculo de estadísticas descriptivas y estimaciones ponderadas.
- Elaboración de visualizaciones y documentación metodológica.

Los resultados publicados en este repositorio son agregados. No se incluyen registros individuales.

## 5. Visualizaciones

El repositorio contiene dos colecciones de visualizaciones correspondientes a distintas etapas del análisis.

### Visualizaciones del proyecto

Estas gráficas se encuentran en `figures/`.

**Satisfacción con la vida**

![Distribución de la satisfacción con la vida](figures/grafica_satisfaccion.png)

**Satisfacción por ámbitos**

![Satisfacción por ámbitos de vida](figures/grafica_satisfaccion_ambitos.png)

**Eudaimonía**

![Indicadores de eudaimonía](figures/grafica_eudaimonia_completa.png)

**Estados afectivos**

![Estados afectivos positivos y negativos](figures/grafica_afectos_completa.png)

### Visualizaciones del análisis automatizado

El script `scripts/01_exploracion_biare.py` genera una colección adicional en `results/exploracion_automatica/`.

Incluye gráficas de satisfacción con la vida, satisfacción por ámbitos, eudaimonía y estados afectivos positivos y negativos.

La documentación y los archivos agregados correspondientes pueden consultarse en [`results/`](results/).

## 6. Alcances y limitaciones

Los resultados deben interpretarse de acuerdo con las características del levantamiento, su cobertura y la documentación metodológica disponible.

La coincidencia de una estimación puntual con un resultado oficial constituye una comprobación favorable para ese indicador, pero no demuestra por sí sola la validez de todas las estimaciones ni la reproducción completa del diseño estadístico.

En particular:

- La cobertura del ejercicio corresponde a 32 áreas urbanas y no permite extrapolar automáticamente los resultados a toda la población nacional.
- La reproducción de errores estándar e intervalos de confianza requiere información completa sobre el diseño muestral.
- Los indicadores de bienestar autorreportado no constituyen diagnósticos clínicos ni medidas directas de salud mental.
- Las asociaciones descriptivas no demuestran relaciones causales.

Estas limitaciones forman parte de la interpretación de los resultados y se documentan en los materiales del proyecto.

Para ampliar la información:

- [Documentación del análisis inicial BIARE 2024](docs/analisis_inicial_biare_2024.md)
- [Validación de resultados frente a estimaciones del INEGI](results/VALIDACION_INEGI.md)
- [Documentación de resultados](results/README.md)
- [Metodología de integración de archivos](data/processed/METODOLOGIA_INTEGRACION.md)

## 7. Perspectiva teórica y crítica

El laboratorio aborda la felicidad como un problema filosófico, ético, científico y político.

Entre sus líneas de trabajo se encuentran la genealogía de los valores, la investigación contemporánea sobre felicidad, la cultura terapéutica, la medicalización de la vida y las relaciones entre conocimiento científico y normatividad social.

El marco filosófico incluye la obra de Friedrich Nietzsche y la interpretación de *homo natura* desarrollada por Vanessa Lemm. También se consideran aportaciones de la bioética, la filosofía de la ciencia y la crítica social.

Entre los autores de referencia se encuentran Ashley Frawley, William Davies, Eva Illouz, Edgar Cabanas, Barbara Ehrenreich y Michel Foucault.

La perspectiva crítica no sustituye el análisis empírico: permite formular preguntas sobre los conceptos, los instrumentos y los usos sociales de sus resultados.

## 8. Estructura del repositorio

```text
laboratorio-felicidad-salud-mental-mexico/
│
├── data/
│   ├── metadata/       # Inventario y registro de fuentes
│   ├── processed/      # Documentación metodológica
│   └── raw/            # Instrucciones sobre fuentes originales
│
├── docs/               # Documentación y análisis
│
├── figures/            # Visualizaciones del proyecto
│
├── results/
│   ├── exploracion_automatica/  # Resultados del script
│   └── figures/                 # Documentación de visualizaciones
│
├── scripts/            # Código de procesamiento y análisis
│
├── sources.csv         # Inventario de fuentes
├── requirements.txt    # Dependencias de Python
└── README.md           # Presentación del laboratorio
```

## 9. Reproducibilidad

El proyecto busca documentar los procedimientos de trabajo para facilitar su revisión y reproducción.

Para reproducir los análisis de BIARE es necesario:

1. Obtener los archivos originales y la documentación correspondiente desde INEGI.
2. Revisar los diccionarios y las estructuras de los archivos.
3. Realizar localmente la integración de los archivos de cuestionario básico, cuestionario de satisfacción y vivienda, siguiendo la documentación metodológica del proyecto.
4. Conservar la base integrada en una ubicación local, sin incorporarla al repositorio.
5. Instalar las dependencias indicadas en `requirements.txt`.
6. Ejecutar el script desde el directorio principal del proyecto, proporcionando la ruta local de la base integrada:

```cmd
py -m pip install -r requirements.txt

py scripts/01_exploracion_biare.py "RUTA_LOCAL_DE_LA_BASE_INTEGRADA.csv"
```

El script produce resultados agregados y visualizaciones en `results/exploracion_automatica/`.

Los microdatos y la base integrada deben permanecer en el entorno local del investigador. No deben incorporarse a los commits ni a las publicaciones del repositorio.

## 10. Consideraciones éticas y protección de datos

El laboratorio adopta un criterio de minimización de datos. La publicación de resultados se limita a información agregada y documentación metodológica.

No se publican registros individuales, identificadores personales ni bases integradas a nivel de persona. Tampoco se atribuyen diagnósticos clínicos a partir de indicadores de bienestar autorreportado.

El uso de información estadística debe respetar sus condiciones de acceso, documentación y finalidad.

## 11. Autoría y contacto académico

**José Eduardo Lazo Vela**

Licenciado en Filosofía por la Universidad Nacional Autónoma de México (UNAM), Facultad de Filosofía y Letras.

- **ORCID:** https://orcid.org/0009-0003-2110-8520
- **GitHub:** https://github.com/EXIVL

Este laboratorio es un proyecto independiente de investigación académica. Sus análisis y posiciones críticas corresponden a su autor y no representan necesariamente la postura institucional de las fuentes consultadas.

## 12. Seguimiento histórico del World Happiness Report

El laboratorio incorpora una línea de seguimiento de la posición de México en el *World Happiness Report* (WHR). La base histórica reúne los registros por país y año de evaluación de la serie derivada de la Figura 2.1 del WHR 2026. Permite examinar conjuntamente la posición ordinal y la puntuación media de evaluación de vida, sin confundirlas.

- [Base histórica mundial WHR 2011–2025](data/whr/ranking_mundial_2011_2025.csv)
- [Serie histórica de México](results/whr/mexico_serie_historica.csv)
- [Metodología y criterios de comparabilidad](docs/metodologia_whr.md)
- [Script de integración y visualización](scripts/02_integracion_whr.py)

La edición del informe y el año de evaluación se conservan en variables distintas. Las posiciones son relativas al número de países incluidos en cada edición. La serie disponible corresponde a la versión retrospectiva del WHR 2026; no sustituye el archivo de cada edición original ni permite por sí sola estudiar todas las revisiones históricas. Los archivos originales y la información ampliada de Gallup no se redistribuyen en este repositorio.

**Alcance interpretativo.** La variable `life_evaluation` representa el promedio de evaluación de vida mediante la escalera de Cantril, en una escala de 0 a 10. No equivale a una medición integral de la felicidad, el bienestar en todas sus dimensiones ni la salud mental de la población mexicana. La posición en el ranking es relativa y depende también de los resultados y de la cobertura de países de cada edición; por ello, un cambio de puesto no debe interpretarse como un cambio equivalente en la puntuación. Las observaciones corresponden a los periodos de referencia descritos en la metodología y no necesariamente a una medición puntual realizada durante el año de publicación del informe.

Para reproducir el análisis, ejecutar `py scripts/02_integracion_whr.py` desde la raíz del proyecto. Para descargar la versión más reciente de la tabla derivada, ejecutar `py scripts/02_integracion_whr.py --actualizar-fuente`.

## 13. Corpus documental internacional sobre salud mental (2001–2026)

El laboratorio incorpora un catálogo bibliográfico inicial de informes, atlas, documentos técnicos y estrategias de organismos internacionales —OMS, OPS, ONU, UNICEF, OCDE y Banco Mundial— para estudiar históricamente los marcos institucionales de salud mental. El catálogo contiene metadatos y enlaces a fuentes oficiales; no redistribuye copias de los PDF. Es una selección inicial en desarrollo, no un inventario exhaustivo.

- [Presentación y criterios del corpus](reports/salud_mental_internacional/README.md)
- [Catálogo bibliográfico CSV (2001–2026)](reports/salud_mental_internacional/catalogo_informes_salud_mental_2001_2026.csv)

### Herramientas de análisis documental

- [Matriz analítica histórica 2001–2026](reports/salud_mental_internacional/matriz_analitica_preliminar_2001_2026.csv)
- [Guía de lectura comparada](reports/salud_mental_internacional/guia_lectura_comparada.md)
- [Registro de derechos y acceso](reports/salud_mental_internacional/registro_derechos_y_acceso.csv)
