import pandas as pd

from pathlib import Path

# Cargar los datos
ruta = Path(__file__).resolve().parent.parent
archivo = ruta / "datos_limpios" / "averias_zona_este_limpias.csv"

df = pd.read_csv(archivo)

# Pregunta #1 : ¿Cuáles son los tipos de averías eléctricas más frecuentes /
# en la zona Este de la República Dominicana?

averias_frecuentes = (
    df.groupby("tipo_averia")["cantidad_averias"]
    .sum()
    .sort_values(ascending=False)
)

print("AVERIAS MAS FRECUENTES EN LA ZONA ESTE DE REP. DOM\n")
print(averias_frecuentes)


# Pregunta 2 -> ¿Qué provincias registran la mayor cantidad de averías eléctricas?

averias_por_provincia = (
    df.groupby(df.columns[0])[df.columns[4]]
    .sum()
    .sort_values(ascending=False)
)

print("\nPROVINCIAS DE LA ZONA ESTE CON MAS AVERIAS\n")
print(averias_por_provincia) 

# Pregunta #3 -> ¿Cómo ha evolucionado la cantidad de averías eléctricas a lo largo de los años?

averias_por_anio = (
    df.groupby(df.columns[2])[df.columns[4]]
    .sum()
    .sort_index()
)

print("\nCANTIDAD DE AVERIAS POR ANIO:\n")
print(averias_por_anio)

# Pregunta #4 -> ¿Cuáles son los meses del año que presentan una mayor cantidad de averías eléctricas?

averias_por_mes = (
    df.groupby(df.columns[3])[df.columns[4]]
    .sum()
    .sort_values(ascending=False)
)

print("\nMESES CON MAYOR CANTIDAD DE AVERIAS:\n")
print(averias_por_mes)

# Pregunta #5 -> ¿Qué tipos de averías predominan en cada provincia de la zona Este?

averias_provincia_tipo = (
    df.groupby([df.columns[0], df.columns[1]])[df.columns[4]]
    .sum()
    .reset_index()
    .sort_values([df.columns[0], df.columns[4]], ascending=[True, False])
)

print("\nTIPOS DE AVERiAS POR PROVINCIA:\n")
print(averias_provincia_tipo)