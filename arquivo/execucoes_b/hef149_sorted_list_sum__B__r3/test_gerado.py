"""Testes gerados pela condição B (agente) para hef149_sorted_list_sum."""

import math

import pytest

from alvo import sorted_list_sum


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: remove a palavra de comprimento ímpar 'a' e 'aaa', mantendo apenas 'aa'
    assert sorted_list_sum(['aa', 'a', 'aaa']) == ['aa']


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: remove 'a' e 'aaa' (ímpares) e retorna as pares ordenadas
    assert sorted_list_sum(['ab', 'a', 'aaa', 'cd']) == ['ab', 'cd']


def test_c3_r1():
    # [R1/fronteira] Lista vazia deve retornar lista vazia
    assert sorted_list_sum([]) == []


def test_c4_r1():
    # [R1/fronteira] Lista com apenas strings de comprimento ímpar deve resultar em lista vazia
    assert sorted_list_sum(['a', 'abc', 'xyz']) == []


def test_c5_r1():
    # [R1/fronteira] Lista com apenas strings de comprimento par permanece inteira
    assert sorted_list_sum(['ab', 'cd', 'efgh']) == ['ab', 'cd', 'efgh']


def test_c6_r1():
    # [R1/fronteira] String vazia tem comprimento par (0) e deve ser mantida
    assert sorted_list_sum(['', 'a']) == ['']


def test_c7_r1():
    # [R1/normal] Ordenação ascendente por comprimento: strings pares de comprimentos diferentes devem sair do menor para o maior
    assert sorted_list_sum(['abcd', 'ab', 'abcdef']) == ['ab', 'abcd', 'abcdef']


def test_c8_r1():
    # [R1/normal] Mesmo comprimento: a ordenação deve ser alfabética
    assert sorted_list_sum(['dd', 'bb', 'cc', 'aa']) == ['aa', 'bb', 'cc', 'dd']


def test_c9_r1():
    # [R1/normal] Duplicatas são permitidas e devem ser preservadas na saída ordenada
    assert sorted_list_sum(['bb', 'aa', 'bb', 'aa']) == ['aa', 'aa', 'bb', 'bb']


def test_c10_r1():
    # [R1/normal] Combinação de regras: remove ímpares, ordena por comprimento e depois alfabeticamente
    assert sorted_list_sum(['cccc', 'a', 'bb', 'dddd', 'aa', 'eee']) == ['aa', 'bb', 'cccc', 'dddd']


def test_c11_r1():
    # [R1/normal] Comparação alfabética em strings de mesmo comprimento respeita ordem lexicográfica (letras maiúsculas e minúsculas tratadas pelo código point)
    assert sorted_list_sum(['ba', 'ab']) == ['ab', 'ba']
