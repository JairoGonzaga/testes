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
    # [R1/normal] Ordem inversa é necessária: ')' + '(' não funciona, mas '(' + ')' sim, deve retornar 'Yes'
    assert match_parens([')', '(']) == 'Yes'


def test_c4_r1():
    # [R1/normal] Duas strings já balanceadas em qualquer ordem, deve retornar 'Yes'
    assert match_parens(['(())', '()']) == 'Yes'


def test_c5_r1():
    # [R1/normal] Concatenação '(()' + ')' gera '(())' balanceada, deve retornar 'Yes'
    assert match_parens(['(()', ')']) == 'Yes'


def test_c6_r1():
    # [R1/normal] Nenhuma ordem produz string balanceada: '(()' + '(' tem três aberturas e uma fechamento, deve retornar 'No'
    assert match_parens(['(()', '(']) == 'No'


def test_c7_r1():
    # [R1/normal] Ambas as strings são abertura apenas, deve retornar 'No'
    assert match_parens(['(', '(']) == 'No'


def test_c8_r1():
    # [R1/normal] Ambas as strings são fechamento apenas, deve retornar 'No' (contraponto ao caso de quantidades balanceadas)
    assert match_parens([')', ')']) == 'No'


def test_c9_r1():
    # [R1/fronteira] Strings vazias: a concatenação vazia é balanceada, deve retornar 'Yes'
    assert match_parens(['', '']) == 'Yes'


def test_c10_r1():
    # [R1/fronteira] Uma string vazia e uma balanceada, deve retornar 'Yes'
    assert match_parens(['', '()']) == 'Yes'


def test_c11_r1():
    # [R1/fronteira] Uma string vazia e uma não balanceada com um único parêntese, deve retornar 'No'
    assert match_parens(['', '(']) == 'No'


def test_c12_r1():
    # [R1/fronteira] Strings de um único caractere com ordem válida: ')' e '(' formam '()', deve retornar 'Yes'
    assert match_parens([')', '(']) == 'Yes'


def test_c13_r1():
    # [R1/normal] Strings longas balanceadas em ordem alternada, deve retornar 'Yes'
    assert match_parens(['((((', '))))']) == 'Yes'


def test_c14_r1():
    # [R1/normal] Paridade ímpar de parênteses no total impossibilita balanceamento, deve retornar 'No'
    assert match_parens(['()', '(']) == 'No'
