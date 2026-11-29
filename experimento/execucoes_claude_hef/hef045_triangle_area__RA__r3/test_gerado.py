import pytest

from alvo import triangle_area


# R1 - Área de triângulo: a * h / 2.0 (exemplo da docstring)

def test_r1_exemplo_docstring():
    assert triangle_area(5, 3) == 7.5


def test_r1_retorna_float():
    resultado = triangle_area(5, 3)
    assert isinstance(resultado, float)


def test_r1_formula_base_inteiros():
    assert triangle_area(4, 6) == 12.0


def test_r1_formula_base_outro_par():
    assert triangle_area(10, 2) == 10.0


def test_r1_divisao_resulta_em_fracao():
    assert triangle_area(3, 3) == 4.5
    assert triangle_area(1, 1) == 0.5


def test_r1_base_zero_retorna_zero():
    assert triangle_area(0, 10) == 0.0


def test_r1_altura_zero_retorna_zero():
    assert triangle_area(10, 0) == 0.0


def test_r1_ambos_zero_retorna_zero():
    assert triangle_area(0, 0) == 0.0


def test_r1_valores_unitarios():
    assert triangle_area(1, 2) == 1.0
    assert triangle_area(2, 1) == 1.0


def test_r1_valores_grandes():
    assert triangle_area(1000000, 2000000) == 1000000000000.0


def test_r1_valores_decimais():
    assert triangle_area(2.5, 4.0) == 5.0
    assert triangle_area(1.5, 3.0) == 2.25


def test_r1_negativos_sao_aceitos_pela_formula():
    # O código não valida entradas: a fórmula é aplicada diretamente.
    assert triangle_area(-5, 3) == -7.5
    assert triangle_area(5, -3) == -7.5
    assert triangle_area(-5, -3) == 7.5


def test_r1_argumentos_nao_numericos_levantam_erro():
    # Sem validação explícita: a multiplicação de str por int/float falha.
    with pytest.raises(TypeError):
        triangle_area("5", 3)
    with pytest.raises(TypeError):
        triangle_area(5, "3")
    with pytest.raises(TypeError):
        triangle_area(None, 3)
