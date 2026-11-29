"""Testes gerados pela condição B (agente) para hef086_anti_shuffle."""

import math

import pytest

from alvo import anti_shuffle


def test_c1_r1():
    # [R1/normal] Palavra de uma letra permanece igual
    assert anti_shuffle('Hi') == 'Hi'


def test_c2_r1():
    # [R1/normal] Palavra única é reordenada pelos valores ASCII dos caracteres
    assert anti_shuffle('hello') == 'ehllo'


def test_c3_r1():
    # [R1/normal] Cada palavra é ordenada independentemente, mantendo a ordem das palavras e espaços; pontuação é ordenada junto com as letras pelo valor ASCII
    assert anti_shuffle('Hello World!!!') == 'Hello !!!Wdlor'


def test_c4_r1():
    # [R1/normal] Letras maiúsculas vêm antes das minúsculas por terem valor ASCII menor
    assert anti_shuffle('bA') == 'Ab'


def test_c5_r1():
    # [R1/fronteira] String vazia retorna string vazia
    assert anti_shuffle('') == ''


def test_c6_r1():
    # [R1/fronteira] Somente espaço é preservado, pois espaços separam palavras e devem ser mantidos
    assert anti_shuffle(' ') == ' '


def test_c7_r1():
    # [R1/fronteira] Múltiplos espaços consecutivos são mantidos na mesma posição
    assert anti_shuffle('b  a') == 'b  a'


def test_c8_r1():
    # [R1/fronteira] Espaços à esquerda e à direita são preservados nas mesmas posições
    assert anti_shuffle(' ba ') == ' ab '


def test_c9_r1():
    # [R1/normal] Palavras já ordenadas não são alteradas e a ordem entre palavras é mantida
    assert anti_shuffle('abc def') == 'abc def'
