# Análisis de averías eléctricas y calidad del servicio en la zona Este de República Dominicana

## Descripción

Este proyecto analiza las averías eléctricas registradas en la zona Este de República Dominicana y estudia su relación con indicadores de continuidad y calidad del servicio eléctrico de EDEESTE.

Los datos abarcan desde **2017 hasta 2026** e incluyen ocho provincias y distritos: El Seibo, Hato Mayor, La Altagracia, La Romana, Monte Plata, San Pedro de Macorís, Distrito Nacional y Santo Domingo.

## Planteamiento del problema

Las interrupciones y averías del servicio eléctrico pueden afectar la calidad del suministro y la continuidad del servicio recibido por los usuarios. Se busca identificar qué tipos de averías son más frecuentes, dónde ocurren con mayor intensidad, cómo se distribuyen en el tiempo y qué relación tienen con indicadores como SAIFI, SAIDI, CAIDI, ASAI y ASUI.

El proyecto también considera que los datos de noviembre y diciembre de 2026 no están disponibles y los trata como valores faltantes en lugar de interpretar los ceros como registros reales.

## Objetivos

### Objetivo general

Analizar las averías eléctricas de la zona Este y evaluar su relación con la calidad del servicio eléctrico.

### Objetivos específicos

- Limpiar, normalizar y consolidar los registros originales de averías.
- Identificar los tipos de averías y provincias con mayor frecuencia.
- Analizar la evolución de las averías por año y mes.
- Determinar qué tipos de averías predominan en cada provincia.
- Analizar los indicadores SAIFI, SAIDI, CAIDI, ASAI y ASUI.
- Comparar las averías mensuales con los indicadores de calidad mediante correlaciones.
- Presentar los resultados mediante tablas y gráficos.

## Herramientas utilizadas

- **Python**: procesamiento y análisis de datos.
- **Pandas**: limpieza, transformación y agregación de datos.
- **NumPy**: operaciones y cálculos utilizados en las visualizaciones.
- **Matplotlib**: generación de gráficos.
- **OpenPyXL**: lectura de archivos Excel.
- **CSV y XLSX**: almacenamiento y fuente de los datos.

## Fuentes de datos

- `datos_originales/Estadisticas-de-Averias-y-Emergencias-Atendidas-por-Provincia-Octubre-2026.xlsx`: registros mensuales de averías por provincia.
- `datos_originales/indicadores_calidad_edeeste(in).csv`: indicadores mensuales de calidad del servicio de EDEESTE.
- `datos_limpios/averias_zona_este_limpias.csv`: conjunto procesado y preparado para el análisis.
- `datos_limpios/reporte_general.txt`: resumen de la limpieza y recopilación de datos.

## Estructura del proyecto

```text
.
├── datos_originales/
├── datos_limpios/
│   ├── limpieza_datos.py
│   ├── averias_zona_este_limpias.csv
│   └── reporte_general.txt
├── Analisis_De_Datos/
│   ├── analisis_de_datos.py
│   └── analisis_indicadores.py
├── Graficos/
│   ├── Datos_graficos.py
│   └── graficos_indicadores.py
└── README.md
```

## Instalación

Desde la raíz del proyecto, instale las bibliotecas necesarias:

```bash
pip install pandas numpy matplotlib openpyxl
```

## Ejecución

Ejecute los scripts en este orden:

```bash
python datos_limpios/limpieza_datos.py
python Analisis_De_Datos/analisis_de_datos.py
python Analisis_De_Datos/analisis_indicadores.py
python Graficos/Datos_graficos.py
python Graficos/graficos_indicadores.py
```

Los scripts de análisis muestran los resultados en la consola. Los scripts de la carpeta `Graficos` generan visualizaciones con Matplotlib.

## Metodología

1. Carga de los datos originales.
2. Eliminación de columnas vacías y registros duplicados.
3. Normalización de nombres, provincias y tipos de averías.
4. Conversión de los meses a valores numéricos.
5. Transformación de los datos mensuales a formato largo.
6. Selección de las provincias y distritos incluidos en el análisis.
7. Cálculo de totales, frecuencias y tendencias temporales.
8. Integración de las averías con los indicadores de calidad.
9. Aplicación de correlaciones de Pearson y Spearman.
10. Representación gráfica de los resultados.

## Indicadores analizados

- **SAIFI**: frecuencia promedio de interrupciones por cliente.
- **SAIDI**: duración acumulada de las interrupciones por cliente.
- **CAIDI**: duración promedio de cada interrupción.
- **ASAI**: porcentaje de disponibilidad del servicio.
- **ASUI**: porcentaje de indisponibilidad del servicio.

## Resultados principales

La limpieza identificó 380 registros originales, sin duplicados ni valores negativos. Después de seleccionar las provincias y distritos de la zona Este y transformar los datos, se generaron 4,560 registros con los tipos de averías organizados por año y mes.

El conjunto limpio contiene información de 2017 a 2026 y registra un total de **2,766,980 averías**, con un promedio de **610.68 averías por registro**. Se conservaron 29 valores faltantes en el archivo final, principalmente asociados a información no disponible.

El análisis permite comparar:

- Los tipos de averías más frecuentes.
- Las provincias y distritos con mayor cantidad de averías.
- La evolución anual y mensual de los registros.
- Los tipos de averías predominantes en cada provincia.
- La variación de SAIFI, SAIDI, CAIDI, ASAI y ASUI.
- La posible relación entre el total mensual de averías y los indicadores de calidad.

Los gráficos de Matplotlib facilitan la interpretación visual de las tendencias y sirven como apoyo para detectar patrones y periodos con mayor incidencia de interrupciones.
