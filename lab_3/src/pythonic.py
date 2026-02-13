import random
import time
from functools import wraps


# 1. DECORADOR DE REINTENTOS
def retry_backoff(intentos=3, espera_inicial=1):
    def decorador(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            espera = espera_inicial
            for i in range(intentos):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if i == intentos - 1:
                        print(f"Agotados los {intentos} intentos.")
                        raise e
                    print(f"Fallo en {func.__name__}. Reintentando en {espera}s...")
                    time.sleep(espera)
                    espera *= 2

        return wrapper

    return decorador


#  2. GENERADOR POR LOTES
def generador_lotes(lista, tamaño):
    for i in range(0, len(lista), tamaño):
        yield lista[i : i + tamaño]


#  3. CONTEXT MANAGER DE TEMPORIZACIÓN
class Temporizador:
    def __enter__(self):
        self.inicio = time.time()
        return self

    def __exit__(self, tipo, valor, traceback):
        fin = time.time()
        print(f"\nTiempo total de ejecución: {fin - self.inicio:.4f} segundos")


# SIMULACIÓN DEL LABORATORIO


@retry_backoff(intentos=3, espera_inicial=1)
def enviar_a_servidor(lote):
    """Simula el envío de datos que a veces falla."""
    if random.random() < 0.3:  # 30% de probabilidad de fallo
        raise ConnectionError("Error de red temporal")
    print(f"Lote de {len(lote)} procesado exitosamente.")


def ejecutar_lab():
    # 100 pagos ficticios
    pagos = [f"Pago_{i}" for i in range(1, 201)]

    print("Iniciando procesamiento de pagos...\n")

    with Temporizador():
        # Procesamos en lotes de 20
        for lote in generador_lotes(pagos, 20):
            try:
                enviar_a_servidor(lote)
            except Exception:
                print("Saltando lote debido a error crítico tras reintentos.")


if __name__ == "__main__":
    ejecutar_lab()
