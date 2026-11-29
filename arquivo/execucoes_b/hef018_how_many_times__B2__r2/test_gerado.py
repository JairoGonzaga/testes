"""Testes gerados pela condição B2 (agente v2) para hef018_how_many_times."""

import math

import pytest

from alvo import how_many_times


def test_c1_r1():
    # [R1/normal] Substring encontrada uma única vez no meio da string
    assert how_many_times('hello world', 'world') == 1


def test_c2_r1():
    # [R1/normal] String vazia com substring não vazia retorna 0
    assert how_many_times('', 'a') == 0


def test_c3_r1():
    # [R1/normal] Substring de um caractere repetida três vezes em 'aaa'
    assert how_many_times('aaa', 'a') == 3


def test_c4_r1():
    # [R1/normal] Contagem com sobreposição: 'aa' em 'aaaa' resulta em 3
    assert how_many_times('aaaa', 'aa') == 3


def test_c5_r1():
    # [R1/normal] Substring ausente retorna 0
    assert how_many_times('abcdef', 'xyz') == 0


def test_c6_r1():
    # [R1/normal] Substring igual à string inteira retorna 1
    assert how_many_times('abc', 'abc') == 1


def test_c7_r1():
    # [R1/normal] Substring maior que a string retorna 0
    assert how_many_times('ab', 'abcd') == 0


def test_c8_r1():
    # [R1/normal] Padrão 'aba' em 'ababa' com sobreposição resulta em 2
    assert how_many_times('ababa', 'aba') == 2


def test_c9_r1():
    # [R1/normal] Ocorrências não sobrepostas e sobrepostas misturadas: 'ab' em 'abab' resulta em 2
    assert how_many_times('abab', 'ab') == 2


def test_c10_r1():
    # [R1/normal] Caractere único ausente em string não vazia retorna 0
    assert how_many_times('abc', 'z') == 0


def test_c11_r1():
    # [R1/normal] Contagem de caractere único em string com ocorrências espalhadas
    assert how_many_times('banana', 'a') == 3


def test_c12_r1():
    # [R1/normal] Sobreposição com padrão de três caracteres 'aaa' em 'aaaaa' resulta em 3
    assert how_many_times('aaaaa', 'aaa') == 3


def test_c13_r1():
    # [R1/normal] Substring no início da string, seguida de texto diferente
    assert how_many_times('abcabc', 'abc') == 2


def test_c14_r1():
    # [R1/normal] Diferença de maiúsculas e minúsculas faz a substring não ser encontrada
    assert how_many_times('AaA', 'a') == 1


def test_c15_r1():
    # [R1/fronteira] Substring vazia em string vazia (limite inferior)
    assert how_many_times('', '') == 0


def test_c16_r1():
    # [R1/fronteira] Substring de tamanho igual ao da string, sem ocorrência (lado não casado)
    assert how_many_times('abc', 'abd') == 0


def test_c17_r1():
    # [R1/fronteira] Substring de tamanho uma unidade maior que a string retorna 0
    assert how_many_times('abc', 'abcd') == 0


def test_c18_r1():
    # [R1/fronteira] Substring de tamanho uma unidade menor que a string com ocorrência de um lado
    assert how_many_times('abcd', 'abc') == 2


def test_c19_r1():
    # [R1/fronteira] Ocorrência no final da string com sobreposição mínima
    assert how_many_times('xaa', 'aa') == 1


def test_c20_r1():
    # [R1/fronteira] Duas ocorrências sobrepostas com tamanho de substring igual ao da string dividida ao meio
    assert how_many_times('aaa', 'aa') == 2


def test_c21_r1():
    # [R1/invalida] Entrada 'string' de tipo não string não é tratada pela regra; não se especifica exceção
    with pytest.raises(TypeError):
        how_many_times(123, 'a')
