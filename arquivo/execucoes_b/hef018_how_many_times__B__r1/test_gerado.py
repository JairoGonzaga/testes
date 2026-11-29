"""Testes gerados pela condição B (agente) para hef018_how_many_times."""

import math

import pytest

from alvo import how_many_times


def test_c1_r1():
    # [R1/normal] String vazia nao contem a substring, retorna 0 (exemplo da docstring)
    assert how_many_times('', 'a') == 0


def test_c2_r1():
    # [R1/normal] Substring de um caractere repetido na string, contagem de ocorrencias (exemplo da docstring)
    assert how_many_times('aaa', 'a') == 3


def test_c3_r1():
    # [R1/normal] Contagem com sobreposicao de ocorrencias de substring de dois caracteres (exemplo da docstring)
    assert how_many_times('aaaa', 'aa') == 3


def test_c4_r1():
    # [R1/normal] Substring nao presente na string retorna 0
    assert how_many_times('abcdef', 'xyz') == 0


def test_c5_r1():
    # [R1/normal] Ocorrencia unica de substring no meio da string
    assert how_many_times('hello world', 'o w') == 1


def test_c6_r1():
    # [R1/normal] Ocorrencias sobrepostas de padrao com repeticao interna (ababa com aba)
    assert how_many_times('ababa', 'aba') == 2


def test_c7_r1():
    # [R1/fronteira] Substring igual a string inteira retorna 1
    assert how_many_times('abc', 'abc') == 1


def test_c8_r1():
    # [R1/fronteira] Substring mais longa que a string retorna 0
    assert how_many_times('ab', 'abcd') == 0


def test_c9_r1():
    # [R1/fronteira] String vazia com substring vazia: sem texto para analisar, retorna 0
    assert how_many_times('', '') == 0


def test_c10_r1():
    # [R1/fronteira] Ocorrencia no inicio e no fim da string sem sobreposicao
    assert how_many_times('abcab', 'ab') == 2
