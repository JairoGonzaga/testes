"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef119_match_parens."""

import math

import pytest

from alvo import match_parens


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: '()(' + ')' forma '()()' balanceada
    r = match_parens(['()(', ')'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: ')' + ')' nunca balanceia
    r = match_parens([')', ')'])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c3_r1():
    # [R1/normal] Duas strings vazias concatenam em string vazia, considerada balanceada
    r = match_parens(['', ''])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c4_r1():
    # [R1/normal] Uma string vazia e uma balanceada resultam em balanceada
    r = match_parens(['', '()'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c5_r1():
    # [R1/normal] Par '(' + ')' em ordem direta
    r = match_parens(['(', ')'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c6_r1():
    # [R1/normal] Ordem inversa ')' + '(' só funciona se a ordem for trocada
    r = match_parens([')', '('])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c7_r1():
    # [R1/normal] Duas aberturas não fecham nunca
    r = match_parens(['((', ''])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c8_r1():
    # [R1/normal] Duas aberturas e duas fechaduras em strings separadas
    r = match_parens(['((', '))'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c9_r1():
    # [R1/normal] Fechamento antes de abertura em ambas as ordens: ')(' + ')('
    r = match_parens([')(', ')('])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c10_r1():
    # [R1/normal] Uma string ')' e outra '(()' : concatenação '(()' + ')' gera '(())' balanceada
    r = match_parens(['(()', ')'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c11_r1():
    # [R1/normal] Exemplo da docstring com '())' que não é balanceada, mas precedida de '(' é possível
    r = match_parens(['())', '('])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c12_r1():
    # [R1/normal] Strings com parênteses aninhados que precisam de reordenação
    r = match_parens(['))', '(('])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c13_r1():
    # [R1/normal] Ambas balanceadas e concatenáveis em qualquer ordem
    r = match_parens(['()', '()'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c14_r1():
    # [R1/normal] Uma abertura e uma fechadura em strings de tamanho diferente
    r = match_parens(['(((', ')))'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c15_r1():
    # [R1/normal] Caso com contagem ímpar de parênteses no total: impossível balancear
    r = match_parens(['(', '()'])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c16_r1():
    # [R1/fronteira] Limite mínimo: uma única abertura e uma única fechadura numa única string
    r = match_parens(['(', ''])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c17_r1():
    # [R1/fronteira] Uma única fechadura em uma string vazia: nunca balanceada
    r = match_parens([')', ''])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c19_r1():
    # [R1/fronteira] Duas aberturas em uma string e duas fechaduras em outra com tamanhos mínimos
    r = match_parens(['(', '))'])
    assert type(r).__name__ == 'str'
    assert r == 'No'
