"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef074_total_match."""

import math

import pytest

from alvo import total_match


def test_c1_r1():
    # [R1/normal] Duas listas vazias: ambas têm 0 caracteres, empate, retorna a primeira (vazia)
    r = total_match([], [])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c2_r1():
    # [R1/normal] Primeira lista com menos caracteres totais (hi=2, admin=5 -> 7) que a segunda (hI+Hi=4); deve retornar a segunda
    r = total_match(['hi', 'admin'], ['hI', 'Hi'])
    assert type(r).__name__ == 'list'
    assert r == ['hI', 'Hi']


def test_c3_r1():
    # [R1/normal] Primeira lista com menos caracteres totais (7) que a segunda (hi,hi,admin,project = 2+2+5+7=16); deve retornar a primeira
    r = total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project'])
    assert type(r).__name__ == 'list'
    assert r == ['hi', 'admin']


def test_c4_r1():
    # [R1/normal] Primeira lista com mais caracteres (7) que a segunda (hI,hi,hi = 6); deve retornar a segunda
    r = total_match(['hi', 'admin'], ['hI', 'hi', 'hi'])
    assert type(r).__name__ == 'list'
    assert r == ['hI', 'hi', 'hi']


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 1 caractere vs 5 caracteres; deve retornar a primeira lista
    r = total_match(['4'], ['1', '2', '3', '4', '5'])
    assert type(r).__name__ == 'list'
    assert r == ['4']


def test_c6_r1():
    # [R1/normal] Segunda lista vazia com primeira não vazia: primeira tem mais caracteres, deve retornar a segunda (vazia)
    r = total_match(['abc'], [])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c7_r1():
    # [R1/normal] Primeira lista vazia com segunda não vazia: primeira tem menos caracteres, deve retornar a primeira (vazia)
    r = total_match([], ['abc'])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c8_r1():
    # [R1/fronteira] Empate exato de caracteres com listas de tamanhos diferentes ('ab' = 2 vs 'a','b' = 2); deve retornar a primeira
    r = total_match(['ab'], ['a', 'b'])
    assert type(r).__name__ == 'list'
    assert r == ['ab']


def test_c9_r1():
    # [R1/fronteira] Empate com uma diferença de 1 caractere no limite: total 3 vs 3 com strings distintas; deve retornar a primeira
    r = total_match(['abc'], ['x', 'yz'])
    assert type(r).__name__ == 'list'
    assert r == ['abc']


def test_c10_r1():
    # [R1/fronteira] Diferença mínima de 1 caractere, primeira menor (2 vs 3); deve retornar a primeira
    r = total_match(['ab'], ['abc'])
    assert type(r).__name__ == 'list'
    assert r == ['ab']


def test_c11_r1():
    # [R1/fronteira] Diferença mínima de 1 caractere, primeira maior (3 vs 2); deve retornar a segunda
    r = total_match(['abc'], ['ab'])
    assert type(r).__name__ == 'list'
    assert r == ['ab']


def test_c12_r1():
    # [R1/fronteira] Strings vazias dentro das listas: ambas somam 0 caracteres, empate; deve retornar a primeira
    r = total_match([''], [''])
    assert type(r).__name__ == 'list'
    assert r == ['']


def test_c13_r1():
    # [R1/fronteira] Strings vazias contam como zero: ['', 'a'] (1) vs ['bb'] (2); deve retornar a primeira
    r = total_match(['', 'a'], ['bb'])
    assert type(r).__name__ == 'list'
    assert r == ['', 'a']


def test_c14_r1():
    # [R1/normal] Contagem é pelo total de caracteres e não pelo número de strings: ['abcdef'] (6) vs ['a','b','c','d','e'] (5); deve retornar a segunda
    r = total_match(['abcdef'], ['a', 'b', 'c', 'd', 'e'])
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b', 'c', 'd', 'e']


def test_c15_r1():
    # [R1/normal] Listas com um único elemento de mesmo tamanho ('x' vs 'y'): empate, deve retornar a primeira
    r = total_match(['x'], ['y'])
    assert type(r).__name__ == 'list'
    assert r == ['x']


def test_c16_r1():
    # [R1/normal] Sensibilidade a maiúsculas não altera a contagem: 'HI' e 'hi' têm o mesmo tamanho; empate, deve retornar a primeira
    r = total_match(['HI'], ['hi'])
    assert type(r).__name__ == 'list'
    assert r == ['HI']


def test_c17_r1():
    # [R1/normal] Caracteres especiais e espaços são contados: 'a b' (3) vs 'ab' (2); deve retornar a segunda
    r = total_match(['a b'], ['ab'])
    assert type(r).__name__ == 'list'
    assert r == ['ab']


def test_c18_r1():
    # [R1/normal] Múltiplas strings em ambas as listas com total menor à direita; deve retornar a segunda
    r = total_match(['a', 'bb', 'ccc'], ['dddd', 'e'])
    assert type(r).__name__ == 'list'
    assert r == ['dddd', 'e']


def test_c19_r1():
    # [R1/normal] Listas com números em string iguais em quantidade mas com mais elementos na segunda: ['1','2'] (2) vs ['1','2','3'] (3); deve retornar a primeira
    r = total_match(['1', '2'], ['1', '2', '3'])
    assert type(r).__name__ == 'list'
    assert r == ['1', '2']


def test_c20_r1():
    # [R1/normal] Primeira lista com um único caractere a mais que a segunda (4 vs 3); deve retornar a segunda
    r = total_match(['abcd'], ['abc'])
    assert type(r).__name__ == 'list'
    assert r == ['abc']
