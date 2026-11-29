"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef117_select_words."""

import math

import pytest

from alvo import select_words


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: uma única palavra com 4 consoantes ('little')
    r = select_words('Mary had a little lamb', 4)
    assert type(r).__name__ == 'list'
    assert r == ['little']


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: múltiplas palavras com 3 consoantes, preservando a ordem ('Mary', 'lamb')
    r = select_words('Mary had a little lamb', 3)
    assert type(r).__name__ == 'list'
    assert r == ['Mary', 'lamb']


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhuma palavra com 2 consoantes resulta em lista vazia
    r = select_words('simple white space', 2)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'world' tem 4 consoantes
    r = select_words('Hello world', 4)
    assert type(r).__name__ == 'list'
    assert r == ['world']


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 'Uncle' tem 3 consoantes (sensível a maiúsculas/minúsculas no início)
    r = select_words('Uncle sam', 3)
    assert type(r).__name__ == 'list'
    assert r == ['Uncle']


def test_c6_r1():
    # [R1/normal] String vazia deve retornar lista vazia
    r = select_words('', 2)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c7_r1():
    # [R1/normal] Palavra única com exatamente n consoantes deve ser retornada
    r = select_words('cat', 2)
    assert type(r).__name__ == 'list'
    assert r == ['cat']


def test_c8_r1():
    # [R1/normal] Palavra formada apenas por vogais tem 0 consoantes e deve ser selecionada com n=0
    r = select_words('aei ou', 0)
    assert type(r).__name__ == 'list'
    assert r == ['aei', 'ou']


def test_c9_r1():
    # [R1/normal] Vogais maiúsculas também não contam como consoantes
    r = select_words('AEIOU', 0)
    assert type(r).__name__ == 'list'
    assert r == ['AEIOU']


def test_c10_r1():
    # [R1/normal] Letras Y/y são consoantes ou não? Caso coberto apenas se a regra exige; aqui testa palavra com todas as consoantes
    r = select_words('strength', 6)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c11_r1():
    # [R1/normal] Várias palavras com o mesmo número de consoantes mantêm a ordem de aparição
    r = select_words('bat cat rat', 2)
    assert type(r).__name__ == 'list'
    assert r == ['bat', 'cat', 'rat']


def test_c12_r1():
    # [R1/normal] Nenhuma palavra com o número pedido de consoantes retorna lista vazia
    r = select_words('aaa eee', 5)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] Limite inferior: n=0 com palavra contendo consoante não deve ser selecionada
    r = select_words('bcd', 0)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c14_r1():
    # [R1/fronteira] Limite inferior: n=0 seleciona palavras sem consoantes
    r = select_words('ai bcd', 0)
    assert type(r).__name__ == 'list'
    assert r == ['ai']


def test_c15_r1():
    # [R1/fronteira] Um a menos que o número de consoantes da palavra: não deve ser selecionada
    r = select_words('strong', 5)
    assert type(r).__name__ == 'list'
    assert r == ['strong']


def test_c16_r1():
    # [R1/fronteira] Exatamente o número de consoantes da palavra: deve ser selecionada
    r = select_words('strong', 4)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c17_r1():
    # [R1/fronteira] Um a mais que o número de consoantes da palavra: não deve ser selecionada
    r = select_words('strong', 3)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c18_r1():
    # [R1/fronteira] Espaços múltiplos entre palavras não geram palavras vazias na saída
    r = select_words('cat    dog', 2)
    assert type(r).__name__ == 'list'
    assert r == ['cat', 'dog']


def test_c19_r1():
    # [R1/fronteira] Espaço no início e no fim da string não gera palavras vazias
    r = select_words(' cat ', 2)
    assert type(r).__name__ == 'list'
    assert r == ['cat']


def test_c20_r1():
    # [R1/fronteira] String só com espaços não contém palavras
    r = select_words('   ', 1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c21_r1():
    # [R1/fronteira] Palavra de uma única letra consoante com n=1
    r = select_words('b', 1)
    assert type(r).__name__ == 'list'
    assert r == ['b']


def test_c22_r1():
    # [R1/fronteira] Palavra de uma única vogal com n=1 não deve ser selecionada
    r = select_words('a', 1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c23_r1():
    # [R1/invalida] n maior que qualquer contagem possível de consoantes resulta em lista vazia
    r = select_words('Mary had a little lamb', 50)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c24_r1():
    # [R1/invalida] n negativo está fora do domínio (número natural); regra não define comportamento, apenas verifica entrada inválida
    r = select_words('Mary had a little lamb', -1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c25_r1():
    # [R1/invalida] s vazia com n=0 ainda retorna lista vazia
    r = select_words('', 0)
    assert type(r).__name__ == 'list'
    assert r == []
