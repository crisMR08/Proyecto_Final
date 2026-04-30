#Agrega librerias
from collections import Counter, defaultdict
from gettext import install

import matplotlib.pyplot as plt
import pandas as pd
import openpyxl


#Se crea constante para la referencia de la base de datos
ARCHIVO = "DB_GALLO_C.xlsx"

#Se carga la bd en un dataframe
df = pd.read_excel(ARCHIVO)

#df.head(5)
#print(df.head(5))


def ventas_por_anio():
    """Función para calcular el total de ventas por año y mostrar un gráfico de barras"""
    #Saber cuantos fue el total de ventas por anio totando en cuenta la columna fecha_factura y la columna Factura_total
    df['FECHA_FACTURA'] = pd.to_datetime(df['FECHA_FACTURA'])
    df['anio'] = df['FECHA_FACTURA'].dt.year
    ventas_por_anio = df.groupby('anio')['FACTURA_TOTAL'].sum()
    print(ventas_por_anio)
    return ventas_por_anio

    #GRAFICO PARA VER LAS VENTAS POR ANIO
    plt.figure(figsize=(10, 6)) # Ajusta el tamaño de la ventana
    plt.bar(ventas_por_anio.index, ventas_por_anio.values, color='royalblue')

    # 3. Personalización (títulos y etiquetas)
    plt.title('Total de Ventas por Año', fontsize=15)
    plt.xlabel('Año', fontsize=12)
    plt.ylabel('Ventas Totales', fontsize=12)
    plt.xticks(ventas_por_anio.index) # Para que aparezcan todos los años en el eje X
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    # 4. Mostrar el gráfico
    plt.show()
    
    
    #Muestra 5 productos mas vendidos por anio
def top_5_productos_mas_vendidos_por_anio():
    """Función para calcular el top 5 de productos más vendidos por año"""
    df['FECHA_FACTURA'] = pd.to_datetime(df['FECHA_FACTURA'])
    df['anio'] = df['FECHA_FACTURA'].dt.year
    top_productos_por_anio = df.groupby(['anio', 'NOMBRE_PRODUCTO'])['CANTIDAD'].sum().reset_index()
    top_5_productos_por_anio = top_productos_por_anio.groupby('anio').apply(lambda x: x.nlargest(5, 'CANTIDAD')).reset_index(drop=True)
    print(top_5_productos_por_anio)
    return top_5_productos_por_anio