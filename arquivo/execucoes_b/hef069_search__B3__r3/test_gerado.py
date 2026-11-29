"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef069_search."""

import math

import pytest

from alvo import search


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: 2 aparece 2 vezes (>= 2) e é o maior valor válido
    r = search([4, 1, 2, 2, 3, 1])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: 3 aparece 3 vezes (>= 3), maior valor válido
    r = search([1, 2, 2, 3, 3, 3, 4, 4, 4])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: nenhum inteiro satisfaz frequência >= valor, retorna -1
    r = search([5, 5, 4, 4, 4])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c4_r1():
    # [R1/fronteira] Lista de um único elemento 1: frequência 1 >= valor 1, retorna 1
    r = search([1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/fronteira] Lista de um único elemento 2: frequência 1 < valor 2, retorna -1
    r = search([2])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c6_r1():
    # [R1/fronteira] Frequência exatamente igual ao valor (2 aparece 2 vezes), sem candidatos maiores
    r = search([2, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c7_r1():
    # [R1/fronteira] Frequência uma unidade abaixo do valor (2 aparece 1 vez), retorna -1
    r = search([2, 3])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c8_r1():
    # [R1/fronteira] Frequência exatamente igual ao valor para o maior inteiro (3 aparece 3 vezes) entre candidatos menores
    r = search([1, 3, 3, 3])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c9_r1():
    # [R1/fronteira] Valor 1 com frequência 1 é o único candidato válido, retorna 1
    r = search([1, 2, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c10_r1():
    # [R1/normal] Vários candidatos válidos: deve retornar o MAIOR (4 e 2 válidos, retorna 4)
    r = search([2, 2, 4, 4, 4, 4])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c11_r1():
    # [R1/normal] Ordem dos elementos não deve afetar o resultado (mesmo conteúdo do C1 embaralhado)
    r = search([1, 3, 2, 1, 2, 4])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c12_r1():
    # [R1/normal] Inteiro 1 com alta frequência é válido (frequência >= 1), mas outro maior pode ser escolhido se válido
    r = search([1, 1, 1, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/normal] Nenhum valor válido com valores grandes e frequências baixas, retorna -1
    r = search([10, 9, 8, 7])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c14_r1():
    # [R1/normal] Maior valor válido está no meio da lista, não nas extremidades (3 válido, 4 não)
    r = search([4, 3, 3, 3, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c16_r1():
    # [R1/normal] Todos os elementos iguais a 5 com frequência 5 é válido, retorna 5
    r = search([5, 5, 5, 5, 5])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c17_r1():
    # [R1/fronteira] Todos os elementos iguais a 5 com frequência 4 (abaixo do valor), retorna -1
    r = search([5, 5, 5, 5])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c18_r1():
    # [R1/normal] Lista com apenas valores que não atingem frequência mínima, mas um deles atinge após repetição parcial
    r = search([3, 3, 3, 2, 2])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c19_r1():
    # [R1/normal] Mistura de valores válidos e inválidos, retorna o maior válido (2 válido, 3 não)
    r = search([3, 2, 2, 1, 5])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c20_r1():
    # [R1/normal] Lista com dois valores iguais ao maior candidato, verificando contagem total
    r = search([6, 6, 6, 6, 6, 6])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c21_r1():
    # [R1/normal] Valor 2 com frequência 3 (acima do mínimo) é válido, retorna 2
    r = search([2, 2, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c22_r1():
    # [R1/normal] Lista com um valor válido de frequência alta e um maior com frequência insuficiente
    r = search([2, 2, 2, 2, 5])
    assert type(r).__name__ == 'int'
    assert r == 2
