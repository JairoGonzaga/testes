"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef119_match_parens."""

import math

import pytest

from alvo import match_parens


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: '()(' + ')' forma '()()' balanceado
    r = match_parens(['()(', ')'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: ')' + ')' nunca balanceia
    r = match_parens([')', ')'])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c3_r1():
    # [R1/normal] Duas strings já balanceadas em qualquer ordem
    r = match_parens(['()', '()'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c4_r1():
    # [R1/normal] Ordem invertida é necessária: '))' e '((' concatenam como '(())' se '((' vier primeiro
    r = match_parens(['))', '(('])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c5_r1():
    # [R1/normal] '(' + ')' forma string boa
    r = match_parens(['(', ')'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c6_r1():
    # [R1/normal] Duas aberturas apenas: nunca balanceiam
    r = match_parens(['(', '('])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c8_r1():
    # [R1/normal] Exemplo do enunciado: '())' não é boa, mas combinado com '(' forma '(())'
    r = match_parens(['())', '('])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c9_r1():
    # [R1/normal] Par de strings com profundidade aninhada balanceável em uma ordem
    r = match_parens(['(()', ')'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c10_r1():
    # [R1/normal] Strings vazias: a concatenação ('' + '') é boa
    r = match_parens(['', ''])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c11_r1():
    # [R1/fronteira] Uma string vazia e uma balanceada: concatenação é boa
    r = match_parens(['', '()'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c12_r1():
    # [R1/fronteira] Uma string vazia e uma não balanceada: nenhuma ordem resolve
    r = match_parens(['', ')('])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c13_r1():
    # [R1/fronteira] Contagem ímpar total de parênteses: impossível balancear
    r = match_parens(['(((', ')'])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c15_r1():
    # [R1/fronteira] Abertura de um lado e fechamento de outro, balanceando exatamente
    r = match_parens(['((', '))'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c16_r1():
    # [R1/fronteira] Fechamento antes da abertura em ambas as ordens: ')(' + ')(' não balanceia
    r = match_parens([')(', ')('])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c17_r1():
    # [R1/fronteira] Uma string com um fechamento extra a mais, mesmo com a outra dando abertura
    r = match_parens(['))', '((('])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c18_r1():
    # [R1/fronteira] Strings longas balanceáveis apenas pela ordem correta
    r = match_parens([')()(', '()'])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c19_r1():
    # [R1/normal] Sequências alternadas que formam string boa em uma ordem
    r = match_parens([')(', '()'])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c20_r1():
    # [R1/normal] Sequências de duas fechaduras e duas aberturas em strings separadas
    r = match_parens(['))((', '()'])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c22_r1():
    # [R1/invalida] Lista com três strings: fora do domínio definido por 'two strings'
    r = match_parens(['()', '()', '()'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'
