import pytest
from alvo import triangle_area


# R1 — Área de triângulo = (base * altura) / 2, conforme exemplo da docstring.

def test_r1_exemplo_da_docstring():
    # Exemplo explícito da docstring: triangle_area(5, 3) == 7.5
    assert triangle_area(5, 3) == 7.5


def test_r1_base_e_altura_inteiras_resultado_par():
    # (4 * 6) / 2 = 12
    assert triangle_area(4, 6) == 12


def test_r1_base_e_altura_inteiras_resultado_impar():
    # (3 * 5) / 2 = 7.5
    assert triangle_area(3, 5) == 7.5


def test_r1_base_e_altura_iguais():
    # (4 * 4) / 2 = 8
    assert triangle_area(4, 4) == 8


def test_r1_base_e_altura_decimais():
    # (2.5 * 4) / 2 = 5.0
    assert triangle_area(2.5, 4) == pytest.approx(5.0)


def test_r1_ordem_dos_argumentos_importa_apenas_pelo_produto():
    # A área é o produto dividido por 2, logo a ordem não altera o resultado.
    assert triangle_area(3, 8) == triangle_area(8, 3)


def test_r1_resultado_proporcional_a_base():
    # Dobrar a base dobra a área.
    assert triangle_area(10, 4) == pytest.approx(2 * triangle_area(5, 4))


def test_r1_resultado_proporcional_a_altura():
    # Dobrar a altura dobra a área.
    assert triangle_area(5, 10) == pytest.approx(2 * triangle_area(5, 5))


# Valores-limite — R1 (lados de tamanho zero)

def test_r1_limite_base_zero_resulta_em_area_zero():
    # (0 * 3) / 2 = 0
    assert triangle_area(0, 3) == 0


def test_r1_limite_altura_zero_resulta_em_area_zero():
    # (5 * 0) / 2 = 0
    assert triangle_area(5, 0) == 0


def test_r1_limite_ambos_zero_resulta_em_area_zero():
    # (0 * 0) / 2 = 0
    assert triangle_area(0, 0) == 0


# Valores-limite — R1 (valores muito pequenos e muito grandes)

def test_r1_limite_valores_fracionarios_pequenos():
    # (0.001 * 0.002) / 2 = 0.000001
    assert triangle_area(0.001, 0.002) == pytest.approx(0.000001)


def test_r1_limite_valores_grandes():
    # (1_000_000 * 2_000_000) / 2 = 1_000_000_000_000
    assert triangle_area(1_000_000, 2_000_000) == 1_000_000_000_000
