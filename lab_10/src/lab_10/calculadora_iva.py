def calcular_precio_final(precio_base: float) -> float:
    if precio_base > 1000:
        precio_base = precio_base * 0.90  # Descuento del 10%

    return round(precio_base * 1.16, 2)
