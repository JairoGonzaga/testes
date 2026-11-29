import math

import pytest

from alvo import find_zero, poly


# R1 — find_zero encontra x tal que poly(x) = 0 (um único zero, qualquer um)

def test_r1_exemplo_docstring_linear():
    # f(x) = 1 + 2x  ->  x = -0.5
    assert round(find_zero([1, 2]), 2) == -0.5


def test_r1_exemplo_docstring_cubico():
    # (x - 1)(x - 2)(x - 3) = -6 + 11x - 6x^2 + x^3  ->  um dos zeros, ex.: 1.0
    assert round(find_zero([-6, 11, -6, 1]), 2) == 1.0


def test_r1_resultado_satisfaz_poly_igual_zero_linear():
    xs = [1, 2]
    x = find_zero(xs)
    assert poly(xs, x) == pytest.approx(0, abs=1e-6)


def test_r1_resultado_satisfaz_poly_igual_zero_cubico():
    xs = [-6, 11, -6, 1]
    x = find_zero(xs)
    assert poly(xs, x) == pytest.approx(0, abs=1e-6)


def test_r1_retorna_um_unico_zero_quando_ha_varios():
    # Polinômio com três zeros: deve retornar um único valor (escalar)
    xs = [-6, 11, -6, 1]
    x = find_zero(xs)
    assert isinstance(x, (int, float))
    assert poly(xs, x) == pytest.approx(0, abs=1e-6)


# R1 (restrição de entrada) — a função só aceita listas com número PAR de
# coeficientes e com maior coeficiente não nulo, pois só assim garante solução.

def test_r1_lista_com_numero_par_de_coeficientes_e_valida():
    # 2 coeficientes (par) com maior coeficiente não nulo
    x = find_zero([3, 4])
    assert poly([3, 4], x) == pytest.approx(0, abs=1e-6)


def test_r1_lista_com_quatro_coeficientes_e_valida():
    # 4 coeficientes (par), maior coeficiente não nulo
    xs = [-6, 11, -6, 1]
    x = find_zero(xs)
    assert poly(xs, x) == pytest.approx(0, abs=1e-6)


def test_r1_entrada_com_numero_impar_de_coeficientes_e_invalida():
    # Número ímpar de coeficientes está fora do contrato da função
    with pytest.raises(Exception):
        find_zero([1, 2, 3])


def test_r1_entrada_com_maior_coeficiente_nulo_e_invalida():
    # Maior coeficiente não nulo é pré-condição; [1, 2, 0, 0] tem maior coef. nulo
    with pytest.raises(Exception):
        find_zero([1, 2, 0, 0])
