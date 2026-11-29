"""Testes gerados pela condição B (agente) para hef110_exchange."""

import math

import pytest

from alvo import exchange


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lst1 ja possui apenas pares e lst2 tambem; deve retornar YES
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == 'YES'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lst2 nao tem pares suficientes para substituir os impares de lst1; deve retornar NO
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == 'NO'


def test_c3_r1():
    # [R1/normal] Quantidade de impares em lst1 igual a quantidade de pares em lst2; troca possivel, deve retornar YES
    assert exchange([1, 3], [2, 4]) == 'YES'


def test_c4_r1():
    # [R1/normal] lst2 tem mais pares do que o necessario para trocar os impares de lst1; deve retornar YES
    assert exchange([1, 3], [2, 4, 6]) == 'YES'


def test_c5_r1():
    # [R1/normal] lst2 tem pares insuficientes (1 par para 2 impares em lst1); deve retornar NO
    assert exchange([1, 3], [2, 5]) == 'NO'


def test_c6_r1():
    # [R1/normal] lst2 contem apenas impares, nenhuma troca resolve lst1 com impares; deve retornar NO
    assert exchange([1], [3, 5, 7]) == 'NO'


def test_c7_r1():
    # [R1/fronteira] Listas de um unico elemento, lst1 impar e lst2 par; troca possivel, deve retornar YES
    assert exchange([1], [2]) == 'YES'


def test_c8_r1():
    # [R1/fronteira] Listas de um unico elemento, ambos impares; nao ha como tornar lst1 par, deve retornar NO
    assert exchange([1], [3]) == 'NO'


def test_c9_r1():
    # [R1/fronteira] lst1 com um unico elemento par e lst2 com impares; lst1 ja e totalmente par, deve retornar YES
    assert exchange([2], [1, 3]) == 'YES'


def test_c10_r1():
    # [R1/normal] Numeros negativos pares em lst2 podem ser usados na troca; deve retornar YES
    assert exchange([1, -3], [-2, 4]) == 'YES'


def test_c11_r1():
    # [R1/normal] Zero e par; lst2 com zero suficiente para trocar o impar de lst1; deve retornar YES
    assert exchange([5], [0]) == 'YES'


def test_c12_r1():
    # [R1/normal] lst1 ja composta apenas de pares, lst2 com impares; nenhuma troca necessaria, deve retornar YES
    assert exchange([2, 4, 6], [1, 3, 5]) == 'YES'


def test_c13_r1():
    # [R1/normal] Sem limite na quantidade de elementos trocados: muitos impares em lst1 sao cobertos por muitos pares em lst2; deve retornar YES
    assert exchange([1, 3, 5, 7, 9], [2, 4, 6, 8, 10]) == 'YES'


def test_c14_r1():
    # [R1/normal] Listas com valores grandes; pares suficientes em lst2 para trocar os impares de lst1; deve retornar YES
    assert exchange([10**6 + 1], [10**6]) == 'YES'


def test_c15_r1():
    # [R1/fronteira] lst2 tem exatamente um par a menos que o necessario; deve retornar NO
    assert exchange([1, 3, 5], [2, 4, 7]) == 'NO'
