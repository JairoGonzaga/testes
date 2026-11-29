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
    # [R1/normal] Exemplo da docstring: ')' + ')' nunca fica balanceada
    r = match_parens([')', ')'])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c3_r1():
    # [R1/normal] Duas strings vazias concatenadas resultam em string vazia, considerada boa
    r = match_parens(['', ''])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c4_r1():
    # [R1/normal] Uma string vazia e uma balanceada: a ordem não importa, resultado Yes
    r = match_parens(['', '()'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c5_r1():
    # [R1/normal] Uma string vazia e uma desbalanceada apenas com ')': No
    r = match_parens(['', ')'])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c6_r1():
    # [R1/normal] Ambas balanceadas e já concatenáveis: Yes
    r = match_parens(['(())', '()'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c7_r1():
    # [R1/normal] Concatenação só é boa se a segunda string vier antes: '))' e '((' -> '(()' ... ordem '(('+'))' produz boa
    r = match_parens(['))', '(('])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c8_r1():
    # [R1/normal] Ambas só com '(': nenhuma ordem fecha os parênteses, No
    r = match_parens(['((', '('])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c9_r1():
    # [R1/normal] Ambas só com ')': No
    r = match_parens(['))', ')'])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c10_r1():
    # [R1/normal] '(' e ')' simples: '()' é boa, Yes
    r = match_parens(['(', ')'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c11_r1():
    # [R1/normal] Par ')(' e '()' : concatenar '()' + ')(' ou ')(' + '()' ; a boa é '())(' não; verifica caso sem solução: No
    r = match_parens([')(', '()'])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c12_r1():
    # [R1/normal] '(()' e ')' : ordem '(()' + ')' = '(())' boa, Yes
    r = match_parens(['(()', ')'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c13_r1():
    # [R1/normal] Strings com parênteses intercalados que formam boa apenas na ordem invertida: ')(' e ')(' sem solução, No
    r = match_parens([')(', ')('])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c14_r1():
    # [R1/normal] '()()' e '(' : '()()(' não boa, '(' + '()()' não boa; No
    r = match_parens(['()()', '('])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c15_r1():
    # [R1/normal] '((' e '))' : '(())' boa, Yes
    r = match_parens(['((', '))'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c16_r1():
    # [R1/fronteira] Profundidade máxima de aninhamento equilibrada com strings unitárias '(' e ')' em ordem
    r = match_parens(['(((', ')))'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c17_r1():
    # [R1/fronteira] Saldo parcial negativo em toda ordem possível: ')' + '(' gera ')(' ruim, '(' + ')' gera '()' boa, Yes (limite entre prefixo ok e ruim)
    r = match_parens([')', '('])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c18_r1():
    # [R1/fronteira] Diferença de um parêntese: '(((' e ')' -> total desbalanceado, No
    r = match_parens(['(((', ')'])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c19_r1():
    # [R1/fronteira] Diferença de um parêntese no outro sentido: '(' e '))' -> No
    r = match_parens(['(', '))'])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c20_r1():
    # [R1/fronteira] Duas strings unitárias iguais '(' e '(' -> No
    r = match_parens(['(', '('])
    assert type(r).__name__ == 'str'
    assert r == 'No'


def test_c21_r1():
    # [R1/fronteira] Uma string longa balanceada e outra vazia: Yes
    r = match_parens(['(()())', ''])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c22_r1():
    # [R1/fronteira] Prefixo que fica negativo antes do fechamento: ')(' com '()' -> No; testa que saldo nunca pode ficar negativo
    r = match_parens([')()', '('])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c24_r1():
    # [R1/invalida] Lista com três elementos (fora do contrato de duas strings); regras não definem resultado
    r = match_parens(['()', '()', '()'])
    assert type(r).__name__ == 'str'
    assert r == 'Yes'


def test_c25_r1():
    # [R1/invalida] Caractere fora do alfabeto '(' ')' ; regras não definem comportamento
    r = match_parens(['(a', ')'])
    assert type(r).__name__ == 'str'
    assert r == 'No'
