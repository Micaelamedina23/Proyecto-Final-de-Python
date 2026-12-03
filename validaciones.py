
# Funcion para validar un texto obligatorio
def validar_texto(mensaje):
    while True:
        texto = input(mensaje).strip()

        if texto != "":
            return texto
        else:
            print("Error: el campo no puede estar vacio.")


# Funcion para validar numeros enteros
def validar_entero(mensaje, minimo=0):
    while True:
        try:
            numero = int(input(mensaje))

            if numero >= minimo:
                return numero
            else:
                print(f"Error: el numero debe ser mayor o igual a {minimo}.")

        except ValueError:
            print("Error: debe ingresar un numero entero.")


# Funcion para validar el precio
def validar_precio(mensaje):
    while True:
        try:
            precio = float(input(mensaje))

            if 0 <= precio < float("inf"):
                return precio
            else:
                print("Error: debe ingresar un precio valido y no negativo.")

        except ValueError:
            print("Error: debe ingresar un valor numerico.")
