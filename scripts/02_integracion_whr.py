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

    mexico = data.loc[data["country"].str.casefold().eq("mexico")].copy()
    if mexico.empty:
        raise ValueError("La fuente no contiene observaciones para Mexico.")

    mexico = mexico.sort_values(["report_year", "year"]).reset_index(drop=True)
    if mexico["report_year"].duplicated().any():
        raise ValueError("Hay más de una observación de México para una misma edición.")

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "figures").mkdir(parents=True, exist_ok=True)
    mexico.to_csv(MEXICO_CSV, index=False, encoding="utf-8-sig", float_format="%.3f")

    # Ranking: un número menor representa una mejor posición.
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.plot(mexico["report_year"], mexico["rank"], marker="o", linewidth=2)
    ax.invert_yaxis()
    ax.set_title("México en el ranking del World Happiness Report")
    ax.set_xlabel("Edición del informe")
    ax.set_ylabel("Posición mundial (1 = mejor posición)")
    ax.set_xticks(mexico["report_year"].astype(int))
    ax.tick_params(axis="x", rotation=45)
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(RANK_FIG, dpi=200)
    plt.close(fig)

    # Puntuación de evaluación de vida (escala 0–10).
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.plot(mexico["report_year"], mexico["life_evaluation"], marker="o", linewidth=2)
    ax.set_title("Evaluación de vida de México — World Happiness Report")
    ax.set_xlabel("Edición del informe")
    ax.set_ylabel("Promedio de evaluación de vida (0–10)")
    ax.set_xticks(mexico["report_year"].astype(int))
    ax.tick_params(axis="x", rotation=45)
    ax.grid(True, alpha=0.3)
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
