"""Testes gerados pela condição B2 (agente v2) para hef085_add."""

import math

import pytest

from alvo import add


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: pares em índices ímpares de [4,2,6,7] somam 2
    assert add([4, 2, 6, 7]) == 2


def test_c2_r1():
    # [R1/normal] Lista de um único elemento: não há índice ímpar, soma deve ser 0
    assert add([4]) == 0


def test_c3_r1():
    # [R1/normal] Dois elementos, o de índice ímpar é par: soma o valor do índice 1
    assert add([1, 2]) == 2


def test_c4_r1():
    # [R1/normal] Dois elementos, o de índice ímpar é ímpar: resultado 0
    assert add([2, 3]) == 0


def test_c5_r1():
    # [R1/normal] Todos os elementos pares em índices ímpares são somados
    assert add([1, 2, 3, 4, 5, 6]) == 12


def test_c6_r1():
    # [R1/normal] Elementos pares em índices pares são ignorados
    assert add([2, 1, 4, 3, 6, 5]) == 0


def test_c7_r1():
    # [R1/normal] Mistura de pares e ímpares em índices ímpares: só os pares entram (8+10+12)
    assert add([0, 3, 5, 8, 7, 10, 9, 12]) == 30


def test_c8_r1():
    # [R1/normal] Somente elementos ímpares em índices ímpares resultam em 0
    assert add([9, 1, 7, 3, 5, 7]) == 0


def test_c9_r1():
    # [R1/normal] Zero em índice ímpar é par e deve ser somado (contribui 0)
    assert add([5, 0, 5, 0]) == 0


def test_c10_r1():
    # [R1/normal] Valores negativos pares em índices ímpares são somados com sinal
    assert add([1, -2, 3, -4]) == -6


def test_c11_r1():
    # [R1/normal] Negativo par e positivo par em índices ímpares se cancelam parcialmente
    assert add([0, -4, 0, 6]) == 2


def test_c12_r1():
    # [R1/normal] Índice ímpar com valor par grande é somado corretamente
    assert add([1, 1000, 1, 2000]) == 3000


def test_c13_r1():
    # [R1/normal] Lista longa com pares em todos os índices ímpares
    assert add([0, 2, 0, 4, 0, 6, 0, 8, 0, 10]) == 30


def test_c14_r1():
    # [R1/normal] Índices pares ímpares e índices ímpares pares
    assert add([1, 2, 3, 4, 5, 8, 7, 10]) == 24


def test_c15_r1():
    # [R1/fronteira] Limite inferior: lista com apenas um elemento par no índice 0 não entra
    assert add([8]) == 0


def test_c16_r1():
    # [R1/fronteira] Limite no último índice ímpar de lista de tamanho par, todos ímpares
    assert add([1, 3, 5, 7]) == 0


def test_c17_r1():
    # [R1/fronteira] Lista de tamanho ímpar: último elemento (índice par) não entra
    assert add([1, 2, 3, 4, 6]) == 6


def test_c18_r1():
    # [R1/fronteira] Lista de tamanho 2 com par no índice 1 (menor caso com índice ímpar válido)
    assert add([7, 10]) == 10


def test_c19_r1():
    # [R1/fronteira] Valor grande em índice ímpar, verificando que a soma não se limita a pequenos valores
    assert add([0, 1000000]) == 1000000


def test_c20_r1():
    # [R1/invalida] Lista vazia viola a pré-condição de lista não vazia
    with pytest.raises(ValueError):
        add([])
