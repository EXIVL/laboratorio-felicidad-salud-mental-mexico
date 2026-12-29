
# LABORATORIO DE INVESTIGACIÓN
# Exploración descriptiva de microdatos BIARE 2024
# Felicidad, salud mental y política pública en México

from pathlib import Path
import argparse

import pandas as pd
import matplotlib.pyplot as plt


# --------------------------------------------------
# 1. CONFIGURACIÓN
# --------------------------------------------------

NOMBRE_BASE = "biare_personas_integrada_diseno_1124.csv"

parser = argparse.ArgumentParser(
    description="Exploración descriptiva de BIARE 2024."
)
parser.add_argument(
    "base",
    nargs="?",
    help="Ruta local de la base integrada BIARE."
)
args = parser.parse_args()

carpeta_script = Path(__file__).resolve().parent
carpeta_proyecto = carpeta_script.parent

if args.base:
    ruta_base = Path(args.base).expanduser().resolve()
else:
    ruta_base = (
        carpeta_proyecto / "data" / "processed" / NOMBRE_BASE
    )

if not ruta_base.is_file():
    raise FileNotFoundError(
        "No se encontró la base integrada.\n"
        "Indica su ruta al ejecutar el script."
    )


# --------------------------------------------------
# 2. CARGA Y VALIDACIÓN
# --------------------------------------------------

datos = pd.read_csv(
    ruta_base,
    encoding="utf-8-sig"
)

variables_p3 = [f"P3_{i}" for i in range(1, 12)]
variables_p4 = [f"P4_{i}" for i in range(1, 11)]
variables_p5 = [f"P5_{i}" for i in range(1, 13)]

variables = (
    ["P1", "P2"]
    + variables_p3
    + variables_p4
    + variables_p5
)

requeridas = variables + ["FAC_MOD"]

faltantes = [
    variable for variable in requeridas
    if variable not in datos.columns
]

if faltantes:
    raise ValueError(
        f"Faltan variables necesarias: {faltantes}"
    )

factor = pd.to_numeric(
    datos["FAC_MOD"],
    errors="coerce"
)

if factor.isna().any() or (factor <= 0).any():
    raise ValueError(
        "FAC_MOD contiene valores faltantes, "
        "no numéricos o no positivos."
    )

for variable in variables:
    datos[variable] = pd.to_numeric(
        datos[variable],
        errors="coerce"
    )

print("LABORATORIO BIARE 2024")
print("--------------------------------")
print("Base cargada correctamente.")
print("Registros:", len(datos))
print("Variables:", len(datos.columns))
print("Factor de expansión: FAC_MOD")


# --------------------------------------------------
# 3. ESTADÍSTICAS DESCRIPTIVAS POR VARIABLE
# --------------------------------------------------

resultados = []

for variable in variables:

    valores = datos[variable]
    validos = valores.notna()

    media_ponderada = (
        (valores[validos] * factor[validos]).sum()
        / factor[validos].sum()
        if validos.any()
        else float("nan")
    )

    resultados.append({
        "variable": variable,
        "registros_validos": int(validos.sum()),
        "datos_faltantes": int(valores.isna().sum()),
        "media_simple": valores.mean(),
        "media_ponderada_FAC_MOD": media_ponderada
    })

tabla = pd.DataFrame(resultados)


# --------------------------------------------------
# 4. INDICADORES COMPUESTOS
# --------------------------------------------------

# Promedio original: conserva la codificación de los once reactivos P3.
datos["eudaimonia_original"] = datos[variables_p3].mean(
    axis=1,
    skipna=False
)

# Operacionalización exploratoria con polaridad armonizada.
# P3_11 se invierte en la escala 0-10: 10 - P3_11.
datos["P3_11_invertido"] = 10 - datos["P3_11"]
variables_p3_armonizadas = [f"P3_{i}" for i in range(1, 11)] + ["P3_11_invertido"]
datos["eudaimonia_polaridad_armonizada"] = datos[variables_p3_armonizadas].mean(
    axis=1,
    skipna=False
)

# Afectos positivos: promedio individual de P4_1 a P4_5.
datos["afectos_positivos"] = datos[
    [f"P4_{i}" for i in range(1, 6)]
].mean(axis=1, skipna=False)

# Afectos negativos: promedio individual de P4_6 a P4_10.
datos["afectos_negativos"] = datos[
    [f"P4_{i}" for i in range(6, 11)]
].mean(axis=1, skipna=False)

# Balance afectivo: diferencia entre ambos promedios.
# Escala teórica: de -10 a +10.
datos["balance_afectivo"] = (
    datos["afectos_positivos"]
    - datos["afectos_negativos"]
)

indicadores = [
    "eudaimonia_original",
    "eudaimonia_polaridad_armonizada",
    "afectos_positivos",
    "afectos_negativos",
    "balance_afectivo"
]

resultados_compuestos = []

for indicador in indicadores:

    valores = datos[indicador]
    validos = valores.notna()

    media_ponderada = (
        (valores[validos] * factor[validos]).sum()
        / factor[validos].sum()
        if validos.any()
        else float("nan")
    )

    resultados_compuestos.append({
        "indicador": indicador,
        "registros_validos": int(validos.sum()),
        "datos_faltantes": int(valores.isna().sum()),
        "media_simple": valores.mean(),
        "media_ponderada_FAC_MOD": media_ponderada
    })

tabla_compuestos = pd.DataFrame(
    resultados_compuestos
)


# --------------------------------------------------
# 5. GUARDAR RESULTADOS AGREGADOS
# --------------------------------------------------

salida = (
    carpeta_proyecto
    / "results"
    / "exploracion_automatica"
)

salida.mkdir(parents=True, exist_ok=True)

