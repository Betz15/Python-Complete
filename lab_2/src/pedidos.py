import json


def procesar_datos():
    ruta = "pedidos.json"

    try:
        with open(ruta) as archivo:
            datos = json.load(archivo)

            for pedido in datos:
                match pedido:
                    case {"total": total} if total > 1000:
                        print(f"Pedido Grande : {pedido ['id']}")
                    case {"total": total} if total > 0:
                        print(f"Pedido normal : {pedido ['id']}")
                    case _:
                        print(f"Pedido con formato no reconocido: {pedido.get('id')}")
    except TypeError:
        print(f"Error de datos en {pedido.get('id')}: El total no es un número valido")
    except FileNotFoundError:
        print(f"Error no se encontró el archivo en {ruta}")
    except json.JSONDecodeError:
        print("Error: El archivo no tiene un formato JSON válido")
    except Exception as e:
        print(f"Ocurrio un error inesperado: {e}")


if __name__ == "__main__":
    procesar_datos()
