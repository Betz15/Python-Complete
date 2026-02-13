import logging
from pathlib import Path

import httpx

# Configuración de logging para ver los reintentos
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ClienteResiliente:
    def __init__(self, base_url: str):
        self.base_url = base_url
        # Configuramos límites: 5 segundos para conectar, 10 para leer
        self.timeout = httpx.Timeout(10.0, connect=5.0)
        # Transport con reintentos automáticos
        self.transport = httpx.HTTPTransport(retries=3)

    def descargar_archivo(self, endpoint: str, nombre_destino: str) -> None:
        ruta_destino = Path(nombre_destino)
        url = f"{self.base_url}/{endpoint}"

        try:
            with httpx.Client(
                transport=self.transport, timeout=self.timeout
            ) as cliente:
                logger.info(f"Iniciando descarga por streaming desde: {url}")

                # Usamos stream() para no saturar la RAM
                with cliente.stream("GET", url) as respuesta:
                    respuesta.raise_for_status()  # Lanza error si es 404, 500, etc.

                    with open(ruta_destino, "wb") as f:
                        for trozo in respuesta.iter_bytes(chunk_size=8192):
                            f.write(trozo)

                logger.info(f"Descarga exitosa guardada en: {ruta_destino}")

        except httpx.HTTPStatusError as e:
            logger.error(f"Error de estado HTTP: {e.response.status_code}")
        except httpx.RequestError as e:
            logger.error(f"Error de red/conexión: {e}")
        except Exception as e:
            logger.error(f"Error inesperado: {e}")


if __name__ == "__main__":
    # URL de prueba (puedes usar una imagen real de internet para probar)
    URL_PRUEBA = "https://httpbin.org/image/png"
    cliente = ClienteResiliente("https://httpbin.org")

    print("Ejecutando Laboratorio 7: Consumo de APIs...")
    cliente.descargar_archivo("image/png", "imagen_descargada.png")
