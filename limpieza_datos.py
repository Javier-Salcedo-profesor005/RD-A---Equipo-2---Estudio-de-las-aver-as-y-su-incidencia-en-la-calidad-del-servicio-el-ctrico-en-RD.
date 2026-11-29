
import pandas as pd
import os

# =====================================================
# 1. CONFIGURACIÓN
# =====================================================

archivo = "datos_originales/Estadisticas-de-Averias-y-Emergencias-Atendidas-por-Provincia-Octubre-2026.xlsx"

carpeta_salida = "datos_limpios"

os.makedirs(carpeta_salida, exist_ok=True)


# =====================================================
# 2. CARGAR ARCHIVO EXCEL
# =====================================================

datos = pd.read_excel(archivo, engine="openpyxl")

# Eliminar columnas completamente vacías
datos = datos.dropna(axis=1, how="all")

# Guardar cantidad original de registros
registros_originales = len(datos)

print("\nARCHIVO EXCEL CARGADO CORRECTAMENTE")
print("Cantidad de registros y columnas:", datos.shape)

print("\nCOLUMNAS DEL ARCHIVO:")
print(datos.columns.tolist())

print("\nPRIMEROS REGISTROS:")
print(datos.head())


# =====================================================
# 3. REVISAR INFORMACIÓN GENERAL
# =====================================================

print("\nINFORMACIÓN GENERAL:")
datos.info()

print("\nVALORES FALTANTES POR COLUMNA:")
print(datos.isnull().sum())

print("\nCANTIDAD TOTAL DE VALORES FALTANTES:")
print(datos.isnull().sum().sum())


# =====================================================
# 4. LIMPIAR NOMBRES DE LAS COLUMNAS
# =====================================================

datos.columns = (
    datos.columns
    .str.strip()
    .str.lower()
)

# Limpiar nombres de provincias
datos["provincia"] = (
    datos["provincia"]
    .astype("string")
    .str.strip()
    .str.lower()
)


# =====================================================
# 5. LIMPIAR TIPOS DE AVERÍAS
# =====================================================

columna_averia = "tipo de averia y emergencia"

datos[columna_averia] = (
    datos[columna_averia]
    .astype("string")
    .str.strip()
    .str.lower()
)

# Corregir diferencias de escritura
datos[columna_averia] = datos[columna_averia].replace({
    "níveles de tension": "niveles de tension",
    "riego de vida": "riesgo de vida"
})

print("\nTIPOS DE AVERÍAS ENCONTRADOS:")
print(datos[columna_averia].unique())


# =====================================================
# 6. CONVERTIR LOS MESES A VALORES NUMÉRICOS
# =====================================================

meses = [
    "enero", "febrero", "marzo", "abril",
    "mayo", "junio", "julio", "agosto",
    "septiembre", "octubre", "noviembre", "diciembre"
]

for mes in meses:

    datos[mes] = (
        datos[mes]
        .astype("string")
        .str.strip()
        .replace({
            "-": pd.NA,
            "N/A": pd.NA,
            "n/a": pd.NA,
            "": pd.NA
        })
    )

    datos[mes] = pd.to_numeric(
        datos[mes],
        errors="coerce"
    )

# Convertir el año a número
datos["año"] = pd.to_numeric(
    datos["año"],
    errors="coerce"
)


# =====================================================
# 7. REVISAR REGISTROS DUPLICADOS
# =====================================================

duplicados = datos.duplicated().sum()

print("\nREGISTROS DUPLICADOS ENCONTRADOS:")
print(duplicados)

# Eliminar registros exactamente duplicados
datos = datos.drop_duplicates()


# =====================================================
# 8. REVISAR VALORES NEGATIVOS
# =====================================================

print("\nVALORES NEGATIVOS POR MES:")

for mes in meses:

    negativos = (datos[mes] < 0).sum()

    print(mes, ":", negativos)


# =====================================================
# 9. SELECCIONAR PROVINCIAS DE LA ZONA ESTE
# =====================================================

provincias_este = [
    "la altagracia",
    "la romana",
    "el seibo",
    "hato mayor",
    "san pedro de macoris",
    "monte plata"
]

datos_este = datos[
    datos["provincia"].isin(provincias_este)
].copy()

print("\nPROVINCIAS ENCONTRADAS EN EL ARCHIVO:")
print(datos_este["provincia"].unique())

print("\nREGISTROS DE LA ZONA ESTE:")
print(len(datos_este))


# =====================================================
# 10. CONVERTIR LOS MESES A FORMATO LARGO
# =====================================================

datos_largos = datos_este.melt(
    id_vars=[
        "provincia",
        "tipo de averia y emergencia",
        "año"
    ],
    value_vars=meses,
    var_name="mes",
    value_name="cantidad_averias"
)

print("\nDATOS TRANSFORMADOS:")
print(datos_largos.head())


# =====================================================
# 11. AGREGAR NÚMERO A CADA MES
# =====================================================

