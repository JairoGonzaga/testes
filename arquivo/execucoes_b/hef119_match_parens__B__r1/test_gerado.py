"""Testes gerados pela condição B (agente) para hef119_match_parens."""

import math

import pytest

from alvo import match_parens


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: '()(' + ')' forma '()()' balanceada, deve retornar 'Yes'
    assert match_parens(['()(', ')']) == 'Yes'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: ')' + ')' nunca pode ser balanceada, deve retornar 'No'
    assert match_parens([')', ')']) == 'No'


def test_c3_r1():
    # [R1/normal] Ordem invertida é necessária: '(' + '()' só fica balanceada como '()(' ... na verdade '(' + ')' forma '()' balanceada, deve retornar 'Yes'
    assert match_parens(['(', ')']) == 'Yes'


def test_c4_r1():
    # [R1/normal] Ambas as strings já balanceadas em qualquer ordem: '()' e '()' formam string boa, deve retornar 'Yes'
    assert match_parens(['()', '()']) == 'Yes'


def test_c5_r1():
    # [R1/normal] Ordem correta exige colocar '(' antes de ')': ')(' + '(' não pode ser balanceada em nenhuma ordem? Verifica-se: '(' + ')(' -> '()(' não; ')(' + '(' -> ')((' não; logo deve retornar 'No'
    assert match_parens([')(', '(']) == 'No'


def test_c6_r1():
    # [R1/normal] Duas strings de abertura não podem fechar parênteses, deve retornar 'No'
    assert match_parens(['(', '(']) == 'No'


def test_c7_r1():
    # [R1/normal] Strings vazias concatenadas formam string vazia, que é boa (balanceada), deve retornar 'Yes'
    assert match_parens(['', '']) == 'Yes'


def test_c8_r1():
    # [R1/fronteira] Uma string vazia e uma balanceada: concatenação é balanceada, deve retornar 'Yes'
    assert match_parens(['', '(())']) == 'Yes'


def test_c9_r1():
    # [R1/fronteira] Uma string vazia e uma desbalanceada: nenhuma ordem produz string boa, deve retornar 'No'
    assert match_parens(['', '())']) == 'No'


def test_c10_r1():
    # [R1/fronteira] Strings de um único caractere: '(' e ')' formam '()' boa, deve retornar 'Yes'
    assert match_parens(['(', ')']) == 'Yes'


def test_c11_r1():
    # [R1/fronteira] Dois caracteres de fechamento isolados não formam string boa, deve retornar 'No'
    assert match_parens([')', '(']) == 'No'


def test_c12_r1():
    # [R1/normal] Parênteses aninhados: '(()' + ')' forma '(())' boa, deve retornar 'Yes'
    assert match_parens(['(()', ')']) == 'Yes'


def test_c13_r1():
    # [R1/normal] Contagem correta mas ordem impossível de corrigir: '))' + '((' deve retornar 'Yes' pois '((' + '))' forma '(())'
    assert match_parens(['))', '((']) == 'Yes'


def test_c14_r1():
    # [R1/normal] Número ímpar total de parênteses nunca é balanceado, deve retornar 'No'
    assert match_parens(['(((', ')']) == 'No'
