"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef149_sorted_list_sum."""

import math

import pytest

from alvo import sorted_list_sum


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: remove palavra de comprimento ímpar, mantém as pares
    r = sorted_list_sum(['aa', 'a', 'aaa'])
    assert type(r).__name__ == 'list'
    assert r == ['aa']


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: remove ímpares e ordena pares restantes
    r = sorted_list_sum(['ab', 'a', 'aaa', 'cd'])
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'cd']


def test_c3_r1():
    # [R1/normal] Lista somente com palavras de comprimento par, já ordenadas
    r = sorted_list_sum(['ab', 'cd', 'ef'])
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'cd', 'ef']


def test_c4_r1():
    # [R1/normal] Lista somente com palavras de comprimento par, fora de ordem alfabética
    r = sorted_list_sum(['dd', 'ab', 'cd'])
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'cd', 'dd']


def test_c5_r1():
    # [R1/normal] Lista somente com palavras de comprimento ímpar: resultado deve ser vazio
    r = sorted_list_sum(['a', 'abc', 'xyz'])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c6_r1():
    # [R1/normal] Palavras de mesmo comprimento devem ser ordenadas alfabeticamente
    r = sorted_list_sum(['cd', 'ab', 'ef', 'aa'])
    assert type(r).__name__ == 'list'
    assert r == ['aa', 'ab', 'cd', 'ef']


def test_c7_r1():
    # [R1/normal] Duplicatas são permitidas e devem ser mantidas na saída ordenada
    r = sorted_list_sum(['ab', 'ab', 'a', 'cd'])
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'ab', 'cd']


def test_c8_r1():
    # [R1/normal] Ordenação crescente por comprimento com palavras de comprimentos pares distintos
    r = sorted_list_sum(['abcd', 'ab', 'abcdef'])
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'abcd', 'abcdef']


def test_c9_r1():
    # [R1/normal] Mistura: comprimento crescente e desempate alfabético dentro do mesmo comprimento
    r = sorted_list_sum(['zz', 'yy', 'xxxx', 'bb', 'aaaa'])
    assert type(r).__name__ == 'list'
    assert r == ['bb', 'yy', 'zz', 'aaaa', 'xxxx']


def test_c10_r1():
    # [R1/normal] Lista com uma única palavra de comprimento par
    r = sorted_list_sum(['ab'])
    assert type(r).__name__ == 'list'
    assert r == ['ab']


def test_c11_r1():
    # [R1/normal] Lista com uma única palavra de comprimento ímpar
    r = sorted_list_sum(['abc'])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] Lista vazia deve retornar lista vazia
    r = sorted_list_sum([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] Palavra de comprimento zero (string vazia), que é par
    r = sorted_list_sum(['', 'a', 'ab'])
    assert type(r).__name__ == 'list'
    assert r == ['', 'ab']


def test_c14_r1():
    # [R1/fronteira] Limite entre ímpar e par: comprimento 1 (ímpar) versus 2 (par)
    r = sorted_list_sum(['a', 'bb'])
    assert type(r).__name__ == 'list'
    assert r == ['bb']


def test_c15_r1():
    # [R1/fronteira] Limite entre par e ímpar: comprimento 2 (par) versus 3 (ímpar)
    r = sorted_list_sum(['ab', 'abc'])
    assert type(r).__name__ == 'list'
    assert r == ['ab']


def test_c16_r1():
    # [R1/fronteira] Todas as palavras com o mesmo comprimento par e duplicadas
    r = sorted_list_sum(['ba', 'ab', 'ab', 'ba'])
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'ab', 'ba', 'ba']


def test_c17_r1():
    # [R1/fronteira] Ordem alfabética estrita em strings de mesmo comprimento par, com letras maiúsculas e minúsculas
    r = sorted_list_sum(['bb', 'Ab', 'aa'])
    assert type(r).__name__ == 'list'
    assert r == ['Ab', 'aa', 'bb']


def test_c18_r1():
    # [R1/fronteira] Comprimentos pares grandes próximos entre si, ordenação por comprimento
    r = sorted_list_sum(['abcdefgh', 'abcd', 'abcdef', 'ab'])
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'abcd', 'abcdef', 'abcdefgh']


def test_c20_r1():
    # [R1/normal] Palavras com comprimento par e ímpar intercalados, verificando remoção e ordenação
    r = sorted_list_sum(['abc', 'ab', 'abcd', 'a', 'cd'])
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'cd', 'abcd']


def test_c21_r1():
    # [R1/normal] Vários comprimentos pares com duplicatas e desempate alfabético combinados
    r = sorted_list_sum(['bb', 'aa', 'cccc', 'aa', 'dddd', 'bb'])
    assert type(r).__name__ == 'list'
    assert r == ['aa', 'aa', 'bb', 'bb', 'cccc', 'dddd']
