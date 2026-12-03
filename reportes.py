
import sqlite3
from validaciones import validar_entero
from logs import registrar_log


# Funcion para generar un reporte de stock bajo
def reporte_stock():

    print("\n--- REPORTE DE STOCK BAJO ---")

    limite = validar_entero("Ingrese el limite de cantidad: ")

    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    # Obtener los productos con stock bajo
    cursor.execute("""
        SELECT * FROM productos
        WHERE cantidad <= ?
    """, (limite,))

    productos = cursor.fetchall()

    # Crear el informe de texto
    archivo = open("informes.txt", "a", encoding="utf-8")

    archivo.write("\n--- REPORTE DE STOCK BAJO ---\n")
    archivo.write(f"Limite de cantidad: {limite}\n")

    if len(productos) == 0:

        mensaje = "No hay productos con stock igual o inferior al limite."

        print(mensaje)
        archivo.write(mensaje + "\n")

    else:
        print(f"\nProductos con stock igual o inferior a {limite}:")

        for producto in productos:

            datos = (
                "------------------------------\n"
                f"ID: {producto[0]}\n"
                f"Nombre: {producto[1]}\n"
                f"Descripcion: {producto[2]}\n"
                f"Cantidad: {producto[3]}\n"
                f"Precio: ${producto[4]}\n"
                f"Categoria: {producto[5]}\n"
            )

            print(datos)
            archivo.write(datos)

    total = f"Total de productos encontrados: {len(productos)}"

    print(total)
    archivo.write(total + "\n")
    archivo.write("==============================\n")

    # Cerrar el archivo y la base de datos
    archivo.close()
    conexion.close()

    registrar_log(f"Reporte de stock generado. Limite: {limite}")

    print("\nReporte guardado en informes.txt")
