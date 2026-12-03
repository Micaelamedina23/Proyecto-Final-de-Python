
# Funcion para registrar las operaciones del sistema
def registrar_log(mensaje):

    archivo = open("registro.log", "a", encoding="utf-8")

    archivo.write(mensaje + "\n")

    archivo.close()
