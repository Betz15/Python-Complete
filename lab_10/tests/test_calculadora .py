from hypothesis import given
from hypothesis import strategies as st

from lab_10.src.lab_10.calculadora_iva import calcular_precio_final


# --- Tus tests normales de pytest ---
def test_calcular_iva_basico():
    assert calcular_precio_final(100) == 116.0


def test_descuento_mayor_mil():
    assert calcular_precio_final(2000) == 2088.0


# --- Tu test de propiedades con Hypothesis ---
@given(st.floats(min_value=0, max_value=10000))
def test_propiedad_precio_siempre_positivo(precio):
    resultado = calcular_precio_final(precio)
    # Esta es la "propiedad": no importa el precio, el resultado no puede ser negativo
    assert resultado >= 0
