import sqlite3
from validaciones import validar_texto, validar_entero, validar_precio
from logs import registrar_log

# Funcion para registrar un nuevo producto
def registrar_producto():

    print("\n--- REGISTRAR PRODUCTO ---")

    nombre = validar_texto("Ingrese el nombre: ")
    descripcion = input("Ingrese la descripcion: ")
    cantidad = validar_entero("Ingrese la cantidad: ")
    precio = validar_precio("Ingrese el precio: ")
    categoria = input("Ingrese la categoria: ")

    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    # Insertar los datos del producto
    cursor.execute("""
        INSERT INTO productos
        (nombre, descripcion, cantidad, precio, categoria)
        VALUES (?, ?, ?, ?, ?)
    """, (nombre, descripcion, cantidad, precio, categoria))

    conexion.commit()
    conexion.close()

    registrar_log(f"Producto registrado: {nombre}")

    print("\nProducto registrado correctamente.")

# Funcion para visualizar todos los productos
def mostrar_productos():

    print("\n--- LISTA DE PRODUCTOS ---")

    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()

    if len(productos) == 0:
        print("No hay productos registrados.")

    else:
        for producto in productos:
            print("------------------------------")
            print(f"ID: {producto[0]}")
            print(f"Nombre: {producto[1]}")
            print(f"Descripcion: {producto[2]}")
            print(f"Cantidad: {producto[3]}")
            print(f"Precio: ${producto[4]}")
            print(f"Categoria: {producto[5]}")

    conexion.close()

    registrar_log("Consulta de productos registrados.")

# Funcion para actualizar un producto por su ID
def actualizar_producto():

    print("\n--- ACTUALIZAR PRODUCTO ---")

    id_producto = validar_entero("Ingrese el ID del producto: ", 1)

    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    # Comprobar si existe el producto
    cursor.execute("SELECT * FROM productos WHERE id = ?",
                   (id_producto,))
    producto = cursor.fetchone()

    if producto is None:
        print("El producto no existe.")

    else:
        print(f"Producto seleccionado: {producto[1]}")

        nombre = validar_texto("Ingrese el nuevo nombre: ")
        descripcion = input("Ingrese la nueva descripcion: ")
        cantidad = validar_entero("Ingrese la nueva cantidad: ")
        precio = validar_precio("Ingrese el nuevo precio: ")
        categoria = input("Ingrese la nueva categoria: ")

        cursor.execute("""
            UPDATE productos
            SET nombre = ?, descripcion = ?, cantidad = ?,
                precio = ?, categoria = ?
            WHERE id = ?
        """, (nombre, descripcion, cantidad, precio,
              categoria, id_producto))

        conexion.commit()

        registrar_log(f"Producto actualizado: ID {id_producto}")

        print("\nProducto actualizado correctamente.")

    conexion.close()


# Funcion para eliminar un producto por su ID
def eliminar_producto():

    print("\n--- ELIMINAR PRODUCTO ---")

    id_producto = validar_entero("Ingrese el ID del producto: ", 1)

    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos WHERE id = ?",
                   (id_producto,))
    producto = cursor.fetchone()

    if producto is None:
        print("El producto no existe.")

    else:
        print(f"Producto seleccionado: {producto[1]}")

        confirmacion = input("Desea eliminar el producto? (s/n): ")

        if confirmacion.lower() == "s":

            cursor.execute("DELETE FROM productos WHERE id = ?",
                           (id_producto,))

            conexion.commit()

            registrar_log(f"Producto eliminado: ID {id_producto}")

            print("\nProducto eliminado correctamente.")

        else:
            print("\nEliminacion cancelada.")

    conexion.close()


# Funcion para buscar un producto por su ID
def buscar_producto():

    print("\n--- BUSCAR PRODUCTO ---")

    id_producto = validar_entero("Ingrese el ID del producto: ", 1)

    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos WHERE id = ?",
                   (id_producto,))
    producto = cursor.fetchone()

    if producto is None:
        print("\nProducto no encontrado.")

    else:
        print("\nProducto encontrado:")
        print("------------------------------")
        print(f"ID: {producto[0]}")
        print(f"Nombre: {producto[1]}")
        print(f"Descripcion: {producto[2]}")
        print(f"Cantidad: {producto[3]}")
        print(f"Precio: ${producto[4]}")
        print(f"Categoria: {producto[5]}")

    conexion.close()

    registrar_log(f"Busqueda de producto: ID {id_producto}")
