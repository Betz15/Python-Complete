from datetime import datetime


def funcion_con_mal_estilo(nombre, apellido):
    # Muchos espacios innecesarios y falta de tipos
    fecha = datetime.now()
    mensaje = "Hola " + nombre + " " + apellido
    print(mensaje)
    return {"fecha": fecha, "usuario": nombre}


funcion_con_mal_estilo("Betzabet", "Mera")
