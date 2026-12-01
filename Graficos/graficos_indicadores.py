from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 1. CARGA Y PREPARACIÓN DE DATOS
# ==========================================
BASE_DIR = Path(__file__).resolve().parent.parent
ruta_indicadores = BASE_DIR / "datos_originales" / "indicadores_calidad_edeeste(in).csv"
ruta_averias = BASE_DIR / "datos_limpios" / "averias_zona_este_limpias.csv"

indicadores = pd.read_csv(ruta_indicadores, sep=";")
averias = pd.read_csv(ruta_averias)

# Noviembre y diciembre de 2026 no tienen datos reales (se pasan a NA)
condicion = (averias["anio"] == 2026) & (averias["mes_numero"] >= 11)
averias.loc[condicion, "cantidad_averias"] = pd.NA

# Ordenar cronológicamente los indicadores
meses = {
    "enero": 1, "febrero": 2, "marzo": 3, "abril": 4,
    "mayo": 5, "junio": 6, "julio": 7, "agosto": 8,
    "septiembre": 9, "octubre": 10, "noviembre": 11, "diciembre": 12
}
indicadores["mes_numero"] = indicadores["mes"].str.lower().str.strip().map(meses)
indicadores = indicadores.sort_values(["anio", "mes_numero"]).reset_index(drop=True)
indicadores["periodo"] = (
    indicadores["mes"].str.capitalize().str[:3] + " " + indicadores["anio"].astype(str)
)

# Cruce de averías e indicadores (para la Pregunta 10)
resumen_averias = (
    averias.groupby(["anio", "mes_numero", "mes"])
    .agg(total_averias=("cantidad_averias", lambda x: x.sum(min_count=1)))
    .reset_index()
)
comparacion = pd.merge(
    indicadores,
    resumen_averias,
    on=["anio", "mes_numero", "mes"],
    how="inner"
).sort_values(["anio", "mes_numero"])


# ==========================================
# PREGUNTA 6: Evolución del SAIFI
# ==========================================
fig, ax = plt.subplots(figsize=(11, 6))
ax.plot(
    indicadores["periodo"],
    indicadores["SAIFI_interrupciones_por_cliente"],
    color="#2b5c8f",
    marker="o",
    linewidth=2
)

for x, y in zip(indicadores["periodo"], indicadores["SAIFI_interrupciones_por_cliente"]):
    ax.annotate(f"{y:.2f}", (x, y), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=9)

ax.set_title("Frecuencia de Interrupciones por Cliente (SAIFI) - EDEESTE", fontsize=14, fontweight="bold")
ax.set_xlabel("Periodo (Mes y Año)")
ax.set_ylabel("Interrupciones por Cliente")
ax.grid(axis="y", linestyle="--", alpha=0.5)
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()


# ==========================================
# PREGUNTA 7: Meses con mayor SAIDI
# ==========================================
saidi_ordenado = indicadores.sort_values("SAIDI_horas_por_cliente", ascending=True)

fig, ax = plt.subplots(figsize=(10, 6))
barras = ax.barh(
    saidi_ordenado["periodo"],
    saidi_ordenado["SAIDI_horas_por_cliente"],
    color="#2b5c8f"
)

