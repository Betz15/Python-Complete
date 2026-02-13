from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Literal, Protocol

from pydantic import BaseModel, Field, field_validator

# TIPADO AVANZADO

# Definimos un tipo para la categoría usando Literal
# Esto ayuda a que el editor sepa que solo existen estos dos valores posibles.
CategoriaPedido = Literal["VIP", "Normal"]


class Procesable(Protocol):
    """Protocolo para cualquier objeto que tenga un total (Duck Typing).
    Cualquier clase con el atributo 'total' se considera 'Procesable'.
    """

    total: float


# PARTE 1: Modelos Pydantic (Validación de entrada/salida)


class ArticuloPedido(BaseModel):
    """Modelo para un artículo individual dentro de un pedido"""

    nombre: str
    precio: float = Field(gt=0, description="El precio debe ser mayor a cero")
    cantidad: int = Field(default=1, ge=1)


class PedidoEntrada(BaseModel):
    """Modelo para recibir y validar datos externos"""

    id_cliente: str
    articulos: List[ArticuloPedido]
    fecha: datetime = Field(default_factory=datetime.now)

    @field_validator("id_cliente")
    @classmethod
    def validar_id(cls, v: str) -> str:
        """Valida que el ID del cliente tenga el formato correcto"""
        if not v.startswith("CLI-"):
            raise ValueError("El ID del cliente debe empezar con 'CLI-'")
        return v


# PARTE 2: Dataclass (Entidad de Negocio con Tipado Completo)


@dataclass(frozen=True, order=True)
class Pedido:
    """Entidad de negocio inmutable con cálculos y comparaciones"""

    id_cliente: str
    total: float = field(compare=True)  # Se usa para comparaciones (>, <, ==)
    conteo_articulos: int = field(compare=False)

    @property
    def categoria(self) -> CategoriaPedido:
        """Determina la categoría basada en el total (Propiedad Pythonic)"""
        return "VIP" if self.total > 2000 else "Normal"

    def __str__(self) -> str:
        """Representación amigable del objeto como string"""
        return (
            f"Pedido de {self.id_cliente} | Total: ${self.total:.2f} ({self.categoria})"
        )


# BLOQUE DE EJECUCIÓN Y PRUEBAS


def procesar_pedido(datos: dict) -> None:
    """Función principal que demuestra el flujo de validación y tipado"""
    try:
        # 1. Validación con Pydantic
        entrada = PedidoEntrada(**datos)
        print("--- Validación Pydantic: Exitosa ---")

        # 2. Lógica de conversión (Cálculos derivados)
        total_calculado: float = sum(
            item.precio * item.cantidad for item in entrada.articulos
        )
        cantidad_total: int = sum(item.cantidad for item in entrada.articulos)

        # 3. Creación de la Entidad (Dataclass)
        pedido_final = Pedido(
            id_cliente=entrada.id_cliente,
            total=total_calculado,
            conteo_articulos=cantidad_total,
        )

        print(f"Resultado final: {pedido_final}")
        print(
            f"¿Es cliente Grande?: {'Sí' if pedido_final.categoria == 'VIP' else 'No'}"
        )

    except Exception as e:
        print(f"--- Error detectado --- \n{e}")


if __name__ == "__main__":
    # Ejemplo de datos válidos
    compra_betzabet = {
        "id_cliente": "CLI-888",
        "articulos": [
            {"nombre": "Monitor 4K", "precio": 450.0, "cantidad": 2},
            {"nombre": "Teclado Mecánico", "precio": 150.0, "cantidad": 1},
        ],
    }

    procesar_pedido(compra_betzabet)
