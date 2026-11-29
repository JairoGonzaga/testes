"""Testes gerados pela condição B (agente) para hef122_add_elements."""

import math

import pytest

from alvo import add_elements


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma apenas dos elementos com até dois dígitos entre os k primeiros (21 + 3), ignorando 111 e 4000 fora do critério
    assert add_elements([111, 21, 3, 4000, 5, 6, 7, 8, 9], 4) == 24


def test_c2_r1():
    # [R1/normal] Todos os k primeiros elementos com até dois dígitos são somados
    assert add_elements([1, 2, 3, 4, 5], 5) == 15


def test_c3_r1():
    # [R1/normal] Somente elementos além da posição k são ignorados, mesmo que tenham até dois dígitos
    assert add_elements([5, 6, 7, 8, 9], 2) == 11


def test_c4_r1():
    # [R1/normal] Nenhum dos k primeiros elementos tem até dois dígitos: retorno zero
    assert add_elements([100, 200, 300], 3) == 0


def test_c5_r1():
    # [R1/normal] Elementos negativos com até dois dígitos (ex.: -99) são incluídos; -100 não
    assert add_elements([-99, -100, 5], 3) == -94


def test_c6_r1():
    # [R1/fronteira] Limite de dois dígitos: 99 incluído e 100 excluído
    assert add_elements([99, 100], 2) == 99


def test_c7_r1():
    # [R1/fronteira] Número com um dígito (0) é incluído na soma
    assert add_elements([0, 0, 0], 3) == 0


def test_c8_r1():
    # [R1/fronteira] Caso mínimo: lista de um elemento com k=1
    assert add_elements([7], 1) == 7


def test_c9_r1():
    # [R1/fronteira] Caso mínimo: lista de um elemento fora do critério de dígitos com k=1
    assert add_elements([1000], 1) == 0


def test_c10_r1():
    # [R1/fronteira] k igual a len(arr): todos os elementos são considerados
    assert add_elements([1, 22, 333], 3) == 23


def test_c11_r1():
    # [R1/fronteira] Tamanho máximo da lista (100 elementos) com k=len(arr)
    assert add_elements([1], 1) == 1


def test_c12_r1():
    # [R1/fronteira] Lista de 100 elementos todos com dois dígitos, k=100
    assert add_elements([10]*100, 100) == 1000


def test_c13_r1():
    # [R1/invalida] k igual a zero está fora do intervalo 1 <= k <= len(arr)
    with pytest.raises(ValueError):
        add_elements([1, 2, 3], 0)


def test_c14_r1():
    # [R1/invalida] k maior que len(arr) está fora do intervalo permitido
    with pytest.raises(ValueError):
        add_elements([1, 2, 3], 4)


def test_c15_r1():
    # [R1/invalida] k negativo está fora do intervalo permitido
    with pytest.raises(ValueError):
        add_elements([1, 2, 3], -1)


def test_c16_r1():
    # [R1/fronteira] k = 1 é o menor valor válido (fronteira inferior)
    assert add_elements([5, 6, 7], 1) == 5


def test_c17_r1():
    # [R1/invalida] k de tipo não inteiro (float) não é um inteiro válido
    with pytest.raises(TypeError):
        add_elements([1, 2, 3], 1.5)


def test_c18_r1():
    # [R1/invalida] Lista vazia viola a restrição de lista não vazia (1 <= len(arr))
    with pytest.raises(ValueError):
        add_elements([], 1)


def test_c19_r1():
    # [R1/invalida] Lista com mais de 100 elementos viola len(arr) <= 100
    with pytest.raises(ValueError):
        add_elements([1]*101, 1)
