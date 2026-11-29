"""Testes gerados pela condição B2 (agente v2) para hef161_solve."""

import math

import pytest

from alvo import solve


def test_c1_r1():
    # [R1/normal] String apenas com dígitos não contém letras: deve ser invertida
    assert solve('1234') == '4321'


def test_c2_r1():
    # [R1/normal] Letras minúsculas são convertidas para maiúsculas (caso único)
    assert solve('ab') == 'AB'


def test_c3_r1():
    # [R1/normal] Caracteres não-letra são mantidos; letras têm o caso invertido
    assert solve('#a@C') == '#A@c'


def test_c4_r1():
    # [R1/normal] Letras maiúsculas são convertidas para minúsculas
    assert solve('ABC') == 'abc'


def test_c5_r1():
    # [R1/normal] Mistura de maiúsculas e minúsculas tem o caso invertido em cada letra
    assert solve('aBcD') == 'AbCd'


def test_c6_r1():
    # [R1/normal] Letras com inversão de caso, mantendo dígitos e símbolos nas mesmas posições
    assert solve('a1B2c3') == 'A1b2C3'


def test_c7_r1():
    # [R1/normal] Espaços são caracteres não-letra e devem ser mantidos
    assert solve('a b c') == 'A B C'


def test_c8_r1():
    # [R1/normal] Apenas símbolos (sem letras) implicam inversão da string
    assert solve('#@!') == '!@#'


def test_c9_r1():
    # [R1/normal] String sem letras com espaços é invertida inteiramente, incluindo espaços
    assert solve('1 2 3') == '3 2 1'


def test_c10_r1():
    # [R1/normal] Sem letras, a string deve ser invertida (palíndromo permanece igual)
    assert solve('12321') == '12321'


def test_c11_r1():
    # [R1/fronteira] Única letra minúscula (menor caso com letra) tem caso invertido
    assert solve('a') == 'A'


def test_c12_r1():
    # [R1/fronteira] Única letra maiúscula tem caso invertido
    assert solve('Z') == 'z'


def test_c13_r1():
    # [R1/fronteira] Único caractere não-letra: sem letras, a string é invertida (resultado igual)
    assert solve('5') == '5'


def test_c14_r1():
    # [R1/fronteira] String vazia não contém letras e, invertida, continua vazia
    assert solve('') == ''


def test_c15_r1():
    # [R1/fronteira] Letra de fronteira 'a' (início do intervalo minúsculo) e 'z' (fim) são invertidas
    assert solve('az') == 'AZ'


def test_c16_r1():
    # [R1/fronteira] Letras de fronteira 'A' e 'Z' (intervalo maiúsculo) são invertidas
    assert solve('AZ') == 'az'


def test_c17_r1():
    # [R1/fronteira] Caracteres logo abaixo de 'A' ('@') e logo acima de 'Z' ('[') não são letras e são mantidos; sem letras, invertidos
    assert solve('@[') == '[@'


def test_c18_r1():
    # [R1/fronteira] Caracteres logo abaixo de 'a' ('`') e logo acima de 'z' ('{') não são letras; combinados com letra, são mantidos e a letra tem caso invertido
    assert solve('`a{') == '`A{'


def test_c19_r1():
    # [R1/normal] Caso exemplo com maiúsculas e não-letras intercalados
    assert solve('Hello, World!') == 'hELLO, wORLD!'


def test_c20_r1():
    # [R1/normal] Letras acentuadas/não-ASCII: caso invertido conforme convenção de letras de Unicode
    assert solve('é') == 'É'


def test_c21_r1():
    # [R1/normal] Sequência longa de letras minúsculas tem todos os caracteres com caso invertido
    assert solve('abcdefghijklmnopqrstuvwxyz') == 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def test_c22_r1():
    # [R1/normal] Número com letras no meio e no fim mantém posições dos não-letras
    assert solve('x9Y') == 'X9y'
