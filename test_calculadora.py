import pytest
from calculadora import adicionar, dividir

def test_adicionar_sucesso():
    assert adicionar(2, 3) == 5
    assert adicionar(2.5, 3.5) == 6.0
    assert adicionar(-1, 1) == 0

def test_adicionar_falha_tipo():
    with pytest.raises(TypeError, match="Ambas as entradas devem ser números."):
        adicionar(2, "3")
    with pytest.raises(TypeError, match="Ambas as entradas devem ser números."):
        adicionar("2", 3)
    with pytest.raises(TypeError, match="Ambas as entradas devem ser números."):
        adicionar(None, 3)

def test_dividir_sucesso():
    assert dividir(6, 3) == 2
    assert dividir(7.5, 2.5) == 3.0
    assert dividir(-6, 3) == -2

def test_dividir_falha_divisao_por_zero():
    with pytest.raises(ValueError, match="Não é possível dividir por zero."):
        dividir(5, 0)