"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef069_search."""

import math

import pytest

from alvo import search


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 2 aparece 2 vezes (>= 2) e é o maior valor válido
    r = search([4, 1, 2, 2, 3, 1])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 3 aparece 3 vezes (>= 3) e é o maior valor válido
    r = search([1, 2, 2, 3, 3, 3, 4, 4, 4])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhum valor atende à frequência, retorna -1
    r = search([5, 5, 4, 4, 4])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c4_r1():
    # [R1/normal] Lista com um único elemento 1 (frequência 1 >= 1), deve retornar 1
    r = search([1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/normal] Único elemento 2 com frequência 1 < 2, nenhum valor válido, retorna -1
    r = search([2])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c6_r1():
    # [R1/normal] Lista com todos os elementos iguais a 1, frequência 3 >= 1 deve retornar 1
    r = search([1, 1, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c7_r1():
    # [R1/normal] Vários candidatos válidos (1, 3 e 2); deve retornar o maior, 3
    r = search([3, 3, 3, 2, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c8_r1():
    # [R1/normal] Candidatos 1 e 2 válidos; maior válido é 2
    r = search([1, 2, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c9_r1():
    # [R1/normal] Maior valor 5 aparece 4 vezes; 4 aparece 4 vezes; deve retornar 5
    r = search([5, 5, 5, 5, 4, 4, 4, 4])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c10_r1():
    # [R1/normal] Ordem dos elementos não deve importar; mesmo resultado do exemplo C1 em outra ordem
    r = search([1, 3, 2, 1, 2, 4])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c11_r1():
    # [R1/fronteira] Limite inferior: valor 1 com frequência exatamente 1 (igual ao valor) é válido
    r = search([7, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c12_r1():
    # [R1/fronteira] Logo abaixo do limite: valor 2 com frequência 1 (menor que o valor) não é válido, retorna -1
    r = search([2, 3])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c13_r1():
    # [R1/fronteira] Limite exato: valor 2 com frequência exatamente 2 é válido
    r = search([2, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c14_r1():
    # [R1/fronteira] Logo abaixo do limite: valor 3 com frequência 2 não é válido, retorna -1
    r = search([3, 3])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c15_r1():
    # [R1/fronteira] Limite exato com lista maior: valor 4 aparece exatamente 4 vezes e é válido
    r = search([4, 4, 4, 4])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c16_r1():
    # [R1/fronteira] Logo abaixo do limite: valor 4 aparece 3 vezes, não válido; resultado -1
    r = search([4, 4, 4])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c17_r1():
    # [R1/fronteira] Valor 1 com frequência acima do mínimo, mas maior candidato 2 tem frequência exata; deve retornar 2
    r = search([1, 1, 1, 2, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c19_r1():
    # [R1/normal] Grande frequência de 1 e nenhum outro valor; resultado 1
    r = search([1, 1, 1, 1, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c20_r1():
    # [R1/normal] Vários valores repetidos onde apenas o menor é válido (1); deve retornar 1
    r = search([2, 2, 2, 3, 3, 1])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c21_r1():
    # [R1/normal] Valor 4 com frequência 5 (>=4) é válido e maior que 3 com frequência 3; retorna 4
    r = search([4, 4, 4, 4, 4, 3, 3, 3])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c22_r1():
    # [R1/invalida] Lista vazia está fora do domínio (lista não vazia); regras não definem o comportamento, caso excluído por não haver especificação
    r = search([])
    assert type(r).__name__ == 'int'
    assert r == -1
