# ==========================================
# ANÁLISIS DE INDICADORES DE CALIDAD ELÉCTRICA
# ==========================================

import pandas as pd
from pathlib import Path


# ==========================================
# RUTAS DE LOS ARCHIVOS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

ruta_indicadores = BASE_DIR / "datos_originales" / "indicadores_calidad_edeeste(in) (1).csv"

ruta_averias = BASE_DIR / "datos_limpios" / "averias_zona_este_limpias.csv"


# ==========================================
# CARGA DE LOS CONJUNTOS DE DATOS
# ==========================================

indicadores = pd.read_csv(ruta_indicadores, sep=";")

averias = pd.read_csv(ruta_averias)


# ==========================================
# CORRECCIÓN DE DATOS NO DISPONIBLES
# ==========================================

# Noviembre y diciembre de 2026 no tienen información disponible.
# Se convierten los ceros en valores faltantes (NaN).

condicion = (averias["anio"] == 2026) & (averias["mes_numero"] >= 11)

averias.loc[condicion, "cantidad_averias"] = pd.NA


# ==========================================
# EXPLORACIÓN DE LOS DATOS DE INDICADORES
# ==========================================

print("\n========== DATOS DE INDICADORES ==========")

print(indicadores.head())

print("\nDimensiones del archivo:")
print(indicadores.shape)

print("\nInformación general:")
indicadores.info()

print("\nValores faltantes:")
print(indicadores.isnull().sum())


# ==========================================
# EXPLORACIÓN DE LOS DATOS DE AVERÍAS
# ==========================================

print("\n========== DATOS DE AVERÍAS ==========")

print(averias.head())

print("\nDimensiones del archivo:")
print(averias.shape)

print("\nInformación general:")
averias.info()

print("\nValores faltantes:")
print(averias.isnull().sum())


# ==========================================
# EXPLORACIÓN ESTADÍSTICA DE LOS DATOS
# ==========================================

print("\n========== ESTADÍSTICAS DE INDICADORES ==========")

print(indicadores.describe())

print("\n========== ESTADÍSTICAS DE AVERÍAS ==========")

print(averias.describe())


# ==========================================
# REVISIÓN DE VALORES FALTANTES
# ==========================================

print("\n========== REGISTROS CON CANTIDADES FALTANTES ==========")

faltantes = averias[averias["cantidad_averias"].isnull()]

print(faltantes)

print("\nTotal de registros faltantes:")
print(len(faltantes))


# ==========================================
# RESUMEN COMPLETO DE INDICADORES
# ==========================================

print("\n========== RESUMEN COMPLETO DE INDICADORES ==========")

print(indicadores.describe().T)


# ==========================================
# RESUMEN MENSUAL DE AVERÍAS
# ==========================================

print("\n========== AVERÍAS POR MES Y AÑO ==========")

resumen_averias = (
    averias.groupby(["anio", "mes_numero", "mes"])
    .agg(
        total_averias=("cantidad_averias", lambda x: x.sum(min_count=1)),
        registros_faltantes=("cantidad_averias", lambda x: x.isnull().sum())
    )
    .reset_index()
    .sort_values(["anio", "mes_numero"])
)

print(resumen_averias.to_string(index=False))


# ==========================================
# COMPARACIÓN DE AVERÍAS E INDICADORES
# ==========================================

print("\n========== COMPARACIÓN DE AVERÍAS E INDICADORES ==========")

meses = {
    "enero": 1,
    "febrero": 2,
    "marzo": 3,
    "abril": 4,
    "mayo": 5,
    "junio": 6,
    "julio": 7,
    "agosto": 8,
    "septiembre": 9,
    "octubre": 10,
    "noviembre": 11,
    "diciembre": 12
}

indicadores["mes_numero"] = indicadores["mes"].map(meses)


comparacion = pd.merge(
    indicadores,
    resumen_averias,
    on=["anio", "mes_numero", "mes"],
    how="inner"
)


columnas_comparacion = [
    "anio",
    "mes",
    "total_averias",
    "registros_faltantes",
    "SAIFI_interrupciones_por_cliente",
    "SAIDI_horas_por_cliente",
    "CAIDI_horas_por_interrupcion",
    "ASAI_porcentaje_disponibilidad",
    "ASUI_porcentaje_indisponibilidad"
]

