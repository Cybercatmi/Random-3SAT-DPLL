
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ============================================================
# CONFIGURACION
# ============================================================

# Colores: puedes modificarlos usando codigos hexadecimales
COLOR_SAT = "#00A5CF"       
COLOR_UNSAT = "#004E64"     
COLOR_PROMEDIO = "#00A5CF"  
COLOR_MEDIANA = "#004E64"   

# Archivos y carpetas
ARCHIVO_CSV = Path(__file__).with_name("results_final_clean.csv")
CARPETA_SALIDA = Path(__file__).with_name("graficos")

CARPETA_SALIDA.mkdir(exist_ok=True)


# ============================================================
# ESTILO GENERAL
# ============================================================

sns.set_theme(
    style="whitegrid",
    context="notebook",
    font_scale=1.05
)

plt.rcParams.update({
    "figure.dpi": 130,
    "savefig.dpi": 300,
    "axes.titleweight": "bold",
    "axes.labelcolor": "#333333",
    "text.color": "#292929",
    "font.family": "DejaVu Sans",
})


# ============================================================
# LECTURA DE DATOS
# ============================================================

if not ARCHIVO_CSV.exists():
    raise FileNotFoundError(
        "No se encontro results_final_clean.csv. "
        "Dejalo en la misma carpeta que este script."
    )

df = pd.read_csv(ARCHIVO_CSV)

columnas_necesarias = {"alpha", "status", "time_seconds"}
faltantes = columnas_necesarias - set(df.columns)

if faltantes:
    raise ValueError(
        f"Faltan columnas en el CSV: {sorted(faltantes)}"
    )

df["alpha"] = pd.to_numeric(df["alpha"], errors="raise")
df["time_ms"] = (
    pd.to_numeric(df["time_seconds"], errors="raise") * 1000
)

alphas = sorted(df["alpha"].unique())
labels = [f"{a:.2f}" for a in alphas]


# ============================================================
# RESUMEN DE LOS DATOS
# ============================================================

conteos = (
    df.groupby(["alpha", "status"])
      .size()
      .unstack(fill_value=0)
      .reindex(alphas, fill_value=0)
)

tiempos = (
    df.groupby("alpha")["time_ms"]
      .agg(
          promedio="mean",
          mediana="median"
      )
      .reindex(alphas)
)


# ============================================================
# GRAFICO 1: INSTANCIAS SAT Y UNSAT
# ============================================================

fig, ax = plt.subplots(figsize=(9, 5.2))

x = list(range(len(alphas)))

sat = (
    conteos["SAT"]
    if "SAT" in conteos.columns
    else pd.Series(0, index=alphas)
)

unsat = (
    conteos["UNSAT"]
    if "UNSAT" in conteos.columns
    else pd.Series(0, index=alphas)
)

# Barras apiladas
ax.bar(
    x,
    sat,
    label="SAT",
    color=COLOR_SAT,
    width=0.68
)

ax.bar(
    x,
    unsat,
    bottom=sat,
    label="UNSAT",
    color=COLOR_UNSAT,
    width=0.68
)

# Etiquetas dentro de las barras
for i, (s, u) in enumerate(zip(sat, unsat)):

    ax.text(
        i,
        s / 2,
        str(int(s)),
        ha="center",
        va="center",
        color="#292929",
        fontsize=9,
        fontweight="bold"
    )

    if u > 0:
        ax.text(
            i,
            s + u / 2,
            str(int(u)),
            ha="center",
            va="center",
            color="white",
            fontsize=9,
            fontweight="bold"
        )

ax.set_xticks(x, labels)

ax.set_xlabel(r"Razón cláusulas/variables ($\alpha=m/N$)")
ax.set_ylabel("Número de instancias")

ax.set_title(
    "Distribución de instancias SAT y UNSAT por densidad"
)

ax.legend(
    frameon=False,
    ncol=2,
    loc="upper left"
)

ax.set_ylim(
    0,
    max((sat + unsat).max() * 1.15, 1)
)

sns.despine(ax=ax)

fig.tight_layout()

fig.savefig(
    CARPETA_SALIDA / "01_sat_unsat_por_alpha.png",
    bbox_inches="tight"
)

plt.close(fig)


# ============================================================
# GRAFICO 2: TIEMPO PROMEDIO Y MEDIANO
# ============================================================

fig, ax = plt.subplots(figsize=(9, 5.2))

# Dos barras por cada valor de alpha
ax.bar(
    [i - 0.19 for i in x],
    tiempos["promedio"],
    width=0.36,
    label="Promedio",
    color=COLOR_PROMEDIO
)

ax.bar(
    [i + 0.19 for i in x],
    tiempos["mediana"],
    width=0.36,
    label="Mediana",
    color=COLOR_MEDIANA
)

# Valores sobre las barras
for i, (mean, median) in enumerate(
    zip(tiempos["promedio"], tiempos["mediana"])
):

    ax.text(
        i - 0.19,
        mean + 1.0,
        f"{mean:.1f}",
        ha="center",
        va="bottom",
        fontsize=8
    )

    ax.text(
        i + 0.19,
        median + 1.0,
        f"{median:.1f}",
        ha="center",
        va="bottom",
        fontsize=8
    )

ax.set_xticks(x, labels)

ax.set_xlabel(r"Razón cláusulas/variables ($\alpha=m/N$)")
ax.set_ylabel("Tiempo de ejecución (ms)")

ax.set_title(
    "Tiempo de ejecución de DPLL según densidad"
)

ax.legend(
    frameon=False,
    ncol=2
)

ax.set_ylim(
    0,
    max(tiempos.max().max() * 1.2, 1)
)

sns.despine(ax=ax)

fig.tight_layout()

fig.savefig(
    CARPETA_SALIDA / "02_tiempos_por_alpha.png",
    bbox_inches="tight"
)

plt.close(fig)


# ============================================================
# EXPORTAR TABLA RESUMEN
# ============================================================

resumen = conteos.copy()

resumen["tiempo_promedio_ms"] = tiempos["promedio"]
resumen["tiempo_mediano_ms"] = tiempos["mediana"]

resumen.to_csv(
    CARPETA_SALIDA / "resumen_por_alpha.csv",
    index_label="alpha"
)


# ============================================================
# FINAL
# ============================================================

print("\n¡Graficos generados correctamente!")
print(f"Archivos guardados en: {CARPETA_SALIDA.resolve()}")
print("\nResumen de resultados:")
print(resumen)
