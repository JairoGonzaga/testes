"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef149_sorted_list_sum."""

import math

import pytest

from alvo import sorted_list_sum


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: remove palavra de tamanho ímpar e mantém apenas pares
    r = sorted_list_sum(['aa', 'a', 'aaa'])
    assert type(r).__name__ == 'list'
    assert r == ['aa']


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: remove ímpares e ordena pelos pares restantes
    r = sorted_list_sum(['ab', 'a', 'aaa', 'cd'])
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'cd']


def test_c3_r1():
    # [R1/normal] Lista com todas as palavras de tamanho par, em ordem já crescente de tamanho
    r = sorted_list_sum(['aa', 'bbbb'])
    assert type(r).__name__ == 'list'
    assert r == ['aa', 'bbbb']


def test_c4_r1():
    # [R1/normal] Lista com todas as palavras de tamanho ímpar, resultado deve ser vazio
    r = sorted_list_sum(['a', 'bbb', 'ccccc'])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c5_r1():
    # [R1/fronteira] Lista vazia deve retornar lista vazia
    r = sorted_list_sum([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c6_r1():
    # [R1/fronteira] Lista com uma única palavra de tamanho par
    r = sorted_list_sum(['ab'])
    assert type(r).__name__ == 'list'
    assert r == ['ab']


def test_c7_r1():
    # [R1/fronteira] Lista com uma única palavra de tamanho ímpar
    r = sorted_list_sum(['abc'])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c8_r1():
    # [R1/fronteira] Palavra vazia (tamanho 0, par) deve ser mantida
    r = sorted_list_sum(['', 'a'])
    assert type(r).__name__ == 'list'
    assert r == ['']


def test_c9_r1():
    # [R1/fronteira] Palavras de tamanho 1 e 2 juntas: só a de tamanho 2 permanece
    r = sorted_list_sum(['x', 'yz'])
    assert type(r).__name__ == 'list'
    assert r == ['yz']


def test_c10_r1():
    # [R1/normal] Duplicatas devem ser mantidas no resultado
    r = sorted_list_sum(['aa', 'aa', 'b'])
    assert type(r).__name__ == 'list'
    assert r == ['aa', 'aa']


def test_c11_r1():
    # [R1/normal] Palavras de mesmo tamanho par devem ser ordenadas alfabeticamente
    r = sorted_list_sum(['dd', 'ab', 'cc', 'ba'])
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'ba', 'cc', 'dd']


def test_c12_r1():
    # [R1/normal] Ordenação por tamanho crescente antes da alfabética: palavra curta vem antes da longa mesmo que seja alfabeticamente posterior
    r = sorted_list_sum(['zz', 'aaaa', 'bb'])
    assert type(r).__name__ == 'list'
    assert r == ['bb', 'zz', 'aaaa']


def test_c13_r1():
    # [R1/normal] Mistura de tamanhos pares desordenados, verificando ordenação completa
    r = sorted_list_sum(['abcd', 'xy', 'mnop', 'ab'])
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'xy', 'abcd', 'mnop']


def test_c14_r1():
    # [R1/normal] Duplicatas de palavras pares com outras de tamanho diferente
    r = sorted_list_sum(['bb', 'aaaa', 'bb', 'aaaa'])
    assert type(r).__name__ == 'list'
    assert r == ['bb', 'bb', 'aaaa', 'aaaa']


def test_c15_r1():
    # [R1/normal] Palavras com letras maiúsculas e minúsculas no mesmo tamanho par, ordenação alfabética
    r = sorted_list_sum(['bB', 'Aa', 'ab'])
    assert type(r).__name__ == 'list'
    assert r == ['Aa', 'ab', 'bB']


def test_c16_r1():
    # [R1/normal] Lista mista com vários tamanhos ímpares e pares em ordem embaralhada
    r = sorted_list_sum(['abc', 'ab', 'abcde', 'abcd', 'a', 'abcdef'])
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'abcd', 'abcdef']


def test_c17_r1():
    # [R1/fronteira] Duas palavras iguais de tamanho ímpar: resultado vazio
    r = sorted_list_sum(['zzz', 'zzz'])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c18_r1():
    # [R1/fronteira] Palavras de tamanho par 2 e 4 em ordem invertida na entrada
    r = sorted_list_sum(['cccc', 'dd'])
    assert type(r).__name__ == 'list'
    assert r == ['dd', 'cccc']


def test_c19_r1():
    # [R1/normal] Caracteres não alfabéticos (espaço e dígito) contam como caractere
    r = sorted_list_sum(['a1', 'b 2', 'c'])
    assert type(r).__name__ == 'list'
    assert r == ['a1']


def test_c20_r1():
    # [R1/normal] Lista com várias palavras pares do mesmo tamanho, ordenadas alfabeticamente com duplicatas
    r = sorted_list_sum(['cd', 'ab', 'cd', 'ab', 'ef'])
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'ab', 'cd', 'cd', 'ef']


def test_c21_r1():
    # [R1/normal] Lista com palavras de tamanho 0 e de tamanho par maior misturadas
    r = sorted_list_sum(['', 'abcd', '', 'ef'])
    assert type(r).__name__ == 'list'
    assert r == ['', '', 'ef', 'abcd']


def test_c22_r1():
    # [R1/normal] Palavra de tamanho par longo junto com curta de tamanho ímpar
    r = sorted_list_sum(['abcdefgh', 'xyz'])
    assert type(r).__name__ == 'list'
    assert r == ['abcdefgh']