comparacion = comparacion[columnas_comparacion]


print("\nCantidad de meses coincidentes:")
print(len(comparacion))

print("\nTabla comparativa:")
print(comparacion.to_string(index=False))


# ==========================================
# PREGUNTA 6: ¿Cómo ha variado la frecuencia de las interrupciones
# eléctricas por cliente según el indicador SAIFI?
# ==========================================

saifi_por_mes = (
    indicadores.sort_values(["anio", "mes_numero"])
    [["anio", "mes", "SAIFI_interrupciones_por_cliente"]]
)

print("\nFRECUENCIA DE INTERRUPCIONES POR CLIENTE (SAIFI):\n")
print(saifi_por_mes.to_string(index=False))


saifi_maximo = indicadores.loc[
    indicadores["SAIFI_interrupciones_por_cliente"].idxmax()
]

saifi_minimo = indicadores.loc[
    indicadores["SAIFI_interrupciones_por_cliente"].idxmin()
]

print("\nVALORES EXTREMOS DEL INDICADOR SAIFI:\n")

print(
    f"Mayor frecuencia: {saifi_maximo['mes']} de "
    f"{saifi_maximo['anio']} - "
    f"{saifi_maximo['SAIFI_interrupciones_por_cliente']}"
)

print(
    f"Menor frecuencia: {saifi_minimo['mes']} de "
    f"{saifi_minimo['anio']} - "
    f"{saifi_minimo['SAIFI_interrupciones_por_cliente']}"
)


# ==========================================
# PREGUNTA 7: ¿Qué meses presentan una mayor duración acumulada
# de las interrupciones eléctricas según el indicador SAIDI?
# ==========================================

saidi_por_mes = (
    indicadores.sort_values(
        "SAIDI_horas_por_cliente",
        ascending=False
    )
    [["anio", "mes", "SAIDI_horas_por_cliente"]]
)

print("\nDURACIÓN ACUMULADA DE INTERRUPCIONES (SAIDI):\n")
print(saidi_por_mes.to_string(index=False))


saidi_maximo = indicadores.loc[
    indicadores["SAIDI_horas_por_cliente"].idxmax()
]

print("\nMES CON MAYOR DURACIÓN DE INTERRUPCIONES:\n")

print(
    f"{saidi_maximo['mes']} de {saidi_maximo['anio']} - "
    f"{saidi_maximo['SAIDI_horas_por_cliente']} horas por cliente"
)


# ==========================================
# PREGUNTA 8: ¿Cuál es el tiempo promedio de duración
# de cada interrupción eléctrica según el indicador CAIDI?
# ==========================================

caidi_promedio = indicadores["CAIDI_horas_por_interrupcion"].mean()

caidi_maximo = indicadores.loc[
    indicadores["CAIDI_horas_por_interrupcion"].idxmax()
]

caidi_minimo = indicadores.loc[
    indicadores["CAIDI_horas_por_interrupcion"].idxmin()
]

print("\nTIEMPO PROMEDIO DE DURACIÓN DE LAS INTERRUPCIONES (CAIDI):\n")

print(f"Promedio general: {caidi_promedio:.2f} horas")

print(f"Promedio general en minutos: {caidi_promedio * 60:.2f} minutos")

print("\nVALORES EXTREMOS DEL INDICADOR CAIDI:\n")

print(
    f"Mayor duración: {caidi_maximo['mes']} de "
    f"{caidi_maximo['anio']} - "
    f"{caidi_maximo['CAIDI_horas_por_interrupcion']} horas"
)

print(
    f"Menor duración: {caidi_minimo['mes']} de "
    f"{caidi_minimo['anio']} - "
    f"{caidi_minimo['CAIDI_horas_por_interrupcion']} horas"
)


# ==========================================
# PREGUNTA 9: ¿Qué porcentaje de disponibilidad e indisponibilidad
# ha presentado el servicio eléctrico durante el período estudiado
# según los indicadores ASAI y ASUI?
# ==========================================

