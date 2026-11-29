"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef069_search."""

import math

import pytest

from alvo import search


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 2 aparece 2 vezes (>= 2) e é o maior inteiro válido
    r = search([4, 1, 2, 2, 3, 1])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 3 aparece 3 vezes (>= 3) e é o maior válido
    r = search([1, 2, 2, 3, 3, 3, 4, 4, 4])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhum inteiro satisfaz frequência >= valor, retorna -1
    r = search([5, 5, 4, 4, 4])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c4_r1():
    # [R1/normal] Lista de um único elemento 1: frequência 1 >= 1, retorna 1
    r = search([1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/normal] Lista de um único elemento 2: frequência 1 < 2, retorna -1
    r = search([2])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c6_r1():
    # [R1/normal] Vários candidatos válidos (1 e 3); deve retornar o maior, 3
    r = search([1, 3, 3, 3, 1])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c7_r1():
    # [R1/normal] Apenas o 1 é válido (frequência 4), retorna 1
    r = search([1, 1, 1, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c8_r1():
    # [R1/normal] Elementos distintos todos com frequência 1: só o 1 é válido, retorna 1
    r = search([3, 5, 7, 9])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c9_r1():
    # [R1/normal] Elementos distintos sem nenhum com frequência >= valor, retorna -1
    r = search([2, 3, 4, 5])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c10_r1():
    # [R1/normal] Maior candidato aparece exatamente no limite (frequência = valor = 4), outros menores também válidos
    r = search([4, 4, 4, 4, 2, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c11_r1():
    # [R1/fronteira] Valor 2 com frequência 1 (abaixo do limite) e valor 1 com frequência 1 (no limite): retorna 1
    r = search([1, 2])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c12_r1():
    # [R1/fronteira] Valor 2 com frequência exatamente 2 (no limite) retorna 2
    r = search([2, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c13_r1():
    # [R1/fronteira] Valor 2 com frequência 1 (um abaixo do limite) não é válido: retorna -1
    r = search([2, 3, 3])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c14_r1():
    # [R1/fronteira] Valor 3 com frequência 2 (um abaixo do limite) não é válido; 2 com frequência 2 é válido, retorna 2
    r = search([3, 3, 2, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c15_r1():
    # [R1/fronteira] Valor 3 com frequência exatamente 3 no limite, retorna 3
    r = search([3, 3, 3])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c16_r1():
    # [R1/fronteira] Valor 1 com frequência 1 entre elementos de frequência menor; retorna 1
    r = search([1, 2, 2, 3, 3, 3, 3])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c17_r1():
    # [R1/normal] Ordem dos elementos não deve importar: mesmo conjunto do exemplo 1 embaralhado
    r = search([1, 3, 2, 1, 2, 4])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c18_r1():
    # [R1/normal] Lista com maior valor com frequência válida no meio da lista, retorna 4
    r = search([2, 4, 4, 4, 4, 3, 3])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c19_r1():
    # [R1/normal] Candidatos 1 e 2 válidos, 3 inválido; retorna 2
    r = search([3, 1, 2, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c20_r1():
    # [R1/normal] Lista longa de repetições do 1 com outros elementos inválidos; retorna 1
    r = search([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 6, 7, 8])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c21_r1():
    # [R1/normal] Lista com valores grandes sem repetições suficientes, retorna -1
    r = search([10, 20, 30])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c22_r1():
    # [R1/normal] Valores repetidos até o limite para vários inteiros; maior válido é 5
    r = search([5, 5, 5, 5, 5, 4, 4, 4, 4])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c23_r1():
    # [R1/normal] Dois valores iguais e grandes, ambos inválidos; retorna -1
    r = search([6, 6])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c24_r1():
    # [R1/fronteira] Maior valor válido exatamente igual ao tamanho da lista (frequência 2 para valor 2), com outros elementos menores
    r = search([2, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 2
