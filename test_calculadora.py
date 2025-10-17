import pytest
from calculadora import Calculadora

calc = Calculadora()

def test_soma():
    assert calc.soma(2, 3) == 5

def test_subtracao():
    assert calc.subtracao(5, 3) == 2

def test_multiplicacao():
    assert calc.multiplicacao(4, 3) == 12

def test_divisao():
    assert calc.divisao(10, 2) == 5.0

def test_divisao_por_zero():
    with pytest.raises(ValueError, match="Divisão por zero não é permitida."):
        calc.divisao(10, 0)

def test_potenciacao():
    assert calc.potenciacao(2, 3) == 8

def test_raiz_quadrada():
    assert calc.raiz_quadrada(25) == 5.0

def test_raiz_quadrada_negativa():
    with pytest.raises(ValueError, match="Não é possível calcular a raiz quadrada de um número negativo."):
        calc.raiz_quadrada(-9)

def test_media_lista():
    assert calc.media([2, 4, 6, 8]) == 5.0

def test_media_lista_vazia():
    with pytest.raises(ValueError, match="A lista de números não pode estar vazia."):
        calc.media([])

def test_modulo_positivo():
    assert calc.modulo(10) == 10

def test_modulo_negativo():
    assert calc.modulo(-10) == 10

def test_percentual():
    assert calc.percentual(50, 200) == 25.0

def test_percentual_total_zero():
    with pytest.raises(ValueError, match="O total não pode ser zero ao calcular o percentual."):
        calc.percentual(50, 0)

def test_tipos_retorno():
    assert isinstance(calc.divisao(10, 2), float)
    assert isinstance(calc.soma(1, 1), int)
    assert isinstance(calc.media([1, 2, 3]), float)

#testes para o caso de insersão de valores não númericos
def test_soma_com_string():
    with pytest.raises(TypeError, match="Os valores devem ser numéricos."):
        calc.soma("10", 2)

def test_soma_vazia():
    with pytest.raises(TypeError, match="Os valores devem ser numéricos."):
        calc.soma(None, None)

def test_subtracao_com_string():
    with pytest.raises(TypeError, match="Os valores devem ser numéricos."):
        calc.subtracao(10, "2")

def test_subtracao_vazia():
    with pytest.raises(TypeError, match="Os valores devem ser numéricos."):
        calc.subtracao(None, None)

def test_multiplicacao_com_lista():
    with pytest.raises(TypeError, match="Os valores devem ser numéricos."):
        calc.multiplicacao([1, 2], 3)

def test_multiplicacao_vazia():
    with pytest.raises(TypeError, match="Os valores devem ser numéricos."):
        calc.multiplicacao(None, None)

def test_divisao_com_none():
    with pytest.raises(TypeError, match="Os valores devem ser numéricos."):
        calc.divisao(None, 5)

def test_divisao_vazia():
    with pytest.raises(TypeError, match="Os valores devem ser numéricos."):
        calc.divisao(None, None)
