"""Testes gerados pela condição B (agente) para hef086_anti_shuffle."""

import math

import pytest

from alvo import anti_shuffle


def test_c1_r1():
    # [R1/normal] Palavra de uma única letra permanece igual
    assert anti_shuffle('Hi') == 'Hi'


def test_c2_r1():
    # [R1/normal] Caracteres de uma palavra são ordenados em ordem crescente de valor ASCII
    assert anti_shuffle('hello') == 'ehllo'


def test_c3_r1():
    # [R1/normal] Cada palavra é ordenada independentemente, mantendo a ordem das palavras, espaços e pontuação; pontuação (ASCII menor que letras) vai antes das letras
    assert anti_shuffle('Hello World!!!') == 'Hello !!!Wdlor'


def test_c4_r1():
    # [R1/normal] Letras maiúsculas (ASCII menor) são ordenadas antes das minúsculas dentro da palavra
    assert anti_shuffle('bA') == 'Ab'


def test_c5_r1():
    # [R1/normal] Espaços entre palavras são preservados em quantidade e posição
    assert anti_shuffle('ba  dc') == 'ab  cd'


def test_c6_r1():
    # [R1/fronteira] String vazia retorna string vazia
    assert anti_shuffle('') == ''


def test_c7_r1():
    # [R1/fronteira] String composta apenas por espaços é preservada sem alteração
    assert anti_shuffle('   ') == '   '


def test_c8_r1():
    # [R1/fronteira] Espaços no início e no fim da string são mantidos
    assert anti_shuffle(' ba ') == ' ab '


def test_c9_r1():
    # [R1/normal] Palavra já ordenada permanece inalterada
    assert anti_shuffle('abc') == 'abc'


def test_c10_r1():
    # [R1/normal] Palavra com caracteres repetidos é ordenada mantendo as repetições
    assert anti_shuffle('banana') == 'aaabnn'
