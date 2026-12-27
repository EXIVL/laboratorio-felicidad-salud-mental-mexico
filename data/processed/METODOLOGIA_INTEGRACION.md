# Metodología de integración de microdatos BIARE 2024

## 1. Fuente de información

Se utilizaron los microdatos públicos del Módulo de Bienestar Autorreportado (BIARE) del INEGI, correspondientes a noviembre de 2024:

- `biare_cb_1124`: cuestionario BIARE.
- `biare_cs_1124`: cuestionario sociodemográfico.
- `biare_viv_1124`: información de vivienda y variables relacionadas con el diseño muestral.

## 2. Integración de registros

La integración se realizó mediante identificadores de las bases:

`PER`, `N_ENT`, `FOL`, `ENT`, `CON`, `V_SEL`, `N_HOG`, `H_MUD` y `N_REN`.

Se verificó la correspondencia de los 1,999 registros del cuestionario BIARE con los 1,999 registros de personas seleccionadas en la base sociodemográfica.

## 3. Vinculación con la base de vivienda

Se identificó una discrepancia inicial en el formato de la variable `ENT`, relacionada con la conservación de ceros a la izquierda.

Para resolverla se normalizó el identificador mediante un formato de dos dígitos. Después de esta corrección se consiguió vincular los 1,999 registros con la información de vivienda.

## 4. Variables de ponderación y diseño muestral

La base integrada conserva las siguientes variables:

- `FAC_MOD`: factor de expansión correspondiente al módulo BIARE.
- `FACTOR`: factor de expansión de vivienda.
- `UPM`: unidad primaria de muestreo.
- `AREA`: campo exclusivo del sistema; no se utiliza como sustituto del estrato muestral.
- `TIPO`: tipo de selección de vivienda.

Para el cálculo de las medias ponderadas de los indicadores analizados se utilizó `FAC_MOD`.

Esta decisión se comprobó mediante la reproducción del indicador P1. El cálculo con `FAC_MOD` produjo una media ponderada de 8.581918119, mientras que el cálculo con `FACTOR` produjo 8.604328043.

La estimación obtenida con `FAC_MOD` coincide, al redondeo, con el valor oficial publicado por el INEGI (8.581918).

## 5. Resultado de la integración

La base final contiene:

- 1,999 registros.
- 67 variables.
- 578 UPM distintas.
- 32 códigos de área.
- Ningún registro sin identificación de UPM.

## 6. Limitaciones

La base pública no contiene una variable explícita que identifique el estrato muestral de cada UPM.

Aunque la documentación metodológica describe un diseño estratificado y por conglomerados, no se asignaron estratos por inferencia ni se utilizó `AREA` como sustituto.

Se encuentra pendiente solicitar al INEGI la correspondencia oficial entre UPM y estratos para completar la especificación del diseño complejo.

La coincidencia del indicador P1 con la cifra oficial constituye una comprobación favorable del procedimiento de ponderación para ese indicador, pero no demuestra por sí sola que todas las estimaciones tengan la misma precisión estadística.

## 7. Criterio de reproducibilidad y protección de datos

La integración se realizó a partir de copias de trabajo de los archivos originales, preservando las fuentes primarias sin modificaciones. El procedimiento permite reconstruir la vinculación de los cuestionarios mediante las claves descritas y documentar las variables utilizadas en el análisis.

La base integrada resultante contiene microdatos y se conserva exclusivamente en el entorno local de investigación. No se distribuye en este repositorio ni debe incorporarse a sus commits o publicaciones.

Para reproducir el procedimiento es necesario obtener los archivos originales y la documentación correspondiente directamente del INEGI, realizar localmente la integración y conservar un registro de las fuentes y operaciones efectuadas.

Los resultados publicados en el repositorio se limitan a documentación, código, visualizaciones y datos agregados que no permitan identificar a las personas participantes.