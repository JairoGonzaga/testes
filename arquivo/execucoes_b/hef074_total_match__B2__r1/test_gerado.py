"""Testes gerados pela condição B2 (agente v2) para hef074_total_match."""

import math

import pytest

from alvo import total_match


def test_c1_r1():
    # [R1/normal] Ambas as listas vazias: sem caracteres em ambas, empate, retorna a primeira lista (vazia)
    assert total_match([], []) == []


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lst1 tem 4 caracteres, lst2 tem 4 caracteres (empate), retorna lst1
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hi', 'admin']


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: lst1 (7 caracteres) tem menos caracteres que lst2 (16), retorna lst1
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: lst2 (6 caracteres) tem menos caracteres que lst1 (7), retorna lst2
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: lst1 (1 caractere) tem menos caracteres que lst2 (5), retorna lst1
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


def test_c6_r1():
    # [R1/normal] lst1 vazia contra lst2 não vazia: lst1 tem 0 caracteres, retorna lst1
    assert total_match([], ['abc']) == []


def test_c7_r1():
    # [R1/normal] lst1 não vazia contra lst2 vazia: lst2 tem 0 caracteres, retorna lst2
    assert total_match(['abc'], []) == []


def test_c8_r1():
    # [R1/normal] Ambas com um único caractere cada (empate 1x1), retorna lst1
    assert total_match(['a'], ['b']) == ['a']


def test_c9_r1():
    # [R1/normal] lst1 com 1 caractere e lst2 com 2 caracteres, retorna lst1
    assert total_match(['a'], ['ab']) == ['a']


def test_c10_r1():
    # [R1/normal] lst1 com 2 caracteres e lst2 com 1 caractere, retorna lst2
    assert total_match(['ab'], ['c']) == ['c']


def test_c11_r1():
    # [R1/normal] Soma de caracteres e não número de elementos: lst1 tem 2 strings (3 caracteres), lst2 tem 3 strings (4 caracteres), retorna lst1
    assert total_match(['a', 'bb'], ['c', 'd', 'ef']) == ['a', 'bb']


def test_c12_r1():
    # [R1/normal] Soma de caracteres e não número de elementos: lst1 tem 3 strings de 1 caractere (3), lst2 tem 1 string de 4 caracteres, retorna lst1
    assert total_match(['a', 'b', 'c'], ['dddd']) == ['a', 'b', 'c']


def test_c13_r1():
    # [R1/normal] Comparação sensível a maiúsculas/minúsculas não altera contagem: 'Hi' e 'hi' têm o mesmo tamanho, empate, retorna lst1
    assert total_match(['Hi'], ['hi']) == ['Hi']


def test_c14_r1():
    # [R1/normal] Strings com espaços contam como caracteres: lst1 'a b' (3) contra lst2 'xy' (2), retorna lst2
    assert total_match(['a b'], ['xy']) == ['xy']


def test_c15_r1():
    # [R1/normal] Strings vazias dentro da lista contam zero caracteres: lst1 ['', ''] (0) contra lst2 ['a'] (1), retorna lst1
    assert total_match(['', ''], ['a']) == ['', '']


def test_c16_r1():
    # [R1/fronteira] Fronteira do empate: totais diferem em exatamente 1 caractere, lst1 (3) menor que lst2 (4), retorna lst1
    assert total_match(['aaa'], ['bbbb']) == ['aaa']


def test_c17_r1():
    # [R1/fronteira] Fronteira do empate: totais diferem em exatamente 1 caractere, lst1 (4) maior que lst2 (3), retorna lst2
    assert total_match(['aaaa'], ['bbb']) == ['bbb']


def test_c18_r1():
    # [R1/fronteira] Empate com contagem grande de elementos e conteúdos diferentes, retorna lst1
    assert total_match(['x', 'yy', 'zzz'], ['aaaaaa']) == ['x', 'yy', 'zzz']


def test_c19_r1():
    # [R1/fronteira] Empate em que lst2 tem mais elementos mas o mesmo total de caracteres, retorna lst1
    assert total_match(['abcd'], ['a', 'b', 'c', 'd']) == ['abcd']


def test_c20_r1():
    # [R1/fronteira] Listas grandes com total de lst1 (2 caracteres) estritamente menor que lst2 (3 caracteres), retorna lst1
    assert total_match(['a', 'b'], ['c', 'd', 'e']) == ['a', 'b']


def test_c21_r1():
    # [R1/normal] Lista com muitas strings de tamanho crescente: lst1 total 15 contra lst2 total 10, retorna lst2
    assert total_match(['aaaaa', 'bbbbb', 'ccccc'], ['dddd', 'eeeeeeeeee']) == ['dddd', 'eeeeeeeeee']


def test_c22_r1():
    # [R1/normal] Caracteres unicode multibyte contam como caracteres: 'é' (1) contra 'ab' (2), retorna lst1
    assert total_match(['é'], ['ab']) == ['é']


def test_c23_r1():
    # [R1/invalida] Entrada não sequência: lst1 é None, a função deve falhar ao calcular o tamanho
    with pytest.raises(TypeError):
        total_match(None, ['a'])
