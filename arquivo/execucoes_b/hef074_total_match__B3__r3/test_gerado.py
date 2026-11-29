"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef074_total_match."""

import math

import pytest

from alvo import total_match


def test_c1_r1():
    # [R1/normal] Listas vazias: ambas têm 0 caracteres, empate, retorna a primeira (vazia)
    r = total_match([], [])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c2_r1():
    # [R1/normal] Primeira lista tem menos caracteres totais (4 vs 6), retorna a primeira
    r = total_match(['hi', 'ab'], ['abc', 'def'])
    assert type(r).__name__ == 'list'
    assert r == ['hi', 'ab']


def test_c3_r1():
    # [R1/normal] Segunda lista tem menos caracteres totais, retorna a segunda
    r = total_match(['abc', 'def'], ['hi', 'ab'])
    assert type(r).__name__ == 'list'
    assert r == ['hi', 'ab']


def test_c4_r1():
    # [R1/normal] Empate de caracteres com strings de tamanhos diferentes: retorna a primeira
    r = total_match(['abcd'], ['ab', 'cd'])
    assert type(r).__name__ == 'list'
    assert r == ['abcd']


def test_c5_r1():
    # [R1/normal] Empate com listas de comprimentos diferentes, retorna a primeira
    r = total_match(['a', 'b', 'c'], ['xyz'])
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b', 'c']


def test_c6_r1():
    # [R1/normal] Exemplo da docstring: 'hi'+'admin' (7) vs 'hI'+'Hi' (4), retorna a segunda
    r = total_match(['hi', 'admin'], ['hI', 'Hi'])
    assert type(r).__name__ == 'list'
    assert r == ['hI', 'Hi']


def test_c7_r1():
    # [R1/normal] Exemplo da docstring: primeira lista tem menos caracteres que a segunda com 4 strings
    r = total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project'])
    assert type(r).__name__ == 'list'
    assert r == ['hi', 'admin']


def test_c8_r1():
    # [R1/normal] Exemplo da docstring: 7 caracteres contra 6, retorna a segunda lista
    r = total_match(['hi', 'admin'], ['hI', 'hi', 'hi'])
    assert type(r).__name__ == 'list'
    assert r == ['hI', 'hi', 'hi']


def test_c9_r1():
    # [R1/normal] Exemplo da docstring: uma string de 1 caractere contra cinco de 1 caractere, retorna a primeira
    r = total_match(['4'], ['1', '2', '3', '4', '5'])
    assert type(r).__name__ == 'list'
    assert r == ['4']


def test_c10_r1():
    # [R1/fronteira] Primeira lista vazia (0 caracteres) contra segunda não vazia: a primeira tem menos caracteres
    r = total_match([], ['a'])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c11_r1():
    # [R1/fronteira] Segunda lista vazia (0 caracteres) contra primeira não vazia: a segunda tem menos caracteres
    r = total_match(['a'], [])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] Diferença de exatamente 1 caractere: primeira com 2, segunda com 3, retorna a primeira
    r = total_match(['ab'], ['abc'])
    assert type(r).__name__ == 'list'
    assert r == ['ab']


def test_c13_r1():
    # [R1/fronteira] Diferença de exatamente 1 caractere no sentido oposto: primeira com 3, segunda com 2, retorna a segunda
    r = total_match(['abc'], ['ab'])
    assert type(r).__name__ == 'list'
    assert r == ['ab']


def test_c14_r1():
    # [R1/fronteira] Empate no limite: ambas com exatamente 1 caractere, retorna a primeira
    r = total_match(['a'], ['b'])
    assert type(r).__name__ == 'list'
    assert r == ['a']


def test_c15_r1():
    # [R1/fronteira] Strings vazias dentro das listas (0 caracteres cada): empate, retorna a primeira
    r = total_match([''], ['', ''])
    assert type(r).__name__ == 'list'
    assert r == ['']


def test_c16_r1():
    # [R1/fronteira] Lista com string vazia contra lista com um caractere: primeira tem menos caracteres
    r = total_match([''], ['a'])
    assert type(r).__name__ == 'list'
    assert r == ['']


def test_c17_r1():
    # [R1/normal] Diferença de caixa não altera a contagem de caracteres: 'ab' vs 'AB' empatam, retorna a primeira
    r = total_match(['ab'], ['AB'])
    assert type(r).__name__ == 'list'
    assert r == ['ab']


def test_c18_r1():
    # [R1/normal] Caracteres repetidos contam para o total: primeira com 'aaa' (3) contra 'bb' (2), retorna a segunda
    r = total_match(['aaa'], ['bb'])
    assert type(r).__name__ == 'list'
    assert r == ['bb']


def test_c19_r1():
    # [R1/normal] Muitas strings curtas somam mais caracteres que poucas strings longas: retorna a segunda
    r = total_match(['a', 'b', 'c', 'd', 'e'], ['xyz', 'uvw'])
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b', 'c', 'd', 'e']


def test_c20_r1():
    # [R1/normal] Espaços contam como caracteres: 'a b' (3) contra 'ab' (2), retorna a segunda
    r = total_match(['a b'], ['ab'])
    assert type(r).__name__ == 'list'
    assert r == ['ab']
