"""Testes gerados pela condição B2 (agente v2) para hef074_total_match."""

import math

import pytest

from alvo import total_match


def test_c1_r1():
    # [R1/normal] Duas listas vazias: ambas têm 0 caracteres, empate, retorna a primeira (vazia)
    assert total_match([], []) == []


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lst1 tem 4 caracteres, lst2 tem 4 caracteres (hI+Hi), empate, retorna lst2 conforme exemplo
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: lst1 (7 caracteres) menor que lst2 (hi,hi,admin,project = 22), retorna lst1
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: lst1 (7 caracteres) é maior que lst2 (hI,hi,hi = 6), retorna lst2
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: lst1 (1 caractere) menor que lst2 (5 caracteres), retorna lst1
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


def test_c6_r1():
    # [R1/normal] lst1 vazia (0 caracteres) e lst2 não vazia: lst1 tem menos caracteres, retorna lst1
    assert total_match([], ['a']) == []


def test_c7_r1():
    # [R1/normal] lst2 vazia (0 caracteres) e lst1 não vazia: lst2 tem menos caracteres, retorna lst2
    assert total_match(['a'], []) == []


def test_c8_r1():
    # [R1/normal] lst1 com menos caracteres que lst2 com várias strings, retorna lst1
    assert total_match(['ab', 'c'], ['abc', 'de', 'f']) == ['ab', 'c']


def test_c9_r1():
    # [R1/normal] lst1 com mais caracteres que lst2 (lst1=6, lst2=3), retorna lst2
    assert total_match(['abc', 'def'], ['xyz']) == ['xyz']


def test_c10_r1():
    # [R1/normal] Contagem é a soma dos caracteres de todas as strings, não o número de strings: lst1 com 1 string longa (5) vs lst2 com 3 strings curtas (3), retorna lst2
    assert total_match(['abcde'], ['a', 'b', 'c']) == ['a', 'b', 'c']


def test_c11_r1():
    # [R1/normal] Strings com espaços e símbolos contam como caracteres: lst1 ('a b' = 3) vs lst2 ('xy' = 2), retorna lst2
    assert total_match(['a b'], ['xy']) == ['xy']


def test_c12_r1():
    # [R1/fronteira] Empate exato com listas de mesmo tamanho e mesmo conteúdo de caracteres, retorna lst1
    assert total_match(['ab'], ['cd']) == ['ab']


def test_c13_r1():
    # [R1/fronteira] Diferença de um caractere no limite: lst1 com 3 e lst2 com 4, retorna lst1
    assert total_match(['abc'], ['abcd']) == ['abc']


def test_c14_r1():
    # [R1/fronteira] Diferença de um caractere no limite oposto: lst1 com 4 e lst2 com 3, retorna lst2
    assert total_match(['abcd'], ['abc']) == ['abc']


def test_c15_r1():
    # [R1/fronteira] Empate com número diferente de strings (2 strings de 2 chars vs 4 strings de 1 char), retorna lst1
    assert total_match(['ab', 'cd'], ['a', 'b', 'c', 'd']) == ['ab', 'cd']


def test_c16_r1():
    # [R1/fronteira] Ambas vazias já coberto; aqui duas listas com strings vazias (0 caracteres cada), empate, retorna lst1
    assert total_match([''], ['']) == ['']


def test_c17_r1():
    # [R1/fronteira] Strings vazias na lista não alteram a contagem: lst1 ['', 'ab'] (2) vs lst2 ['abc'] (3), retorna lst1
    assert total_match(['', 'ab'], ['abc']) == ['', 'ab']


def test_c18_r1():
    # [R1/normal] Diferença grande de tamanho: lst1 com muitas strings curtas (10 chars) vs lst2 com uma string (2 chars), retorna lst2
    assert total_match(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j'], ['xy']) == ['xy']


def test_c19_r1():
    # [R1/normal] Comparação sensível a maiúsculas não altera contagem: 'AB' (2) vs 'cd' (2) empate, retorna lst1
    assert total_match(['AB'], ['cd']) == ['AB']


def test_c20_r1():
    # [R1/normal] Caracteres unicode contam como um caractere cada: 'é' (1) vs 'ab' (2), retorna lst1
    assert total_match(['é'], ['ab']) == ['é']


def test_c21_r1():
    # [R1/normal] Listas maiores com somas diferentes: lst1 soma 6, lst2 soma 7, retorna lst1
    assert total_match(['aa', 'bb', 'c'], ['aaa', 'bbbb']) == ['aa', 'bb', 'c']