tabla.to_csv(
    salida / "estadisticas_descriptivas.csv",
    index=False,
    encoding="utf-8-sig"
)

tabla_compuestos.to_csv(
    salida / "indicadores_compuestos.csv",
    index=False,
    encoding="utf-8-sig"
)


# --------------------------------------------------
# 6. CONFIGURACIÓN DE GRÁFICAS
# --------------------------------------------------

NOTA_METODOLOGICA = (
    "Fuente: elaboración propia con microdatos BIARE, "
    "noviembre de 2024. Medias ponderadas mediante FAC_MOD. "
    "En el promedio con polaridad armonizada, P3_11 se transforma "
    "como 10 - P3_11 por decisión operativa del laboratorio; "
    "no es una transformación oficial ni una escala validada por INEGI. "
    "No se presentan errores estándar ni intervalos de confianza."
)

grupos = {
    "eudaimonia_original": {
        "variables": variables_p3,
        "titulo": "BIARE 2024: reactivos P3 en su codificación original"
    },
    "eudaimonia_polaridad_armonizada": {
        "variables": variables_p3_armonizadas,
        "titulo": "BIARE 2024: reactivos P3 con polaridad armonizada"
    },
    "afectos_positivos": {
        "variables": [f"P4_{i}" for i in range(1, 6)],
        "titulo": "BIARE 2024: valoración media de los afectos positivos"
    },
    "afectos_negativos": {
        "variables": [f"P4_{i}" for i in range(6, 11)],
        "titulo": "BIARE 2024: valoración media de los afectos negativos"
    },
    "satisfaccion_ambitos": {
        "variables": variables_p5,
        "titulo": "BIARE 2024: satisfacción media por ámbitos de vida"
    }
}

# --------------------------------------------------
# 7. GRÁFICAS DE MEDIAS PONDERADAS
# --------------------------------------------------
for nombre, configuracion in grupos.items():

    grupo = configuracion["variables"]

    tabla_grafica = tabla.set_index("variable").copy()

    if nombre == "eudaimonia_polaridad_armonizada":
        media_original = tabla_grafica.loc[
            "P3_11", "media_ponderada_FAC_MOD"
        ]
        tabla_grafica.loc[
            "P3_11", "media_ponderada_FAC_MOD"
        ] = 10 - media_original

        tabla_grafica = tabla_grafica.rename(
            index={"P3_11": "P3_11_invertido"}
        )

    datos_grafica = tabla_grafica.reindex(grupo)

    fig, ax = plt.subplots(figsize=(11, 6))

    ax.bar(
        datos_grafica.index,
        datos_grafica["media_ponderada_FAC_MOD"]
    )

    ax.set_title(configuracion["titulo"], pad=15)
    ax.set_ylabel("Media ponderada (escala de 0 a 10)")

    if nombre == "eudaimonia_original":
        ax.set_xlabel("Reactivo (P3_11 tiene polaridad inversa)")
    else:
        ax.set_xlabel("Reactivo")

    ax.set_ylim(0, 10)
    ax.set_yticks(range(0, 11, 2))
    ax.tick_params(axis="x", rotation=45)

    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)

    fig.text(
        0.01, 0.01,
        NOTA_METODOLOGICA,
        ha="left",
        fontsize=8
    )

    fig.tight_layout(rect=(0, 0.06, 1, 1))

    fig.savefig(
        salida / f"{nombre}.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)

# --------------------------------------------------
# 8. DISTRIBUCIÓN DE SATISFACCIÓN CON LA VIDA (P1)
# --------------------------------------------------

p1 = datos["P1"]
validos_p1 = p1.notna()

valores_p1 = p1[validos_p1]

if ((valores_p1 < 0) | (valores_p1 > 10)).any():
    raise ValueError(
        "P1 contiene respuestas fuera de la escala 0-10."
    )

if ((valores_p1 % 1) != 0).any():
    raise ValueError(
        "P1 contiene valores no enteros. "
        "Revisa la codificación antes de graficar."
    )

frecuencias_p1 = (
    pd.DataFrame({
        "P1": valores_p1,
        "FAC_MOD": factor[validos_p1]
    })
    .groupby("P1")["FAC_MOD"]
    .sum()
    .reindex(range(11), fill_value=0)
)

# Expresar las frecuencias expandidas en millones.
frecuencias_millones = frecuencias_p1 / 1_000_000

fig, ax = plt.subplots(figsize=(11, 6))

ax.bar(
    range(11),
    frecuencias_millones.values,
    width=0.8
)

ax.set_title(
    "BIARE 2024: distribución de la satisfacción con la vida",
    pad=15
)
ax.set_xlabel("Satisfacción actual con la vida (0-10)")
ax.set_ylabel("Frecuencia expandida (millones de personas)")
ax.set_xticks(range(11))
ax.set_xlim(-0.6, 10.6)

ax.grid(axis="y", alpha=0.25)
ax.set_axisbelow(True)

fig.text(
    0.01, 0.01,
    "Fuente: elaboración propia con microdatos BIARE, "
    "noviembre de 2024. Frecuencias calculadas como suma de "
    "FAC_MOD para cada respuesta. Se refieren al agregado urbano "
    "cubierto por el diseño del levantamiento; no representan "
    "el total nacional ni estimaciones individuales para cada ciudad. "
    "No representan el número de entrevistas ni incluyen intervalos de confianza.",
    ha="left",
    fontsize=8
)

fig.tight_layout(rect=(0, 0.06, 1, 1))

fig.savefig(
    salida / "satisfaccion_vida.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)


# --------------------------------------------------
# 9. FINALIZAR
# --------------------------------------------------

print("--------------------------------")
print("Análisis terminado correctamente.")
print("Resultados agregados guardados en:")
print(salida)
print("Gráficas generadas: 6")
print("--------------------------------")
