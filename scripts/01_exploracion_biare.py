# LABORATORIO DE INVESTIGACIÓN
# Exploración de microdatos BIARE 2024
# Proyecto: Felicidad, salud mental y política pública en México

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------------------
# 1. LOCALIZAR LA BASE DE DATOS
# --------------------------------------------------

nombre_base = "biare_personas_integrada_diseno_1124.csv"
carpeta = Path(__file__).resolve().parent

rutas_posibles = [
    carpeta / nombre_base,
    carpeta.parent / nombre_base,
    carpeta.parent / "data" / "processed" / nombre_base,
    carpeta.parent.parent / "data" / "processed" / nombre_base
]

ruta_base = next((ruta for ruta in rutas_posibles if ruta.exists()), None)

if ruta_base is None:
    raise FileNotFoundError(
        f"No se encontró la base de datos: {nombre_base}"
    )

# --------------------------------------------------
# 2. LEER Y DESCRIBIR LA BASE
# --------------------------------------------------

datos = pd.read_csv(ruta_base)

print("LABORATORIO BIARE 2024")
print("--------------------------------")
print("Base cargada correctamente")
print("Registros:", datos.shape[0])
print("Variables:", datos.shape[1])

# --------------------------------------------------
# 3. PREPARAR RESULTADOS
# --------------------------------------------------

variables = (
    ["P1", "P2"]
    + [f"P3_{i}" for i in range(1, 12)]
    + [f"P4_{i}" for i in range(1, 11)]
    + [f"P5_{i}" for i in range(1, 13)]
)

variables = [v for v in variables if v in datos.columns]

factor = pd.to_numeric(datos["FAC_MOD"], errors="coerce")

resultados = []

for variable in variables:
    valores = pd.to_numeric(datos[variable], errors="coerce")

    validos = valores.notna() & factor.notna() & (factor > 0)

    media_ponderada = (
        (valores[validos] * factor[validos]).sum()
        / factor[validos].sum()
        if validos.any()
        else float("nan")
    )

    resultados.append({
        "variable": variable,
        "registros_validos": int(valores.notna().sum()),
        "datos_faltantes": int(valores.isna().sum()),
        "media_simple": valores.mean(),
        "media_ponderada_FAC_MOD": media_ponderada
    })

tabla = pd.DataFrame(resultados)

# --------------------------------------------------
# 4. CREAR CARPETA DE RESULTADOS
# --------------------------------------------------

if ruta_base.parent == carpeta:
    salida = carpeta / "resultados_script"
else:
    salida = carpeta.parent / "results" / "exploracion_automatica"

salida.mkdir(parents=True, exist_ok=True)

tabla.to_csv(
    salida / "estadisticas_descriptivas.csv",
    index=False,
    encoding="utf-8-sig"
)

# --------------------------------------------------
# 5. GENERAR GRÁFICAS
# --------------------------------------------------

grupos = {
    "eudaimonia": [f"P3_{i}" for i in range(1, 11)],
    "afectos_positivos": [f"P4_{i}" for i in range(1, 6)],
    "afectos_negativos": [f"P4_{i}" for i in range(6, 11)],
    "satisfaccion_ambitos": [v for v in variables if v.startswith("P5_")]
}

for nombre, grupo in grupos.items():
    datos_grafica = tabla[tabla["variable"].isin(grupo)]

    plt.figure(figsize=(11, 6))
    plt.bar(
        datos_grafica["variable"],
        datos_grafica["media_ponderada_FAC_MOD"]
    )
    plt.title(f"Resultados BIARE 2024: {nombre}")
    plt.ylabel("Media ponderada")
    plt.xlabel("Variable")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(salida / f"{nombre}.png", dpi=300)
    plt.close()

# Gráfica de satisfacción con la vida

p1 = datos["P1"].pipe(pd.to_numeric, errors="coerce")
peso = factor

validos = p1.notna() & peso.notna() & (peso > 0)

plt.figure(figsize=(9, 5))
plt.hist(
    p1[validos],
    bins=11,
    weights=peso[validos]
)
plt.title("Satisfacción con la vida - BIARE 2024")
plt.xlabel("Respuesta P1")
plt.ylabel("Frecuencia ponderada")
plt.tight_layout()
plt.savefig(salida / "satisfaccion_vida.png", dpi=300)
plt.close()

# --------------------------------------------------
# 6. FINALIZAR
# --------------------------------------------------

print("--------------------------------")
print("Análisis terminado correctamente.")
print("Resultados guardados en:", salida)
print("--------------------------------")
