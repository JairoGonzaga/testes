"""Testes de regressão para derivative (HumanEval/62 - HumanEvalFix)."""

import pytest

from alvo import derivative


# R1 — Derivada de polinômio: retorna os coeficientes da derivada, mesma forma.

def test_r1_exemplo_docstring_quinco_coeficientes():
    assert derivative([3, 1, 2, 4, 5]) == [1, 4, 12, 20]


def test_r1_exemplo_docstring_tres_coeficientes():
    assert derivative([1, 2, 3]) == [2, 6]


def test_r1_dois_coeficientes_gera_um_coeficiente():
    assert derivative([5, 7]) == [7]


def test_r1_termo_constante_some_na_derivada():
    # xs[0] não aparece no resultado, pois multiplica i = 0
    assert derivative([100, 3, 4]) == [3, 8]


def test_r1_coeficientes_zero_resultam_em_zero():
    assert derivative([0, 0, 0, 0]) == [0, 0, 0]


def test_r1_coeficientes_negativos_preservam_sinal():
    assert derivative([1, -2, -3, 4]) == [-2, -6, 12]


def test_r1_coeficientes_mistos_com_zeros():
    assert derivative([0, 1, 0, 3]) == [1, 0, 9]


def test_r1_potencias_altas():
    assert derivative([0, 0, 0, 0, 1]) == [0, 0, 0, 4]


# R1 — Casos-limite de tamanho da entrada.

def test_r1_lista_com_um_elemento_retorna_lista_vazia():
    # enumerate gera apenas (0, x); [1:] descarta -> lista vazia
    assert derivative([42]) == []


def test_r1_lista_vazia_retorna_lista_vazia():
    assert derivative([]) == []


def test_r1_lista_com_um_elemento_zero():
    assert derivative([0]) == []


# R1 — Tipos numéricos não inteiros (comportamento atual do código).

def test_r1_coeficientes_float_retornam_float():
    assert derivative([1.5, 2.0, 3.0]) == [2.0, 6.0]


def test_r1_coeficientes_float_com_termo_constante_fracionario():
    assert derivative([0.5, 0.25, 0.75]) == [0.25, 1.5]


# R1 — Entradas inválidas: o código não valida, então o comportamento atual
# para tipos incompatíveis é levantar exceção do próprio Python.

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        derivative(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        derivative(5)


def test_r1_coeficiente_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        derivative([1, "a", 3])


# R1 — Mutabilidade: a entrada não deve ser alterada.

def test_r1_entrada_nao_e_modificada():
    xs = [3, 1, 2, 4, 5]
    derivative(xs)
    assert xs == [3, 1, 2, 4, 5]


def test_r1_retorno_e_nova_lista():
    xs = [1, 2, 3]
    resultado = derivative(xs)
    assert resultado is not xs
