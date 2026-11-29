"""Testes gerados pela condição B (agente) para hef086_anti_shuffle."""

import math

import pytest

from alvo import anti_shuffle


def test_c1_r1():
    # [R1/normal] Palavra de uma letra permanece inalterada
    assert anti_shuffle('Hi') == 'Hi'


def test_c2_r1():
    # [R1/normal] Palavra com letras fora de ordem alfabética é reordenada pelo valor ASCII
    assert anti_shuffle('hello') == 'ehllo'


def test_c3_r1():
    # [R1/normal] Cada palavra é ordenada independentemente, pontuação incluída, e a ordem das palavras e espaços é mantida
    assert anti_shuffle('Hello World!!!') == 'Hello !!!Wdlor'


def test_c4_r1():
    # [R1/fronteira] String vazia retorna string vazia
    assert anti_shuffle('') == ''


def test_c5_r1():
    # [R1/fronteira] Espaços consecutivos são preservados na mesma posição
    assert anti_shuffle('ba  dc') == 'ab  cd'


def test_c6_r1():
    # [R1/fronteira] Espaços no início e no fim da string são preservados
    assert anti_shuffle(' cba ') == ' abc '


def test_c7_r1():
    # [R1/normal] Ordenação por valor ASCII: letras maiúsculas (65-90) vêm antes das minúsculas (97-122)
    assert anti_shuffle('bA') == 'Ab'


def test_c8_r1():
    # [R1/normal] Caracteres repetidos são agrupados em ordem crescente
    assert anti_shuffle('banana') == 'aaabnn'


def test_c9_r1():
    # [R1/normal] Palavra já ordenada permanece inalterada
    assert anti_shuffle('abc') == 'abc'


def test_c10_r1():
    # [R1/fronteira] String composta apenas por espaços permanece igual
    assert anti_shuffle('   ') == '   '
