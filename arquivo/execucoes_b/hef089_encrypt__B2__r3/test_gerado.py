"""Testes gerados pela condição B2 (agente v2) para hef089_encrypt."""

import math

import pytest

from alvo import encrypt


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'hi' desloca cada letra 4 posições (2*2) para frente: h->l, i->m
    assert encrypt('hi') == 'lm'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'asdfghjkl' deslocado 4 posições
    assert encrypt('asdfghjkl') == 'ewhjklnop'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'gf' deslocado 4 posições
    assert encrypt('gf') == 'kj'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'et' deslocado 4 posições
    assert encrypt('et') == 'ix'


def test_c5_r1():
    # [R1/normal] Letra 'a' simples desloca para 'e'
    assert encrypt('a') == 'e'


def test_c6_r1():
    # [R1/normal] Letra 'z' dá a volta no alfabeto: z->d
    assert encrypt('z') == 'd'


def test_c7_r1():
    # [R1/fronteira] Letras 'v','w','x','y','z' (que ultrapassam o fim do alfabeto) são rotacionadas circularmente
    assert encrypt('vwxyz') == 'zabcd'


def test_c8_r1():
    # [R1/fronteira] Letra 'u' é a última que não dá a volta: u->y
    assert encrypt('u') == 'y'


def test_c9_r1():
    # [R1/fronteira] Letra 'v' é a primeira que dá a volta: v->z
    assert encrypt('v') == 'z'


def test_c10_r1():
    # [R1/normal] Maiúscula 'A' é tratada como o alfabeto (ou preservada) conforme regra; caso com letras minúsculas apenas é o padrão, aqui verifica string vazia
    assert encrypt('') == ''


def test_c11_r1():
    # [R1/normal] Alfabeto completo: cada letra desloca 4 posições
    assert encrypt('abcdefghijklmnopqrstuvwxyz') == 'efghijklmnopqrstuvwxyzabcd'


def test_c12_r1():
    # [R1/normal] Palavra 'hello' cifrada letra a letra
    assert encrypt('hello') == 'lipps'


def test_c13_r1():
    # [R1/normal] Palavra 'python' cifrada letra a letra
    assert encrypt('python') == 'tcxlsr'


def test_c14_r1():
    # [R1/normal] Letra 'b' desloca para 'f'
    assert encrypt('b') == 'f'


def test_c15_r1():
    # [R1/normal] Letra 'm' desloca para 'q'
    assert encrypt('m') == 'q'


def test_c16_r1():
    # [R1/normal] Letra 'n' desloca para 'r'
    assert encrypt('n') == 'r'


def test_c17_r1():
    # [R1/normal] Palavra 'abc' desloca para 'efg'
    assert encrypt('abc') == 'efg'


def test_c18_r1():
    # [R1/normal] Palavra 'xyz' dá a volta: xyz->bcd
    assert encrypt('xyz') == 'bcd'


def test_c19_r1():
    # [R1/normal] Palavra 'zebra' cifrada
    assert encrypt('zebra') == 'dicfe'


def test_c20_r1():
    # [R1/normal] Palavra 'secret' cifrada
    assert encrypt('secret') == 'wigvix'


def test_c21_r1():
    # [R1/normal] Palavra 'code' cifrada
    assert encrypt('code') == 'gsvi'


def test_c22_r1():
    # [R1/normal] Palavra 'test' cifrada
    assert encrypt('test') == 'xiwx'


def test_c23_r1():
    # [R1/normal] Palavra 'shift' cifrada
    assert encrypt('shift') == 'wlmyj'
