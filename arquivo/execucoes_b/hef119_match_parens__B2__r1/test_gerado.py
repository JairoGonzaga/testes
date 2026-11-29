"""Testes gerados pela condição B2 (agente v2) para hef119_match_parens."""

import math

import pytest

from alvo import match_parens


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: '()(' + ')' forma '()()' balanceada
    assert match_parens(['()(', ')']) == 'Yes'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: ')' + ')' nunca pode ser balanceada
    assert match_parens([')', ')']) == 'No'


def test_c3_r1():
    # [R1/normal] Ambas as strings vazias: a concatenação '' é boa
    assert match_parens(['', '']) == 'Yes'


def test_c4_r1():
    # [R1/normal] Uma string vazia e uma balanceada: '()' é boa
    assert match_parens(['', '()']) == 'Yes'


def test_c5_r1():
    # [R1/normal] Duas strings '(' e ')' : a ordem ')(' não serve mas '()' serve
    assert match_parens(['(', ')']) == 'Yes'


def test_c6_r1():
    # [R1/normal] Duas strings '(' : nenhuma ordem fecha os parênteses
    assert match_parens(['(', '(']) == 'No'


def test_c7_r1():
    # [R1/normal] Duas strings ')' : nenhuma ordem abre antes de fechar
    assert match_parens([')', '(']) == 'Yes'


def test_c8_r1():
    # [R1/normal] '(())' + '()' concatenado diretamente é boa
    assert match_parens(['(())', '()']) == 'Yes'


def test_c9_r1():
    # [R1/normal] '())' + '(' : a ordem '(' + '())' resulta em '(())' balanceada
    assert match_parens(['())', '(']) == 'Yes'


def test_c10_r1():
    # [R1/normal] '())' + '())' : contagem de abertas insuficiente, nenhuma ordem serve
    assert match_parens(['())', '())']) == 'No'


def test_c11_r1():
    # [R1/normal] '((' + '))' : concatenação '(())' é balanceada
    assert match_parens(['((', '))']) == 'Yes'


def test_c12_r1():
    # [R1/normal] ')(' + '()' : ')(' inicia por fechamento, mas '()' + ')(' = '())(' falha e ')(' + '()' falha; nenhuma ordem é boa
    assert match_parens([')(', '()']) == 'No'


def test_c13_r1():
    # [R1/normal] '(()' + ')' : concatenação '(())' é boa
    assert match_parens(['(()', ')']) == 'Yes'


def test_c14_r1():
    # [R1/normal] '()()' + '(((' : qualquer ordem deixa abertas sem fechar
    assert match_parens(['()()', '(((']) == 'No'


def test_c15_r1():
    # [R1/normal] Ordem importa: ')' + '(' falha, mas '(' + ')' é boa, deve retornar Yes
    assert match_parens([')', '(']) == 'Yes'


def test_c16_r1():
    # [R1/normal] Strings grandes balanceadas em conjunto: '((((' + '))))' é boa
    assert match_parens(['((((', '))))']) == 'Yes'


def test_c17_r1():
    # [R1/normal] Duas strings '())' e ')' : total de abertas 0 e fechadas 3, nenhuma ordem serve
    assert match_parens(['())', ')']) == 'No'


def test_c18_r1():
    # [R1/fronteira] Limite de saldo zero no meio: '())(' + '(' ... caso ')(' + ')(' ; nenhuma ordem fica balanceada com saldo nunca negativo
    assert match_parens([')(', ')(']) == 'No'


def test_c19_r1():
    # [R1/fronteira] Saldo nunca pode ficar negativo: ')' + '()' falha, mas '()' + ')' é boa
    assert match_parens([')', '()']) == 'Yes'


def test_c20_r1():
    # [R1/fronteira] Uma única parêntese de cada tipo com a outra vazia: '(' + '' não é balanceada
    assert match_parens(['(', '']) == 'No'


def test_c21_r1():
    # [R1/fronteira] Um único ')' com string vazia: nenhuma ordem balanceia
    assert match_parens([')', '']) == 'No'


def test_c22_r1():
    # [R1/fronteira] Saldo final zero exatamente: '(()' + '())' com total 3 abertas e 3 fechadas é boa
    assert match_parens(['(()', '())']) == 'Yes'


def test_c23_r1():
    # [R1/fronteira] Saldo final uma unidade acima de zero: '((' + ')))' nunca balanceia
    assert match_parens(['((', ')))']) == 'No'
