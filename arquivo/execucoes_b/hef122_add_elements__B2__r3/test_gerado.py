"""Testes gerados pela condição B2 (agente v2) para hef122_add_elements."""

import math

import pytest

from alvo import add_elements


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma apenas 21 e 3 nas primeiras 4 posições, ignorando 111 e 4000
    assert add_elements([111, 21, 3, 4000, 5, 6, 7, 8, 9], 4) == 24


def test_c2_r1():
    # [R1/normal] Todos os elementos das primeiras k posições têm no máximo dois dígitos
    assert add_elements([1, 2, 3, 4, 5], 5) == 15


def test_c3_r1():
    # [R1/normal] Nenhum dos k primeiros elementos tem até dois dígitos (todos têm três ou mais dígitos)
    assert add_elements([100, 200, 300, 5], 3) == 0


def test_c4_r1():
    # [R1/normal] Apenas os k primeiros elementos entram na soma; elementos além de k são ignorados mesmo que tenham até dois dígitos
    assert add_elements([1, 2, 3, 50, 60], 3) == 6


def test_c5_r1():
    # [R1/normal] Elementos de dois dígitos são incluídos na soma
    assert add_elements([10, 20, 30], 3) == 60


def test_c6_r1():
    # [R1/normal] Mistura de elementos de um, dois e três dígitos nas primeiras k posições
    assert add_elements([5, 99, 101, 42, 500], 4) == 146


def test_c7_r1():
    # [R1/normal] Zero é um elemento com no máximo dois dígitos e entra na soma sem alterar o total
    assert add_elements([0, 8, 0, 9], 4) == 17


def test_c8_r1():
    # [R1/normal] Ordem dos elementos é irrelevante; o resultado depende apenas do conjunto das primeiras k posições
    assert add_elements([9, 8, 7, 6, 5, 4, 3, 2, 1, 1000], 9) == 45


def test_c9_r1():
    # [R1/normal] Lista de tamanho 1 com k=1 e elemento de um dígito
    assert add_elements([7], 1) == 7


def test_c10_r1():
    # [R1/normal] Lista de tamanho 1 com k=1 e elemento de três dígitos resulta em zero
    assert add_elements([123], 1) == 0


def test_c11_r1():
    # [R1/normal] Elementos de quatro ou mais dígitos nas primeiras k posições são excluídos da soma
    assert add_elements([1000, 2000, 3, 4], 4) == 7


def test_c12_r1():
    # [R1/normal] Elementos de dois dígitos repetidos entram integralmente na soma
    assert add_elements([11, 11, 11, 11], 4) == 44


def test_c13_r1():
    # [R1/fronteira] Limite superior de dois dígitos: 99 entra na soma e 100 não
    assert add_elements([99, 100, 1], 3) == 100


def test_c14_r1():
    # [R1/fronteira] Tamanho máximo da lista (100 elementos) com k=len(arr): todos de um dígito
    assert add_elements([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 100) == 100


def test_c15_r1():
    # [R1/fronteira] Tamanho máximo da lista com k=1 (limite inferior de k) em lista de 100 elementos
    assert add_elements([5, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000], 1) == 5


def test_c16_r1():
    # [R1/fronteira] k igual ao tamanho da lista (limite superior de k) com somente o último elemento elegível
    assert add_elements([1000, 2000, 3000, 42], 4) == 42


def test_c17_r1():
    # [R1/fronteira] Lista de tamanho mínimo (1) com k=1 e elemento de dois dígitos no limite superior
    assert add_elements([99], 1) == 99


def test_c18_r1():
    # [R1/fronteira] k=2 com a segunda posição sendo o único elemento elegível (corte logo após o início)
    assert add_elements([500, 6, 700], 2) == 6


def test_c19_r1():
    # [R1/fronteira] Elemento de um dígito na primeira posição e de três dígitos na posição k: apenas o primeiro entra
    assert add_elements([9, 1, 2, 100], 4) == 12


def test_c20_r1():
    # [R1/fronteira] Lista de 100 elementos, k=100, com metade de elementos de dois dígitos e metade de três dígitos
    assert add_elements([10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100], 100) == 500


def test_c21_r1():
    # [R1/invalida] Lista vazia viola a restrição de lista não vazia (1 <= len(arr))
    with pytest.raises(Exception):
        add_elements([], 1)


def test_c22_r1():
    # [R1/invalida] k igual a zero viola a restrição 1 <= k
    with pytest.raises(Exception):
        add_elements([1, 2, 3], 0)


def test_c23_r1():
    # [R1/invalida] k maior que o tamanho da lista viola a restrição k <= len(arr)
    with pytest.raises(Exception):
        add_elements([1, 2, 3], 4)


def test_c24_r1():
    # [R1/invalida] Lista com mais de 100 elementos viola a restrição len(arr) <= 100
    with pytest.raises(Exception):
        add_elements([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 1)
