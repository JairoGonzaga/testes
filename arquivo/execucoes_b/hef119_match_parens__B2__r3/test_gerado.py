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
    # [R1/normal] Duas strings vazias concatenadas formam string vazia, que é balanceada
    assert match_parens(['', '']) == 'Yes'


def test_c4_r1():
    # [R1/normal] Uma string vazia e uma string balanceada: a ordem não importa, resultado é balanceado
    assert match_parens(['', '()']) == 'Yes'


def test_c5_r1():
    # [R1/normal] Ordem invertida: '(' + '()' não é balanceada, mas '()' + '(' também não; porém '()' + ')' ... caso com solução só na ordem '(' antes de ')'
    assert match_parens([')', '(']) == 'Yes'


def test_c6_r1():
    # [R1/normal] Duas strings de abertura apenas: nenhuma ordem fecha parênteses
    assert match_parens(['((', '((']) == 'No'


def test_c7_r1():
    # [R1/normal] Duas strings de fechamento apenas: nenhuma ordem abre parênteses
    assert match_parens(['))', '))']) == 'No'


def test_c8_r1():
    # [R1/normal] Ambas balanceadas individualmente e concatenáveis em qualquer ordem
    assert match_parens(['()', '()']) == 'Yes'


def test_c9_r1():
    # [R1/normal] Concatenação '(())' + '()' é balanceada, portanto deve haver solução
    assert match_parens(['(())', '()']) == 'Yes'


def test_c10_r1():
    # [R1/normal] Uma abertura e um fechamento: '(' + ')' forma '()' balanceada
    assert match_parens(['(', ')']) == 'Yes'


def test_c11_r1():
    # [R1/normal] Uma abertura e uma string de dois fechamentos: total desbalanceado (1 abre, 2 fecha)
    assert match_parens(['(', '))']) == 'No'


def test_c12_r1():
    # [R1/normal] Número de aberturas e fechamentos totais iguais mas fechamento aparece antes em qualquer ordem possível
    assert match_parens(['))', '((']) == 'No'


def test_c13_r1():
    # [R1/normal] Ordem '(()' + ')' forma '(())' balanceada
    assert match_parens(['(()', ')']) == 'Yes'


def test_c14_r1():
    # [R1/normal] String com fechamento em excesso no início, mas combinação com abertura pode balancear: ')(' + '()' forma ... só ')(' seguido de '()' falha; '()' + ')(' forma '()()' ... verifica solução existente
    assert match_parens([')(', '()']) == 'Yes'


def test_c15_r1():
    # [R1/normal] Duas strings que não podem ser balanceadas por qualquer ordem, prefixo com fechamento sem abertura prévia
    assert match_parens(['())', '(']) == 'No'


def test_c16_r1():
    # [R1/normal] Strings longas balanceáveis: '((((' + '))))' em qualquer ordem resulta em balanceada na ordem abertura-fechamento
    assert match_parens(['))))', '((((']) == 'Yes'


def test_c17_r1():
    # [R1/fronteira] Limite de balanceamento: total de aberturas igual ao de fechamentos, mas falha de prefixo em ambas as ordens
    assert match_parens([')(', ')(']) == 'No'


def test_c18_r1():
    # [R1/fronteira] Fronteira: total de aberturas uma unidade a mais que fechamentos, resultado deve ser No
    assert match_parens(['(((', '))']) == 'No'


def test_c19_r1():
    # [R1/fronteira] Fronteira: uma string vazia e outra com um único parêntese não podem balancear
    assert match_parens(['', '(']) == 'No'


def test_c20_r1():
    # [R1/fronteira] Fronteira: balanceamento exato com uma string de abertura e uma de fechamento de tamanho igual
    assert match_parens(['((', '))']) == 'Yes'


def test_c21_r1():
    # [R1/fronteira] Fronteira: ordem de concatenação decide: '))' + '((' falha, '((' + '))' funciona
    assert match_parens(['))', '((']) == 'No'


def test_c22_r1():
    # [R1/invalida] Entrada com lista de tamanho diferente de dois não é coberta pela regra; a regra define apenas listas de duas strings
    with pytest.raises(IndexError):
        match_parens(['()'])
