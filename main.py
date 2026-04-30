#importar librerias
import os
import analisis_ventas1



#funcion para limpiar patalla
def limpiar_pantalla():
    """Limpia la pantalla de la consola"""
    if os.name == "nt":  # Para Windows
        os.system("cls")
    else:  # Para Unix/Linux/Mac
        os.system("clear")


#Menu de opciones
def menu():
    """Funciones para analisis de ventas Importaciones Danilo Alpizar"""
    while True:
        limpiar_pantalla()
        print("\n --- 📈📈 Menú Principal 📉📉 ---")
        print("1. Historico de ventas por año con grafico")
        print("2. Top 5 productos más vendidos por año")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            analisis_ventas1.ventas_por_anio()
        elif opcion == "2":
            analisis_ventas1.top_5_productos_mas_vendidos_por_anio()
        elif opcion == "3":
            print("¡Gracias por usar el sistema de gestión de ventas! ¡Hasta luego! 👋")
            break
        else:
            print("❌ Opción no válida. Por favor, seleccione una opción del menú.")
        input("Presione Enter para continuar...")
