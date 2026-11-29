"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef110_exchange."""

import math

import pytest

from alvo import exchange


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lst1 ja e toda par, deve retornar YES
    r = exchange([2, 4, 6], [1, 3, 5])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lst1 tem impares e lst2 nao tem pares suficientes, deve retornar NO
    r = exchange([1, 2, 3, 4], [1, 5, 3, 4])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: lst2 tem pares suficientes para trocar pelos impares de lst1, deve retornar YES
    r = exchange([1, 2, 3, 4], [1, 2, 3, 4])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c4_r1():
    # [R1/normal] lst1 tem um impar e lst2 tem um par, troca possivel, deve retornar YES
    r = exchange([1, 2], [2, 3])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c5_r1():
    # [R1/normal] lst1 tem um impar e lst2 nao tem nenhum par, deve retornar NO
    r = exchange([1, 2], [3, 5])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c6_r1():
    # [R1/normal] lst1 tem dois impares e lst2 tem apenas um par, deve retornar NO
    r = exchange([1, 3], [2, 5])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c7_r1():
    # [R1/normal] lst1 tem dois impares e lst2 tem dois pares, deve retornar YES
    r = exchange([1, 3], [2, 4])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c8_r1():
    # [R1/normal] lst1 tem tres impares e lst2 tem tres pares, deve retornar YES
    r = exchange([1, 3, 5], [2, 4, 6])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c9_r1():
    # [R1/normal] Sem limite de trocas: lst2 com muitos pares deve permitir trocar todos os impares de lst1, deve retornar YES
    r = exchange([1, 3, 5, 7], [2, 4, 6, 8, 10])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c10_r1():
    # [R1/normal] Mistura com zero: lst1 tem impar e lst2 tem apenas zero como par, deve retornar YES
    r = exchange([1, 4], [0, 7])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c11_r1():
    # [R1/normal] Numeros negativos pares e impares, troca possivel com lst2 contendo par negativo, deve retornar YES
    r = exchange([-1, 2], [-4, 3])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c12_r1():
    # [R1/fronteira] Listas com um unico elemento impar em lst1 e um par em lst2, deve retornar YES
    r = exchange([1], [2])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c13_r1():
    # [R1/fronteira] Listas com um unico elemento impar em lst1 e impar em lst2, deve retornar NO
    r = exchange([1], [3])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c14_r1():
    # [R1/fronteira] Listas com um unico elemento par em lst1 (ja valido), lst2 impar, deve retornar YES
    r = exchange([2], [3])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c15_r1():
    # [R1/fronteira] lst1 com um impar e lst2 com exatamente um par, limite de suficiencia, deve retornar YES
    r = exchange([9], [8])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c16_r1():
    # [R1/fronteira] lst1 com dois impares e lst2 com exatamente um par, logo abaixo do limite, deve retornar NO
    r = exchange([1, 3, 4], [2])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c17_r1():
    # [R1/fronteira] lst1 com todos pares e lst2 vazia-em-pares (so impares), limite de nenhuma troca necessaria, deve retornar YES
    r = exchange([10, 12], [1])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c18_r1():
    # [R1/fronteira] lst1 com impares e lst2 com um par repetido varias vezes, deve retornar YES
    r = exchange([1, 5], [2, 2])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c19_r1():
    # [R1/normal] Listas de tamanhos diferentes, lst2 maior com pares suficientes, deve retornar YES
    r = exchange([1, 3], [2, 4, 5, 7])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c20_r1():
    # [R1/normal] Listas de tamanhos diferentes, lst1 maior com impares em excesso, deve retornar NO
    r = exchange([1, 3, 5, 6], [2])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c21_r1():
    # [R1/invalida] Entrada invalida: lst1 vazia, a docstring afirma que listas nao sao vazias, comportamento indefinido
    r = exchange([], [1, 2])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c22_r1():
    # [R1/invalida] Entrada invalida: lst2 vazia, a docstring afirma que listas nao sao vazias, comportamento indefinido
    r = exchange([1, 2], [])
    assert type(r).__name__ == 'str'
    assert r == 'NO'
