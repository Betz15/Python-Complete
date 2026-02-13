import csv
from pathlib import Path


def crear_csv_prueba():
    # Usamos pathlib para asegurar que se cree en la carpeta correcta
    ruta = Path("pedidos.csv")

    datos = [
        ["id_cliente", "nombre", "precio", "cantidad"],
        ["CLI-001", "Laptop Pro", "1200.50", "1"],
        ["CLI-002", "Teclado Mecanico", "150.00", "2"],
        ["CLI-001", "Monitor 4K", "450.00", "1"],
        ["CLI-003", "Mouse Inalambrico", "50.00", "5"],
    ]

    with open(ruta, mode="w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerows(datos)

    print(f"Archivo {ruta} creado con exito para las pruebas.")


if __name__ == "__main__":
    crear_csv_prueba()
