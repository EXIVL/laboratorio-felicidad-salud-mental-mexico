# Metodología de integración de microdatos BIARE 2024

## 1. Fuente de información

Se utilizaron los microdatos públicos del Módulo de Bienestar Autorreportado (BIARE) del INEGI, correspondientes a noviembre de 2024:

- `biare_cb_1124`: cuestionario BIARE.
- `biare_cs_1124`: cuestionario sociodemográfico.
- `biare_viv_1124`: información de vivienda y variables relacionadas con el diseño muestral.

## 2. Integración de registros

La integración se realizó mediante las siguientes claves:

`PER`, `N_ENT`, `FOL`, `ENT`, `CON`, `V_SEL`, `N_HOG`, `H_MUD` y `N_REN`.

Se verificó que los 1,999 registros del cuestionario BIARE correspondieran a los 1,999 registros de personas seleccionadas en la base sociodemográfica.

## 3. Vinculación con la base de vivienda

Se identificó una discrepancia inicial en el formato de la variable `ENT`, relacionada con la conservación de ceros a la izquierda.

Para resolverla se normalizó el identificador mediante un formato de dos dígitos. Después de esta corrección se consiguió vincular la totalidad de los 1,999 registros con la información de vivienda.

## 4. Variables de diseño recuperadas

Se incorporaron las variables:

- `UPM`: unidad primaria de muestreo.
- `AREA`: campo exclusivo del sistema.
- `TIPO`: tipo de selección de vivienda.
- `FACTOR`: factor de expansión de vivienda.

La base integrada también conserva los factores de expansión correspondientes a los módulos.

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

## 7. Criterio de reproducibilidad

Se conservaron los archivos originales y se generó una base integrada independiente para evitar modificar las fuentes primarias.

Los resultados derivados deben poder rastrearse hasta los microdatos y las claves de integración aquí descritas.
