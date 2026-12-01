import sys
from pathlib import Path
import matplotlib.pyplot as plt

sys.path.append(str(Path(__file__).resolve().parent.parent))

from Analisis_De_Datos.analisis_de_datos import (
    averias_frecuentes,
    averias_por_provincia,
    averias_por_anio,
    averias_por_mes,
    averias_provincia_tipo,
)

#graficos
#averias frecuentes.
fig, ax = plt.subplots(figsize=(10, 6))
barras = ax.bar(averias_frecuentes.index, averias_frecuentes.values, color="#2b5c8f")

ax.bar_label(barras, padding=3, fmt="%d")
ax.set_title("Averías más frecuentes en la Zona Este", fontsize=14, fontweight="bold")
ax.set_xlabel("Tipo de Avería")
ax.set_ylabel("Cantidad de Averías")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

#averias provincia

fig, ax = plt.subplots(figsize=(10, 6))
barras = ax.barh(averias_por_provincia.index, averias_por_provincia.values, color="#2b5c8f")

ax.bar_label(barras, padding=3, fmt="%d")
ax.set_title("Provincias de la zona este con mas averias", fontsize=14, fontweight="bold")
ax.set_xlabel("Tipo de Avería")
ax.set_ylabel("Cantidad de Averías")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

#averias por anio

fig, ax = plt.subplots(figsize=(10, 6))
barras = ax.plot(averias_por_anio.index, averias_por_anio.values, color="#2b5c8f", marker="o")

# ax.bar_label(barras, padding=3, fmt="%d")
ax.set_title("Cantidad de averias por anio", fontsize=14, fontweight="bold")
ax.set_xlabel("Tipo de Avería")
ax.set_ylabel("Cantidad de Averías")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

#averias por mes

fig, ax = plt.subplots(figsize=(10, 6))
barras = ax.bar(averias_por_mes.index, averias_por_mes.values, color="#2b5c8f")

ax.bar_label(barras, padding=3, fmt="%d")
ax.set_title("Cantidad de averias por mes", fontsize=14, fontweight="bold")
ax.set_xlabel("Tipo de Avería")
ax.set_ylabel("Cantidad de Averías")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()


#tipo de averias por provincia
col_provincia = averias_provincia_tipo.columns[0]
col_tipo = averias_provincia_tipo.columns[1]
col_cantidad = averias_provincia_tipo.columns[2]

tabla_cruzada = averias_provincia_tipo.pivot(
    index=col_provincia,
    columns=col_tipo,
    values=col_cantidad
).fillna(0)


ax = tabla_cruzada.plot(kind="bar", stacked=True, figsize=(12, 7))

plt.title("Tipos de Averías Predominantes por Provincia (Zona Este)", fontsize=14, fontweight="bold")
plt.xlabel("Provincia")
plt.ylabel("Cantidad de Averías")
plt.legend(title="Tipo de Avería", bbox_to_anchor=(1.02, 1), loc="upper left")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.show()