ax.bar_label(barras, padding=4, fmt="%.2f h")
ax.set_title("Duración Acumulada de Interrupciones por Cliente (SAIDI)", fontsize=14, fontweight="bold")
ax.set_xlabel("Horas por Cliente")
ax.set_ylabel("Periodo (Mes y Año)")
ax.set_xlim(0, saidi_ordenado["SAIDI_horas_por_cliente"].max() * 1.15)
ax.grid(axis="x", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()


# ==========================================
# PREGUNTA 8: Duración promedio por interrupción (CAIDI)
# ==========================================
caidi_promedio = indicadores["CAIDI_horas_por_interrupcion"].mean()

fig, ax = plt.subplots(figsize=(11, 6))
barras = ax.bar(
    indicadores["periodo"],
    indicadores["CAIDI_horas_por_interrupcion"],
    color="#2b5c8f"
)

ax.axhline(
    caidi_promedio,
    color="#d62728",
    linestyle="--",
    linewidth=2,
    label=f"Promedio general: {caidi_promedio:.2f} h ({caidi_promedio * 60:.0f} min)"
)

ax.bar_label(barras, padding=3, fmt="%.2f")
ax.set_title("Tiempo Promedio de Duración por Interrupción (CAIDI)", fontsize=14, fontweight="bold")
ax.set_xlabel("Periodo (Mes y Año)")
ax.set_ylabel("Horas por Interrupción")
ax.legend()
ax.grid(axis="y", linestyle="--", alpha=0.5)
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()


# ==========================================
# PREGUNTA 9: Disponibilidad (ASAI) vs Indisponibilidad (ASUI)
# ==========================================
fig, ax = plt.subplots(figsize=(11, 6))

ax.bar(
    indicadores["periodo"],
    indicadores["ASAI_porcentaje_disponibilidad"],
    color="#2b5c8f",
    label="Disponibilidad (ASAI %)"
)
ax.bar(
    indicadores["periodo"],
    indicadores["ASUI_porcentaje_indisponibilidad"],
    bottom=indicadores["ASAI_porcentaje_disponibilidad"],
    color="#d9534f",
    label="Indisponibilidad (ASUI %)"
)

# Etiqueta del porcentaje de indisponibilidad arriba de cada barra
for i, (asai, asui) in enumerate(zip(
    indicadores["ASAI_porcentaje_disponibilidad"],
    indicadores["ASUI_porcentaje_indisponibilidad"]
)):
    ax.text(i, 100.1, f"{asui:.2f}%", ha="center", va="bottom", fontsize=8, color="#a94442", fontweight="bold")

ax.set_ylim(94, 100.8)
ax.set_title("Disponibilidad (ASAI) e Indisponibilidad (ASUI) del Servicio Eléctrico", fontsize=14, fontweight="bold")
ax.set_xlabel("Periodo (Mes y Año)")
ax.set_ylabel("Porcentaje (%)")
ax.legend(loc="lower right")
ax.grid(axis="y", linestyle="--", alpha=0.5)
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()


# ==========================================
# PREGUNTA 10: Correlación Averías vs Indicadores
# ==========================================
columnas_indicadores = [
    "SAIFI_interrupciones_por_cliente",
    "SAIDI_horas_por_cliente",
    "CAIDI_horas_por_interrupcion",
    "ASAI_porcentaje_disponibilidad",
    "ASUI_porcentaje_indisponibilidad"
]
etiquetas_cortas = ["SAIFI", "SAIDI", "CAIDI", "ASAI", "ASUI"]

corr_pearson = comparacion[["total_averias"] + columnas_indicadores].corr(method="pearson")["total_averias"].drop("total_averias")
corr_spearman = comparacion[["total_averias"] + columnas_indicadores].corr(method="spearman")["total_averias"].drop("total_averias")

x = np.arange(len(etiquetas_cortas))
ancho = 0.35

fig, ax = plt.subplots(figsize=(10, 6))
b1 = ax.bar(x - ancho / 2, corr_pearson.values, ancho, label="Pearson", color="#2b5c8f")
b2 = ax.bar(x + ancho / 2, corr_spearman.values, ancho, label="Spearman", color="#6baed6")

ax.axhline(0, color="black", linewidth=1)
ax.bar_label(b1, padding=3, fmt="%.2f", fontsize=9)
ax.bar_label(b2, padding=3, fmt="%.2f", fontsize=9)

ax.set_ylim(-1, 1)
ax.set_xticks(x)
ax.set_xticklabels(etiquetas_cortas)
ax.set_title("Correlación entre Total Mensual de Averías e Indicadores de Calidad", fontsize=14, fontweight="bold")
ax.set_xlabel("Indicadores de Calidad")
ax.set_ylabel("Coeficiente de Correlación")
ax.legend()
ax.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()
