import pytest
from alvo import triangle_area


# R1 — Área de triângulo = (base * altura) / 2, conforme exemplo da docstring.

def test_r1_exemplo_da_docstring():
    # Exemplo explícito da especificação: triangle_area(5, 3) == 7.5
    assert triangle_area(5, 3) == 7.5


def test_r1_base_e_altura_pares_inteiros():
    # (4 * 2) / 2 = 4.0
    assert triangle_area(4, 2) == 4.0


def test_r1_resultado_fracionario():
    # (3 * 3) / 2 = 4.5
    assert triangle_area(3, 3) == 4.5


def test_r1_base_zero_resulta_em_area_zero():
    # Valor-limite: lado nulo produz área nula pela fórmula (a * h) / 2.
    assert triangle_area(0, 10) == 0


def test_r1_altura_zero_resulta_em_area_zero():
    # Valor-limite: altura nula produz área nula pela fórmula (a * h) / 2.
    assert triangle_area(10, 0) == 0


def test_r1_valores_decimais():
    # (2.5 * 4.0) / 2 = 5.0
    assert triangle_area(2.5, 4.0) == pytest.approx(5.0)


def test_r1_valores_grandes():
    # (1000 * 500) / 2 = 250000.0
    assert triangle_area(1000, 500) == 250000.0
