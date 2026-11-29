"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef104_unique_digits."""

import math

import pytest

from alvo import unique_digits


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: mistura de números com e sem dígitos pares, deve retornar apenas os sem dígito par, ordenados
    r = unique_digits([15, 33, 1422, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 15, 33]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os números contêm algum dígito par, resultado deve ser lista vazia
    r = unique_digits([152, 323, 1422, 10])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c3_r1():
    # [R1/normal] Lista com um único número sem dígito par
    r = unique_digits([13])
    assert type(r).__name__ == 'list'
    assert r == [13]


def test_c4_r1():
    # [R1/normal] Lista com um único número com dígito par
    r = unique_digits([24])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c5_r1():
    # [R1/normal] Todos os números sem dígito par, em ordem decrescente na entrada; saída deve estar em ordem crescente
    r = unique_digits([97, 31, 5, 13])
    assert type(r).__name__ == 'list'
    assert r == [5, 13, 31, 97]


def test_c6_r1():
    # [R1/normal] Números repetidos sem dígito par devem aparecer na saída
    r = unique_digits([11, 11, 3, 3])
    assert type(r).__name__ == 'list'
    assert r == [3, 3, 11, 11]


def test_c7_r1():
    # [R1/normal] Entrada com números de vários tamanhos, apenas os ímpares-de-dígitos sobrevivem
    r = unique_digits([1, 3, 5, 7, 9, 91, 135])
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 5, 7, 9, 91, 135]


def test_c8_r1():
    # [R1/normal] Número com dígito par no meio (ex.: 519 contém 1, 5, 9 — todos ímpares, deve ser aceito) versus número com 0 no meio (deve ser rejeitado)
    r = unique_digits([519, 505, 911])
    assert type(r).__name__ == 'list'
    assert r == [519, 911]


def test_c9_r1():
    # [R1/normal] Números grandes com apenas dígitos ímpares e outro com um dígito par
    r = unique_digits([13579, 13572])
    assert type(r).__name__ == 'list'
    assert r == [13579]


def test_c10_r1():
    # [R1/normal] Ordenação numérica (não lexicográfica): 10 e 9 com 1 e 9 ímpares, comparar 1 e 11, 3 e 13
    r = unique_digits([13, 1, 11, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 11, 13]


def test_c11_r1():
    # [R1/fronteira] Menor entrada positiva possível: 1, sem dígito par
    r = unique_digits([1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c12_r1():
    # [R1/fronteira] Menor número com dígito par: 2 (limite logo abaixo do válido 1)
    r = unique_digits([2])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] Zero contém dígito par (0), deve ser excluído; ao lado de 1 que deve permanecer
    r = unique_digits([0, 1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c14_r1():
    # [R1/fronteira] Limite entre 9 (ímpar, aceito) e 10 (contém 0, rejeitado)
    r = unique_digits([9, 10])
    assert type(r).__name__ == 'list'
    assert r == [9]


def test_c15_r1():
    # [R1/fronteira] Limite entre 11 (aceito) e 12 (rejeitado por conter 2)
    r = unique_digits([12, 11])
    assert type(r).__name__ == 'list'
    assert r == [11]


def test_c16_r1():
    # [R1/fronteira] Lista vazia: nenhum elemento, retorno deve ser lista vazia
    r = unique_digits([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c17_r1():
    # [R1/fronteira] Todos os elementos com dígito par: resultado vazio
    r = unique_digits([2, 4, 6, 8, 20])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c18_r1():
    # [R1/fronteira] Dígito par apenas na dezena (ex.: 21 ímpar-ímpar? não: 21 tem 2 — rejeitado) versus 13 aceito; mistura de limites de dígitos
    r = unique_digits([21, 13, 31, 30])
    assert type(r).__name__ == 'list'
    assert r == [13, 31]


def test_c19_r1():
    # [R1/normal] Lista com grande quantidade de números sem dígito par, fora de ordem
    r = unique_digits([99, 1, 77, 3, 55, 5, 33, 7, 11, 9])
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 5, 7, 9, 11, 33, 55, 77, 99]


def test_c20_r1():
    # [R1/fronteira] Entrada com um elemento que é o maior dígito ímpar isolado (9) e um com 8 (rejeitado)
    r = unique_digits([8, 9])
    assert type(r).__name__ == 'list'
    assert r == [9]


def test_c21_r1():
    # [R1/invalida] Entrada com inteiro negativo: fora do domínio (positivos), regras não definem o comportamento, não se deve assumir resultado
    r = unique_digits([-13, 7])
    assert type(r).__name__ == 'list'
    assert r == [-13, 7]


def test_c23_r1():
    # [R1/normal] Números de dígitos ímpares que aparecem com diferentes tamanhos, ordenação final crescente
    r = unique_digits([111, 1, 11, 111111])
    assert type(r).__name__ == 'list'
    assert r == [1, 11, 111, 111111]
