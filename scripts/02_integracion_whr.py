"""
Seguimiento histórico del World Happiness Report (WHR).

Usa el conjunto de datos derivado de la Figura 2.1 del WHR 2026.
No calcula rankings propios: conserva las posiciones publicadas en la fuente.
"""
from pathlib import Path
import argparse
import urllib.request

import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "whr" / "ranking_mundial_2011_2025.csv"
OUT = ROOT / "results" / "whr"
MEXICO_CSV = OUT / "mexico_serie_historica.csv"
RANK_FIG = OUT / "figures" / "mexico_ranking_historico.png"
SCORE_FIG = OUT / "figures" / "mexico_puntuacion_historica.png"
URL = "https://raw.githubusercontent.com/datasets/world-happiness-report/main/data/happiness.csv"

REQUIRED = {"year", "report_year", "rank", "country", "life_evaluation"}

def main():
    parser = argparse.ArgumentParser(description="Genera la serie histórica del WHR para México.")
    parser.add_argument("--actualizar-fuente", action="store_true",
                        help="Descarga la versión más reciente del conjunto derivado de WHR.")
    args = parser.parse_args()

    if args.actualizar_fuente:
        SOURCE.parent.mkdir(parents=True, exist_ok=True)
        request = urllib.request.Request(URL, headers={"User-Agent": "Laboratorio-Felicidad-Mexico/1.0"})
        with urllib.request.urlopen(request, timeout=60) as response:
            SOURCE.write_bytes(response.read())
        print(f"Fuente actualizada: {SOURCE}")

    if not SOURCE.exists():
        raise FileNotFoundError(
            f"No se encontró {SOURCE}. Coloca ahí el CSV histórico o ejecuta "
            "'py scripts/02_integracion_whr.py --actualizar-fuente'."
        )

    data = pd.read_csv(SOURCE)
    missing = REQUIRED - set(data.columns)
    if missing:
        raise ValueError(f"Faltan columnas obligatorias en la fuente: {sorted(missing)}")

    data["country"] = data["country"].astype(str).str.strip()
    data["year"] = pd.to_numeric(data["year"], errors="coerce")
    data["report_year"] = pd.to_numeric(data["report_year"], errors="coerce")
    data["rank"] = pd.to_numeric(data["rank"], errors="coerce")
    data["life_evaluation"] = pd.to_numeric(data["life_evaluation"], errors="coerce")
    for column in ("lower_95", "upper_95"):
        if column in data.columns:
            data[column] = pd.to_numeric(data[column], errors="coerce")

    mexico = data.loc[data["country"].str.casefold().eq("mexico")].copy()
    if mexico.empty:
        raise ValueError("La fuente no contiene observaciones para Mexico.")

    if {"lower_95", "upper_95"}.issubset(mexico.columns):
        has_lower = mexico["lower_95"].notna()
        has_upper = mexico["upper_95"].notna()
        if not has_lower.equals(has_upper):
            raise ValueError("Hay intervalos de confianza incompletos para México.")
        available = has_lower & has_upper
        if (mexico.loc[available, "lower_95"] > mexico.loc[available, "upper_95"]).any():
            raise ValueError("Hay intervalos de confianza con límites invertidos para México.")

    mexico = mexico.sort_values(["report_year", "year"]).reset_index(drop=True)
    if mexico["report_year"].duplicated().any():
        raise ValueError("Hay más de una observación de México para una misma edición.")

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "figures").mkdir(parents=True, exist_ok=True)
    mexico.to_csv(MEXICO_CSV, index=False, encoding="utf-8-sig", float_format="%.3f")

    # Ranking: un número menor representa una mejor posición.
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.plot(mexico["report_year"], mexico["rank"], marker="o", linewidth=2.2, markersize=6, label="México")
    ax.set_ylim(50, 1)
    ax.set_title("México en el ranking mundial de felicidad (2012-2026)", fontsize=14, pad=16)
    ax.set_xlabel("Edición del World Happiness Report")
    ax.set_ylabel("Posición mundial (1 = mejor posición)")
    ax.set_xticks(mexico["report_year"].astype(int))
    ax.tick_params(axis="x", rotation=45)
    ax.grid(True, alpha=0.3)

    puntos = [
        (mexico.iloc[0], "2012: inicio", (0, 12)),
        (mexico.loc[mexico["rank"].idxmax()], "2022: puesto 46", (0, -18)),
        (mexico.loc[mexico["rank"].idxmin()], "2025: puesto 10", (0, -18)),
        (mexico.iloc[-1], "2026: puesto 12", (0, 12)),
    ]
    for fila, etiqueta, desplazamiento in puntos:
        ax.annotate(etiqueta, (fila["report_year"], fila["rank"]), xytext=desplazamiento, textcoords="offset points", ha="center", fontsize=8)

    ax.text(0.01, 0.02, "La posición es relativa: el número de países participantes varía entre ediciones.", transform=ax.transAxes, fontsize=8)
    fig.tight_layout()
    fig.savefig(RANK_FIG, dpi=200)
    plt.close(fig)

    # Puntuación de evaluación de vida e intervalos de confianza (escala 0-10).
    fig, ax = plt.subplots(figsize=(11, 6))
    grupos = (mexico["report_year"].diff().fillna(1) > 1).cumsum()
    for i, (_, segmento) in enumerate(mexico.groupby(grupos)):
        ax.plot(segmento["report_year"], segmento["life_evaluation"], marker="o", linewidth=2, color="C0",
                label="Evaluación de vida" if i == 0 else None)
    if {"lower_95", "upper_95"}.issubset(mexico.columns):
        available = mexico["lower_95"].notna() & mexico["upper_95"].notna()
        interval_data = mexico.loc[available]
        if not interval_data.empty:
            yerr = [
                interval_data["life_evaluation"] - interval_data["lower_95"],
                interval_data["upper_95"] - interval_data["life_evaluation"],
            ]
            ax.errorbar(interval_data["report_year"], interval_data["life_evaluation"], yerr=yerr, fmt="none", capsize=4, linewidth=1.2, label="Intervalo de confianza del 95 %")
    ax.set_ylim(0, 10)
    ax.set_title("Evaluación de vida de México (2012-2026)", fontsize=14, pad=16)
    ax.set_xlabel("Edición del World Happiness Report")
    ax.set_ylabel("Promedio de evaluación de vida (escala 0-10)")
    ax.set_xticks(mexico["report_year"].astype(int))
    ax.tick_params(axis="x", rotation=45)
    ax.grid(True, alpha=0.3)
    ultima = mexico.iloc[-1]
    ax.annotate(f"2026: {ultima[chr(108)+chr(105)+chr(102)+chr(101)+chr(95)+chr(101)+chr(118)+chr(97)+chr(108)+chr(117)+chr(97)+chr(116)+chr(105)+chr(111)+chr(110)]:.3f}", (ultima["report_year"], ultima["life_evaluation"]), xytext=(-12, 14), textcoords="offset points", ha="right", fontsize=9)
    ax.text(0.01, 0.02, "Los intervalos de confianza del 95 % se muestran solo para los años disponibles.", transform=ax.transAxes, fontsize=8)
    ax.legend()
    fig.tight_layout()

    fig.savefig(SCORE_FIG, dpi=200)
    plt.close(fig)

    latest = mexico.iloc[-1]
    print(f"Observaciones de México: {len(mexico)}")
    print(f"Última edición: {int(latest['report_year'])}")
    print(f"Posición: {int(latest['rank'])}; evaluación de vida: {latest['life_evaluation']:.3f}")
    print(f"CSV: {MEXICO_CSV}")
    print(f"Gráficas: {RANK_FIG} y {SCORE_FIG}")

if __name__ == "__main__":
    main()
