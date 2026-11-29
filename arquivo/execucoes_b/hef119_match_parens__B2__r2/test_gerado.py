"""Testes gerados pela condição B2 (agente v2) para hef119_match_parens."""

import math

import pytest

from alvo import match_parens


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: concatenar '()(' + ')' gera '()()' balanceada
    assert match_parens(['()(', ')']) == 'Yes'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: ')' e ')' nunca formam string balanceada
    assert match_parens([')', ')']) == 'No'


def test_c3_r1():
    # [R1/normal] Ambas as strings vazias: concatenação vazia é balanceada
    assert match_parens(['', '']) == 'Yes'


def test_c4_r1():
    # [R1/normal] Uma string vazia e uma balanceada
    assert match_parens(['', '()']) == 'Yes'


def test_c5_r1():
    # [R1/normal] Uma string vazia e uma desbalanceada de abertura
    assert match_parens(['', '(']) == 'No'


def test_c6_r1():
    # [R1/normal] '(' + ')' forma '()' balanceada
    assert match_parens(['(', ')']) == 'Yes'


def test_c7_r1():
    # [R1/normal] Ordem importa: ')' + '(' não é balanceada, mas '(' + ')' é; deve retornar Yes
    assert match_parens([')', '(']) == 'Yes'


def test_c8_r1():
    # [R1/normal] Duas aberturas: nenhuma ordem fecha os parênteses
    assert match_parens(['((', '))']) == 'Yes'


def test_c9_r1():
    # [R1/normal] Só aberturas: nunca balanceada
    assert match_parens(['((', '(']) == 'No'


def test_c10_r1():
    # [R1/normal] Só fechamentos: nunca balanceada
    assert match_parens(['))', ')']) == 'No'


def test_c11_r1():
    # [R1/normal] Exemplo do enunciado '(())()' é balanceada: concatenação de '(()' + ')()'
    assert match_parens(['(()', ')()']) == 'Yes'


def test_c12_r1():
    # [R1/normal] '())' não é balanceada; combinada com '(' gera '(())' balanceada na ordem certa
    assert match_parens(['())', '(']) == 'Yes'


def test_c13_r1():
    # [R1/normal] Duas strings, nenhuma ordem produz balanceamento (fechamentos excedem aberturas no total)
    assert match_parens(['(', '))']) == 'No'


def test_c14_r1():
    # [R1/normal] Balanceamento de contagem mas com prefixo inválido em qualquer ordem: ')(' + '()' ... ordem '()' + ')(' não é balanceada; ')(' + '()' tampouco; deve ser No
    assert match_parens([')(', '()']) == 'No'


def test_c15_r1():
    # [R1/normal] Blocos aninhados balanceados já prontos em uma das strings
    assert match_parens(['(()())', '']) == 'Yes'


def test_c16_r1():
    # [R1/normal] String balanceada seguida de fechamento extra: não há ordem válida
    assert match_parens(['()', ')']) == 'No'


def test_c17_r1():
    # [R1/normal] Abertura da segunda string fecha fechamento da primeira em ordem alternativa
    assert match_parens(['))(', '((']) == 'No'


def test_c18_r1():
    # [R1/normal] Strings longas com balanceamento possível: '((((' + '))))'
    assert match_parens(['((((', '))))']) == 'Yes'


def test_c19_r1():
    # [R1/fronteira] Limite: contagem igual de '(' e ')' mas em ordem que impede balanceamento em qualquer concatenação
    assert match_parens(['))', '((']) == 'No'


def test_c20_r1():
    # [R1/fronteira] Limite: diferença de uma abertura a mais com possibilidade de balanceamento impossível (total ímpar)
    assert match_parens(['(', '()']) == 'No'


def test_c21_r1():
    # [R1/fronteira] Limite: string única fechamento-abertura com contagem igual, ordem ')(' possível em uma concatenação com '()'
    assert match_parens([')', '()(']) == 'No'


def test_c22_r1():
    # [R1/fronteira] Limite: uma string vazia e fechamento único: não há como balancear
    assert match_parens(['', ')']) == 'No'


def test_c23_r1():
    # [R1/fronteira] Limite: uma string vazia e abertura única: não há como balancear
    assert match_parens(['(', '']) == 'No'


def test_c24_r1():
    # [R1/normal] Retorno é a string 'Yes' exatamente (não booleano)
    assert match_parens(['(', ')']) == 'Yes'


def test_c25_r1():
    # [R1/normal] Retorno é a string 'No' exatamente (não booleano)
    assert match_parens(['(((', ')']) == 'No'
