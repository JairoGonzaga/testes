"""Testes gerados pela condição B (agente) para hef122_add_elements."""

import math

import pytest

from alvo import add_elements


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma dos elementos com até dois dígitos entre os k primeiros (21 + 3, ignorando 111)
    assert add_elements([111, 21, 3, 4000, 5, 6, 7, 8, 9], 4) == 24


def test_c2_r1():
    # [R1/normal] Todos os elementos dos k primeiros têm no máximo dois dígitos; soma de todos eles
    assert add_elements([1, 2, 3, 4, 5], 5) == 15


def test_c3_r1():
    # [R1/normal] Nenhum dos k primeiros elementos tem até dois dígitos; retorno deve ser 0
    assert add_elements([100, 200, 300, 4, 5], 3) == 0


def test_c4_r1():
    # [R1/normal] Apenas os k primeiros elementos são considerados; elementos após a posição k não entram na soma mesmo que tenham até dois dígitos
    assert add_elements([1, 2, 300, 4, 5], 2) == 3


def test_c5_r1():
    # [R1/normal] Elementos negativos com até dois dígitos (ex.: -5, -99) entram na soma; verifica soma correta com sinal
    assert add_elements([-5, -99, -100, 7], 4) == -97


def test_c6_r1():
    # [R1/fronteira] Valor de fronteira de dois dígitos: 99 deve ser incluído e 100 excluído
    assert add_elements([99, 100, 9], 3) == 108


def test_c7_r1():
    # [R1/fronteira] Valor de fronteira inferior de um dígito: 0 tem até dois dígitos e deve ser somado sem alterar o total
    assert add_elements([0, 50, 1000], 3) == 50


def test_c8_r1():
    # [R1/fronteira] Tamanho mínimo do array (len = 1) com k = 1 (mínimo permitido)
    assert add_elements([7], 1) == 7


def test_c9_r1():
    # [R1/fronteira] k igual a len(arr): todos os elementos são considerados
    assert add_elements([111, 21, 3, 4000, 5, 6, 7, 8, 9], 9) == 79


def test_c10_r1():
    # [R1/fronteira] Tamanho máximo do array (len = 100) com k = 100 e todos os elementos de um dígito
    assert add_elements([1]*100, 100) == 100


def test_c11_r1():
    # [R1/fronteira] k = 1 com arr de tamanho maior que 1: apenas o primeiro elemento é considerado
    assert add_elements([5, 6, 7], 1) == 5


def test_c12_r1():
    # [R1/invalida] k = 0 viola a restrição 1 <= k; a função deve rejeitar a entrada
    with pytest.raises(ValueError):
        add_elements([1, 2, 3], 0)


def test_c13_r1():
    # [R1/invalida] k maior que len(arr) viola a restrição k <= len(arr)
    with pytest.raises(ValueError):
        add_elements([1, 2, 3], 4)


def test_c14_r1():
    # [R1/invalida] k negativo viola a restrição 1 <= k
    with pytest.raises(ValueError):
        add_elements([1, 2, 3], -1)


def test_c15_r1():
    # [R1/invalida] Array vazio viola a restrição 1 <= len(arr)
    with pytest.raises(ValueError):
        add_elements([], 1)


def test_c16_r1():
    # [R1/invalida] Array com mais de 100 elementos viola a restrição len(arr) <= 100
    with pytest.raises(ValueError):
        add_elements([1]*101, 1)
