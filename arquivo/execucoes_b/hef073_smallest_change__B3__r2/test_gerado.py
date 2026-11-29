"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef073_smallest_change."""

import math

import pytest

from alvo import smallest_change


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com 8 elementos: arr[0] vs arr[7] (1 vs 6), arr[1] vs arr[6] (2 vs 9), arr[2] vs arr[5] (3 vs 7), arr[3] vs arr[4] (5 vs 4), exige 4 mudanças
    r = smallest_change([1, 2, 3, 5, 4, 7, 9, 6])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com 7 elementos: apenas o par (4,2) em arr[1] vs arr[5] exige 1 mudança
    r = smallest_change([1, 2, 3, 4, 3, 2, 2])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring já palindrômico de tamanho ímpar: nenhuma mudança necessária
    r = smallest_change([1, 2, 3, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/normal] Palíndromo de tamanho par já correto: 0 mudanças
    r = smallest_change([1, 2, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/normal] Par de elementos diferentes em lista de 2 elementos: exige 1 mudança
    r = smallest_change([1, 2])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/normal] Lista com todos os elementos iguais: já é palíndromo, 0 mudanças
    r = smallest_change([5, 5, 5, 5])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/normal] Duas diferenças independentes em lista de 4 elementos: [1,2,3,4] tem pares (1,4) e (2,3) diferentes, exige 2 mudanças
    r = smallest_change([1, 2, 3, 4])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c8_r1():
    # [R1/normal] Lista com números negativos: [-1, 0, 3] tem pares (-1,3) diferentes, exige 1 mudança
    r = smallest_change([-1, 0, 3])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c9_r1():
    # [R1/normal] Elemento central sem par não conta como diferença: [1, 2, 9, 3, 1] é palíndromo ignorando o meio? Pares (1,1) e (2,3) diferem, exige 1 mudança
    r = smallest_change([1, 2, 9, 3, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c10_r1():
    # [R1/normal] Mesmos valores espelhados em ordem diferente: [1,2,3,1,2,3] tem pares (1,3),(2,1),(3,2) todos diferentes, exige 3 mudanças
    r = smallest_change([1, 2, 3, 1, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c11_r1():
    # [R1/fronteira] Limite inferior: lista vazia já é palíndromo, 0 mudanças
    r = smallest_change([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] Limite: lista com um único elemento é palíndromo, 0 mudanças
    r = smallest_change([7])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/fronteira] Limite: lista de dois elementos iguais, 0 mudanças
    r = smallest_change([4, 4])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/fronteira] Limite: lista de três elementos com extremos diferentes, 1 mudança
    r = smallest_change([1, 5, 2])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/fronteira] Limite: lista de três elementos com extremos iguais e meio diferente, 0 mudanças
    r = smallest_change([3, 9, 3])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] Limite: lista de tamanho 5 com somente o par externo diferente, 1 mudança
    r = smallest_change([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c17_r1():
    # [R1/fronteira] Limite: lista de dois elementos com valores zero e negativo diferentes, 1 mudança
    r = smallest_change([0, -1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/normal] Lista longa com muitas diferenças: [1,1,1,2,2,2,3,3,3] exige pares (1,3),(1,3),(1,2),(1,2)... verificar mínimo de mudanças em 9 elementos
    r = smallest_change([1, 1, 1, 2, 2, 2, 3, 3, 3])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c19_r1():
    # [R1/normal] Lista com repetições que já formam palíndromo ao longo de todo o tamanho par: [7,8,9,9,8,7], 0 mudanças
    r = smallest_change([7, 8, 9, 9, 8, 7])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c20_r1():
    # [R1/normal] Lista com zeros e um valor distinto nas pontas: [0,1,0,0], par (0,0) e (1,0), exige 1 mudança
    r = smallest_change([0, 1, 0, 0])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c21_r1():
    # [R1/normal] Lista com dois pares diferentes simetricamente posicionados: [4,6,1,1,5,4] pares (4,4),(6,5),(1,1), exige 1 mudança
    r = smallest_change([4, 6, 1, 1, 5, 4])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c22_r1():
    # [R1/fronteira] Limite: valores grandes positivos e negativos nos extremos diferentes, 1 mudança
    r = smallest_change([1000000, 5, -1000000])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c24_r1():
    # [R1/invalida] Entrada inválida: string em vez de lista de inteiros, regras não definem o comportamento
    r = smallest_change('abc')
    assert type(r).__name__ == 'int'
    assert r == 1