numero_meses = {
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

datos_largos["mes_numero"] = (
    datos_largos["mes"].map(numero_meses)
)


# =====================================================
# 12. ORGANIZAR LOS NOMBRES DE LAS COLUMNAS
# =====================================================

datos_largos = datos_largos.rename(columns={
    "tipo de averia y emergencia": "tipo_averia",
    "año": "anio"
})

# Ordenar los registros
datos_largos = datos_largos.sort_values(
    by=[
        "anio",
        "provincia",
        "mes_numero",
        "tipo_averia"
    ]
)


# =====================================================
# 13. REVISAR LOS DATOS LIMPIOS
# =====================================================

print("\nDATOS LIMPIOS:")
print(datos_largos.head(10))

print("\nINFORMACIÓN DE LOS DATOS LIMPIOS:")
datos_largos.info()

print("\nVALORES FALTANTES DESPUÉS DE LA LIMPIEZA:")
print(datos_largos.isnull().sum())


# =====================================================
# 14. GUARDAR ARCHIVO CSV
# =====================================================

ruta_salida = os.path.join(
    carpeta_salida,
    "averias_zona_este_limpias.csv"
)

datos_largos.to_csv(
    ruta_salida,
    index=False,
    encoding="utf-8-sig"
)

print("\nARCHIVO CSV GUARDADO CORRECTAMENTE:")
print(ruta_salida)


# =====================================================
# 15. GENERAR REPORTE DE LIMPIEZA
# =====================================================

print("\n======================================")
print("       REPORTE DE LIMPIEZA")
print("======================================")

print("Registros originales:", registros_originales)

print("Registros después de eliminar duplicados:", len(datos))

print("Registros correspondientes a la zona este:", len(datos_este))

print("Registros en formato largo:", len(datos_largos))

print("Provincias analizadas:")
print(datos_este["provincia"].unique())

print("\nTipos de averías:")
print(datos_este[columna_averia].unique())

print("\nValores faltantes:")
print(datos_largos.isnull().sum().sum())

print("\nArchivo generado:", ruta_salida)

print("\nPROCESO DE LIMPIEZA FINALIZADO")


# =====================================================
# 16. GENERAR REPORTE GENERAL DE LIMPIEZA
# =====================================================

ruta_reporte = os.path.join(
    carpeta_salida,
    "reporte_general.txt"
)

# Calcular información general
total_faltantes = datos_largos.isnull().sum().sum()

total_averias = datos_largos["cantidad_averias"].sum()

total_duplicados = duplicados

total_negativos = 0

for mes in meses:
    total_negativos += (datos[mes] < 0).sum()

# Crear reporte
with open(ruta_reporte, "w", encoding="utf-8") as archivo_txt:

    archivo_txt.write("================================================\n")
    archivo_txt.write("       REPORTE GENERAL DE RECOPILACION Y LIMPIEZA\n")
    archivo_txt.write("================================================\n\n")

    archivo_txt.write("PROYECTO:\n")
    archivo_txt.write(
        "Analisis de las averias electricas y su incidencia "
        "en la calidad del servicio energetico en la zona este "
        "de Republica Dominicana.\n\n"
    )

    archivo_txt.write("1. INFORMACION GENERAL\n")
    archivo_txt.write(
        f"Registros originales: {registros_originales}\n"
    )
    archivo_txt.write(
        f"Registros despues de la limpieza: {len(datos)}\n"
    )
    archivo_txt.write(
        f"Registros seleccionados de la zona este: {len(datos_este)}\n"
    )
    archivo_txt.write(
        f"Registros en el archivo final: {len(datos_largos)}\n\n"
    )

    archivo_txt.write("2. PROVINCIAS ANALIZADAS\n")

    for provincia in sorted(datos_este["provincia"].dropna().unique()):
        archivo_txt.write(f"- {provincia.title()}\n")

    archivo_txt.write(
        f"Total de provincias: {datos_este['provincia'].nunique()}\n\n"
    )

    archivo_txt.write("3. TIPOS DE AVERIAS IDENTIFICADOS\n")

    for tipo in sorted(datos_este[columna_averia].dropna().unique()):
        archivo_txt.write(f"- {tipo}\n")

    archivo_txt.write(
        f"Total de tipos: {datos_este[columna_averia].nunique()}\n\n"
    )

    archivo_txt.write("4. CALIDAD DE LOS DATOS\n")
    archivo_txt.write(
        f"Registros duplicados encontrados: {total_duplicados}\n"
    )
    archivo_txt.write(
        f"Valores faltantes en el archivo final: {total_faltantes}\n"
    )
    archivo_txt.write(
        f"Valores negativos encontrados en los meses: {total_negativos}\n\n"
    )

    archivo_txt.write("5. PERIODO ANALIZADO\n")
    archivo_txt.write(
        f"Anio inicial: {datos_largos['anio'].min()}\n"
    )
    archivo_txt.write(
        f"Anio final: {datos_largos['anio'].max()}\n\n"
    )

    archivo_txt.write("6. RESULTADOS GENERALES\n")
    archivo_txt.write(
        f"Total de averias registradas: {total_averias:,.0f}\n"
    )
    archivo_txt.write(
        f"Promedio de averias por registro: "
        f"{datos_largos['cantidad_averias'].mean():,.2f}\n"
    )

    archivo_txt.write("\n7. ARCHIVO GENERADO\n")
    archivo_txt.write("averias_zona_este_limpias.csv\n")

    archivo_txt.write("\n================================================\n")
    archivo_txt.write("FIN DEL REPORTE GENERAL\n")
    archivo_txt.write("================================================\n")


print("\nREPORTE GENERAL GENERADO CORRECTAMENTE")
print("Ubicacion:", ruta_reporte)

print("\nPROCESO DE RECOPILACION Y LIMPIEZA FINALIZADO")

