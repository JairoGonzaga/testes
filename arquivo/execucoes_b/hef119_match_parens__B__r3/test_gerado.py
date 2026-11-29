"""Testes gerados pela condição B (agente) para hef119_match_parens."""

import math

import pytest

from alvo import match_parens


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: '()(' + ')' forma '()()' balanceada, deve retornar 'Yes'
    assert match_parens(['()(', ')']) == 'Yes'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: duas strings de fechamento não podem formar string balanceada, deve retornar 'No'
    assert match_parens([')', ')']) == 'No'


def test_c3_r1():
    # [R1/normal] Duas strings vazias já formam string balanceada (vazia), deve retornar 'Yes'
    assert match_parens(['', '']) == 'Yes'


def test_c4_r1():
    # [R1/normal] Uma string vazia e uma balanceada, deve retornar 'Yes'
    assert match_parens(['', '()']) == 'Yes'


def test_c5_r1():
    # [R1/normal] Ordem invertida permite balanceamento: '))' e '((' concatenadas como '(())' são balanceadas, deve retornar 'Yes'
    assert match_parens(['))', '((']) == 'Yes'


def test_c6_r1():
    # [R1/normal] Duas strings de abertura não podem fechar parênteses, deve retornar 'No'
    assert match_parens(['((', '((']) == 'No'


def test_c7_r1():
    # [R1/normal] Uma string balanceada e outra de fechamento simples: ')' + '()' ou '()' + ')' nunca balanceiam, deve retornar 'No'
    assert match_parens(['()', ')']) == 'No'


def test_c8_r1():
    # [R1/normal] Parênteses aninhados balanceados com uma string por string: '(()' + ')' forma '(())', deve retornar 'Yes'
    assert match_parens(['(()', ')']) == 'Yes'


def test_c9_r1():
    # [R1/normal] Contagem correta mas fechamento antes da abertura em qualquer ordem: ')(' e ')(' não podem formar balanceada, deve retornar 'No'
    assert match_parens([')(', ')(']) == 'No'


def test_c10_r1():
    # [R1/fronteira] Uma string de abertura e uma de fechamento de tamanho 1 cada: '(' + ')' forma '()', deve retornar 'Yes'
    assert match_parens(['(', ')']) == 'Yes'


def test_c11_r1():
    # [R1/fronteira] Apenas uma abertura total com ausência de fechamento: '(' + '' não é balanceada, deve retornar 'No'
    assert match_parens(['(', '']) == 'No'


def test_c12_r1():
    # [R1/fronteira] Duas strings vazias e uma abertura não balanceada com o total ímpar de parênteses, deve retornar 'No'
    assert match_parens(['(', '()(']) == 'No'
