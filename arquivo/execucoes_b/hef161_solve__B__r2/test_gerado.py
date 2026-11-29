"""Testes gerados pela condição B (agente) para hef161_solve."""

import math

import pytest

from alvo import solve


def test_c1_r1():
    # [R1/normal] String apenas com dígitos não tem letras, portanto a string inteira deve ser invertida
    assert solve('1234') == '4321'


def test_c2_r1():
    # [R1/normal] Letras minúsculas devem ter o caso invertido para maiúsculas
    assert solve('ab') == 'AB'


def test_c3_r1():
    # [R1/normal] Caracteres não alfabéticos são mantidos; letras têm o caso invertido individualmente
    assert solve('#a@C') == '#A@c'


def test_c4_r1():
    # [R1/normal] Letras maiúsculas devem ser convertidas para minúsculas
    assert solve('AB') == 'ab'


def test_c5_r1():
    # [R1/normal] Mistura de maiúsculas e minúsculas, todas invertidas
    assert solve('aBcD') == 'AbCd'


def test_c6_r1():
    # [R1/fronteira] String vazia não contém letras; invertê-la resulta na string vazia
    assert solve('') == ''


def test_c7_r1():
    # [R1/fronteira] String de um único caractere letra tem o caso invertido
    assert solve('a') == 'A'


def test_c8_r1():
    # [R1/fronteira] String de um único caractere não letra não é alterada pela inversão de caso e, por não haver letras, é invertida (resultado igual)
    assert solve('#') == '#'


def test_c9_r1():
    # [R1/normal] String apenas com símbolos não contém letras, deve ser invertida
    assert solve('#@!') == '!@#'


def test_c10_r1():
    # [R1/normal] Espaços são caracteres não letra e são mantidos; letras têm o caso invertido
    assert solve('a b') == 'A B'


def test_c11_r1():
    # [R1/normal] Letras acentuadas são letras e devem ter o caso invertido
    assert solve('é') == 'É'


def test_c12_r1():
    # [R1/normal] Comprimento e posição de caracteres não letra são preservados ao inverter apenas o caso das letras
    assert solve('1a2B3') == '3b2A1'
