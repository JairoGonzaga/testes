import pytest
from alvo import triangle_area


# R1 — Área de triângulo = (base * altura) / 2 (exemplo da docstring: triangle_area(5, 3) == 7.5)

def test_r1_exemplo_da_docstring():
    assert triangle_area(5, 3) == 7.5


def test_r1_base_e_altura_inteiras_resultado_inteiro_quando_par():
    assert triangle_area(4, 6) == 12.0


def test_r1_base_e_altura_iguais():
    assert triangle_area(10, 10) == 50.0


def test_r1_valores_de_ponto_flutuante():
    assert triangle_area(2.5, 4.0) == pytest.approx(5.0)


def test_r1_resultado_fracionario():
    assert triangle_area(1, 1) == pytest.approx(0.5)


def test_r1_ordem_dos_argumentos_nao_altera_resultado_para_produto_igual():
    # Área = a * h / 2, logo a multiplicação é comutativa
    assert triangle_area(3, 8) == triangle_area(8, 3)


# R1 — Valores-limite: lado/altura zero resultam em área zero

def test_r1_limite_base_zero():
    assert triangle_area(0, 5) == 0


def test_r1_limite_altura_zero():
    assert triangle_area(5, 0) == 0


def test_r1_limite_ambos_zero():
    assert triangle_area(0, 0) == 0
