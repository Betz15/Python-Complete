import csv
import json
import logging
from datetime import datetime
from pathlib import Path

# CONFIGURACIÓN DE LOGGING
# Configuramos para que guarde en un archivo llamado 'procesamiento.log'
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename="procesamiento.log",
    filemode="a",
)
logger = logging.getLogger(__name__)


def procesar_pedidos(archivo_entrada: str, archivo_salida: str) -> None:
    ruta_in = Path(archivo_entrada)
    ruta_out = Path(archivo_salida)

    if not ruta_in.exists():
        logger.error(f"El archivo {archivo_entrada} no existe.")
        return

    pedidos_procesados = []
    total_ventas = 0.0

    try:
        logger.info(f"Iniciando lectura de: {ruta_in.name}")

        with open(ruta_in, mode="r", encoding="utf-8") as f:
            lector = csv.DictReader(f)
            for fila in lector:
                # Convertimos datos de texto a números
                precio = float(fila["precio"])
                cantidad = int(fila["cantidad"])
                subtotal = precio * cantidad

                total_ventas += subtotal

                pedidos_procesados.append(
                    {
                        "id": fila["id_cliente"],
                        "producto": fila["nombre"],
                        "subtotal": subtotal,
                    }
                )

        # EXPORTACIÓN A JSON
        resultado = {
            "fecha_proceso": datetime.now().isoformat(),
            "total_ventas": total_ventas,
            "detalle": pedidos_procesados,
        }

        with open(ruta_out, mode="w", encoding="utf-8") as f:
            json.dump(resultado, f, indent=4)

        logger.info(f"Proceso completado. Total ventas: ${total_ventas:.2f}")
        logger.info(f"Archivo guardado en: {ruta_out}")

    except Exception as e:
        logger.error(f"Error crítico durante el procesamiento: {e}")


if __name__ == "__main__":
    # Simulación: Primero creamos un CSV de prueba
    print("Ejecutando Laboratorio 6: Librería Estándar...")
    procesar_pedidos("pedidos.csv", "reporte_final.json")
