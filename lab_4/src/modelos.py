from dataclasses import dataclass, field
from datetime import datetime
from typing import List

from pydantic import BaseModel, Field, field_validator


#  PARTE 1: Modelos Pydantic (Validación de entrada/salida)
class ArticuloPedido(BaseModel):
    """Modelo para un artículo individual dentro de un pedido"""

    # Campos del pedido
    nombre: str
    precio: float = Field(gt=0, description="El precio debe ser mayor a cero")
    cantidad: int = Field(default=1, ge=1)


class PedidoEntrada(BaseModel):
    """Modelo para recibir datos"""

    id_cliente: str
    articulos: List[ArticuloPedido]
    fecha: datetime = Field(default_factory=datetime.now)

    @field_validator("id_cliente")
    @classmethod
    def validar_id(cls, v: str):
        if not v.startswith("CLI-"):
            raise ValueError("El ID del cliente debe empezar con 'CLI-'")
        return v


# PARTE 2: Dataclass (Entidad de Negocio con Lógica)
@dataclass(frozen=True, order=True)
class Pedido:
    """Entidad de negocio con cálculos y comparaciones"""

    id_cliente: str
    total: float = field(compare=True)  # Permite comparar pedidos por su monto total
    conteo_articulos: int = field(compare=False)

    # Propiedad Pythonic para determinar el estatus
    @property
    def es_vip(self) -> bool:
        return self.total > 2000

    def __str__(self):
        categoria = "VIP" if self.es_vip else "Normal"
        return f"Pedido de {self.id_cliente} | Total: ${self.total:.2f} ({categoria})"


if __name__ == "__main__":
    # PRUEBA 1: Validación de entrada exitosa
    datos_validos = {
        "id_cliente": "CLI-123",
        "articulos": [{"nombre": "Laptop", "precio": 1500.0, "cantidad": 10}],
    }

    try:
        entrada = PedidoEntrada(**datos_validos)
        print("Validación de entrada: EXITOSA")

        #  PRUEBA 2: Conversión a Entidad Pedido
        total_calculado = sum(item.precio * item.cantidad for item in entrada.articulos)
        conteo = sum(item.cantidad for item in entrada.articulos)

        pedido_final = Pedido(
            id_cliente=entrada.id_cliente,
            total=total_calculado,
            conteo_articulos=conteo,
        )
        print(f"Entidad creada: {pedido_final}")

    except Exception as e:
        print(f"Error inesperado: {e}")

    # PRUEBA 3: Forzar error de validación
    print("\nProbando validación con ID incorrecto...")
    try:
        PedidoEntrada(id_cliente="ERROR-001", articulos=[])
    except ValueError as e:
        print(f"Validación detectó error correctamente: {e}")
