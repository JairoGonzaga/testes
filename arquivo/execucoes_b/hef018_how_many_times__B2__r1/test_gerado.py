"""Testes gerados pela condição B2 (agente v2) para hef018_how_many_times."""

import math

import pytest

from alvo import how_many_times


def test_c1_r1():
    # [R1/normal] String vazia não contém a substring, retorna 0
    assert how_many_times('', 'a') == 0


def test_c2_r1():
    # [R1/normal] Caso base da docstring: 'aaa' com 'a' retorna 3
    assert how_many_times('aaa', 'a') == 3


def test_c3_r1():
    # [R1/normal] Ocorrências sobrepostas são contadas: 'aaaa' com 'aa' retorna 3
    assert how_many_times('aaaa', 'aa') == 3


def test_c4_r1():
    # [R1/normal] Substring ausente na string retorna 0
    assert how_many_times('abcdef', 'xyz') == 0


def test_c5_r1():
    # [R1/normal] Substring que ocorre uma única vez retorna 1
    assert how_many_times('hello world', 'world') == 1


def test_c6_r1():
    # [R1/normal] Substring que ocorre duas vezes sem sobreposição retorna 2
    assert how_many_times('abcabc', 'abc') == 2


def test_c7_r1():
    # [R1/normal] Sobreposição com padrão 'aba' em 'ababa' retorna 2
    assert how_many_times('ababa', 'aba') == 2


def test_c8_r1():
    # [R1/normal] Sobreposição máxima de 'aa' em 'aaaaa' (5 caracteres) retorna 4
    assert how_many_times('aaaaa', 'aa') == 4


def test_c9_r1():
    # [R1/normal] Substring igual à string inteira retorna 1
    assert how_many_times('abc', 'abc') == 1


def test_c10_r1():
    # [R1/normal] Substring de um caractere ausente em string não vazia retorna 0
    assert how_many_times('banana', 'z') == 0


def test_c11_r1():
    # [R1/normal] Contagem de 'ana' em 'banana' considerando sobreposição retorna 2
    assert how_many_times('banana', 'ana') == 2


def test_c12_r1():
    # [R1/normal] Diferença de caixa: 'A' não coincide com 'a', retorna 0
    assert how_many_times('aaa', 'A') == 0


def test_c13_r1():
    # [R1/fronteira] Substring mais longa que a string retorna 0
    assert how_many_times('ab', 'abc') == 0


def test_c14_r1():
    # [R1/fronteira] Substring de tamanho igual à string e diferente retorna 0
    assert how_many_times('abc', 'abd') == 0


def test_c15_r1():
    # [R1/fronteira] String de um único caractere igual à substring retorna 1
    assert how_many_times('a', 'a') == 1


def test_c16_r1():
    # [R1/fronteira] String de um único caractere diferente da substring retorna 0
    assert how_many_times('a', 'b') == 0


def test_c17_r1():
    # [R1/fronteira] Substring vazia em string vazia: nenhuma ocorrência válida definida pela docstring, retorna 0
    assert how_many_times('', '') == 0


def test_c18_r1():
    # [R1/normal] Caracteres especiais e espaços são tratados literalmente
    assert how_many_times('a b a b', 'a b') == 2


def test_c19_r1():
    # [R1/normal] Ocorrências sobrepostas de 'aaa' em 'aaaaaa' retornam 4
    assert how_many_times('aaaaaa', 'aaa') == 4


def test_c20_r1():
    # [R1/normal] Substring presente no início e no fim, sem sobreposição, retorna 2
    assert how_many_times('xaxbx', 'x') == 3


def test_c21_r1():
    # [R1/normal] Padrão 'abab' em 'abababab' com sobreposição retorna 3
    assert how_many_times('abababab', 'abab') == 3


def test_c22_r1():
    # [R1/invalida] Substring None não é tipo válido, deve gerar TypeError
    with pytest.raises(TypeError):
        how_many_times('abc', None)
