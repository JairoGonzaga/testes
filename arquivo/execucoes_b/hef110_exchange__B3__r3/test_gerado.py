"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef110_exchange."""

import math

import pytest

from alvo import exchange


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lst1 e lst2 já permitem tornar todos os pares; deve retornar YES
    r = exchange([1, 2, 3, 4], [1, 2, 3, 4])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lst2 não tem pares suficientes para cobrir os ímpares de lst1; deve retornar NO
    r = exchange([1, 2, 3, 4], [1, 5, 3, 4])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c3_r1():
    # [R1/normal] lst1 já contém apenas pares; nenhuma troca é necessária, deve retornar YES
    r = exchange([2, 4, 6], [1, 3, 5])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c4_r1():
    # [R1/normal] lst1 tem um ímpar e lst2 tem exatamente um par para trocar; deve retornar YES
    r = exchange([1, 2], [4, 3])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c5_r1():
    # [R1/normal] lst1 tem um ímpar e lst2 não tem nenhum par; deve retornar NO
    r = exchange([1, 2], [3, 5])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c6_r1():
    # [R1/normal] lst1 tem dois ímpares e lst2 tem apenas um par; a quantidade é insuficiente, deve retornar NO
    r = exchange([1, 3], [2, 5])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c7_r1():
    # [R1/normal] lst1 tem dois ímpares e lst2 tem dois pares; cada ímpar pode ser trocado por um par, deve retornar YES
    r = exchange([1, 3], [2, 4])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c8_r1():
    # [R1/normal] Ímpares em lst1 são mais que pares em lst2 mesmo com lst2 maior, mas pares de lst1 não contam; deve retornar NO
    r = exchange([1, 3, 5], [2, 4, 7])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c9_r1():
    # [R1/normal] Troca não está limitada a um elemento: três ímpares trocados por três pares de lst2, deve retornar YES
    r = exchange([1, 3, 5], [2, 4, 6])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c10_r1():
    # [R1/normal] Os pares de lst2 podem ser usados mesmo que lst2 tenha ímpares extras; deve retornar YES
    r = exchange([1, 3], [2, 3, 4])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c11_r1():
    # [R1/normal] Listas com um único elemento cada, ímpar em lst1 e par em lst2; deve retornar YES
    r = exchange([1], [2])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c12_r1():
    # [R1/normal] Listas com um único elemento cada, ímpar em lst1 e ímpar em lst2; deve retornar NO
    r = exchange([1], [3])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c13_r1():
    # [R1/fronteira] Limite de quantidade: exatamente tantos pares em lst2 quanto ímpares em lst1; deve retornar YES
    r = exchange([1, 3, 5, 7], [2, 4, 6, 8])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c14_r1():
    # [R1/fronteira] Limite de quantidade: um par a menos que o número de ímpares em lst1; deve retornar NO
    r = exchange([1, 3, 5, 7], [2, 4, 6, 9])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c15_r1():
    # [R1/fronteira] Zero como número par em lst2 e ímpar em lst1 sem outro par; deve retornar YES
    r = exchange([7], [0])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c16_r1():
    # [R1/fronteira] Números negativos: -1 é ímpar e -2 é par; deve retornar YES
    r = exchange([-1], [-2])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c17_r1():
    # [R1/fronteira] Números negativos ímpares em lst2 não servem para troca; deve retornar NO
    r = exchange([1], [-3])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c18_r1():
    # [R1/fronteira] lst1 composta apenas de zeros (pares); deve retornar YES
    r = exchange([0, 0], [1, 3])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c19_r1():
    # [R1/fronteira] lst1 com um ímpar e lst2 com um par repetido várias vezes; deve retornar YES
    r = exchange([9], [2, 2, 2])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c20_r1():
    # [R1/normal] Listas de tamanhos diferentes com exatamente pares suficientes em lst2; deve retornar YES
    r = exchange([1, 5], [2, 4, 9, 11, 13])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c21_r1():
    # [R1/normal] Listas de tamanhos diferentes sem pares suficientes em lst2; deve retornar NO
    r = exchange([1, 5, 7], [2, 9])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c22_r1():
    # [R1/invalida] Entrada fora do domínio: lst1 não vazia com lista vazia em lst2 e ímpar em lst1; as regras não definem resultado para lst2 vazia, o caso verifica apenas que a função não aceita listas vazias sem ambig
    r = exchange([1], [])
    assert type(r).__name__ == 'str'
    assert r == 'NO'