asai_promedio = indicadores["ASAI_porcentaje_disponibilidad"].mean()

asui_promedio = indicadores["ASUI_porcentaje_indisponibilidad"].mean()


asai_maximo = indicadores.loc[
    indicadores["ASAI_porcentaje_disponibilidad"].idxmax()
]

asai_minimo = indicadores.loc[
    indicadores["ASAI_porcentaje_disponibilidad"].idxmin()
]


asui_maximo = indicadores.loc[
    indicadores["ASUI_porcentaje_indisponibilidad"].idxmax()
]

asui_minimo = indicadores.loc[
    indicadores["ASUI_porcentaje_indisponibilidad"].idxmin()
]


print("\nDISPONIBILIDAD E INDISPONIBILIDAD DEL SERVICIO ELÉCTRICO:\n")

print(f"Disponibilidad promedio (ASAI): {asai_promedio:.2f}%")

print(f"Indisponibilidad promedio (ASUI): {asui_promedio:.2f}%")


print("\nVALORES EXTREMOS DE DISPONIBILIDAD (ASAI):\n")

print(
    f"Mayor disponibilidad: {asai_maximo['mes']} de "
    f"{asai_maximo['anio']} - "
    f"{asai_maximo['ASAI_porcentaje_disponibilidad']}%"
)

print(
    f"Menor disponibilidad: {asai_minimo['mes']} de "
    f"{asai_minimo['anio']} - "
    f"{asai_minimo['ASAI_porcentaje_disponibilidad']}%"
)


print("\nVALORES EXTREMOS DE INDISPONIBILIDAD (ASUI):\n")

print(
    f"Mayor indisponibilidad: {asui_maximo['mes']} de "
    f"{asui_maximo['anio']} - "
    f"{asui_maximo['ASUI_porcentaje_indisponibilidad']}%"
)

print(
    f"Menor indisponibilidad: {asui_minimo['mes']} de "
    f"{asui_minimo['anio']} - "
    f"{asui_minimo['ASUI_porcentaje_indisponibilidad']}%"
)


# ==========================================
# PREGUNTA 10: ¿Qué relación se observa entre la frecuencia
# de las averías eléctricas registradas y los indicadores
# de calidad del servicio energético?
# ==========================================

print("\n========== CORRELACIÓN ENTRE AVERÍAS E INDICADORES ==========")

columnas_indicadores = [
    "SAIFI_interrupciones_por_cliente",
    "SAIDI_horas_por_cliente",
    "CAIDI_horas_por_interrupcion",
    "ASAI_porcentaje_disponibilidad",
    "ASUI_porcentaje_indisponibilidad"
]


correlacion_pearson = comparacion[
    ["total_averias"] + columnas_indicadores
].corr(method="pearson")

print("\nCorrelación de Pearson con el total de averías:")
print(correlacion_pearson["total_averias"].drop("total_averias").round(3))


correlacion_spearman = comparacion[
    ["total_averias"] + columnas_indicadores
].corr(method="spearman")

print("\nCorrelación de Spearman con el total de averías:")
print(correlacion_spearman["total_averias"].drop("total_averias").round(3))


# ==========================================
# INTERPRETACIÓN DE RESULTADOS - PREGUNTA 10
# ==========================================

print("\n========== ANÁLISIS DE CORRELACIÓN ==========")

print("""
Se utilizaron 14 meses coincidentes entre los años 2025 y
2026, correspondientes a las averías registradas en seis
provincias de la zona Este y los indicadores de calidad
de EDEESTE.

Los coeficientes obtenidos mediante Pearson y Spearman
se encuentran cercanos a cero, por lo que no se observa
una asociación fuerte entre el total mensual de averías
y los indicadores de calidad del servicio energético.

LIMITACIONES:

El análisis comprende únicamente 14 observaciones mensuales.
Además, las averías corresponden a seis provincias de la zona
Este, mientras que los indicadores representan los registros
de la distribuidora EDEESTE.

Una avería registrada no equivale necesariamente a una
interrupción experimentada por un cliente. Asimismo, la
correlación no permite establecer relaciones de causa y efecto.
""")