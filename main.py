
from base_datos import crear_base_datos
from productos import registrar_producto, mostrar_productos, actualizar_producto, eliminar_producto, buscar_producto
from reportes import reporte_stock
from logs import registrar_log

# Proyecto final - Sistema de inventario

# Funcion para mostrar el menu principal
def mostrar_menu():
    while True:
        print("\n================================")
        print("    SISTEMA DE INVENTARIO")
        print("================================")
        print("1. Registrar producto")
        print("2. Visualizar productos")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Buscar producto")
        print("6. Reporte de stock bajo")
        print("7. Salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            registrar_producto()

        elif opcion == "2":
            mostrar_productos()

        elif opcion == "3":
            actualizar_producto()

        elif opcion == "4":
            eliminar_producto()

        elif opcion == "5":
            buscar_producto()

        elif opcion == "6":
            reporte_stock()

        elif opcion == "7":
            print("\nGracias por utilizar el sistema.")
            registrar_log("Cierre del sistema.")
            break

        else:
            print("\nOpcion incorrecta. Intente nuevamente.")

        # Pausa antes de volver al menu
        input("\nPresione ENTER para continuar...")


# Crear la base de datos
crear_base_datos()

# Registrar el inicio del sistema
registrar_log("Inicio del sistema.")

# Ejecutar el menu principal
mostrar_menu()
