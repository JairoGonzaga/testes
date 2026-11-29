"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef161_solve."""

import math

import pytest

from alvo import solve


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: string só com dígitos, sem letras, deve ser invertida
    r = solve('1234')
    assert type(r).__name__ == 'str'
    assert r == '4321'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: duas letras minúsculas devem ter o caso invertido
    r = solve('ab')
    assert type(r).__name__ == 'str'
    assert r == 'AB'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: mistura de símbolos e letras de casos diferentes
    r = solve('#a@C')
    assert type(r).__name__ == 'str'
    assert r == '#A@c'


def test_c4_r1():
    # [R1/normal] Uma única letra minúscula deve virar maiúscula
    r = solve('a')
    assert type(r).__name__ == 'str'
    assert r == 'A'


def test_c5_r1():
    # [R1/normal] Uma única letra maiúscula deve virar minúscula
    r = solve('Z')
    assert type(r).__name__ == 'str'
    assert r == 'z'


def test_c6_r1():
    # [R1/normal] Todas as letras maiúsculas devem ser convertidas para minúsculas
    r = solve('ABC')
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c7_r1():
    # [R1/normal] Todas as letras minúsculas devem ser convertidas para maiúsculas
    r = solve('xyz')
    assert type(r).__name__ == 'str'
    assert r == 'XYZ'


def test_c8_r1():
    # [R1/normal] Letras alternadas em caixa devem ter cada caso invertido
    r = solve('aBcD')
    assert type(r).__name__ == 'str'
    assert r == 'AbCd'


def test_c9_r1():
    # [R1/normal] Espaços e pontuação devem ser mantidos enquanto letras são invertidas
    r = solve('a b!')
    assert type(r).__name__ == 'str'
    assert r == 'A B!'


def test_c10_r1():
    # [R1/normal] Letras com dígitos intercalados: apenas as letras mudam de caixa
    r = solve('a1B2')
    assert type(r).__name__ == 'str'
    assert r == 'A1b2'


def test_c11_r1():
    # [R1/normal] Símbolos isolados sem letras devem ser invertidos de ordem
    r = solve('#@!')
    assert type(r).__name__ == 'str'
    assert r == '!@#'


def test_c12_r1():
    # [R1/normal] Dígito único sem letras deve permanecer o mesmo
    r = solve('7')
    assert type(r).__name__ == 'str'
    assert r == '7'


def test_c13_r1():
    # [R1/fronteira] String vazia não contém letras e, por isso, deve ser 'invertida' resultando em vazio
    r = solve('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c14_r1():
    # [R1/fronteira] Letra minúscula no limite inferior do alfabeto ('a') vs. maiúscula no limite superior ('Z') em uma mesma string
    r = solve('aZ')
    assert type(r).__name__ == 'str'
    assert r == 'Az'


def test_c15_r1():
    # [R1/fronteira] Caracteres logo abaixo e logo acima das faixas de letras ASCII ('@' e '[') não são letras e devem ser mantidos
    r = solve('@[`{')
    assert type(r).__name__ == 'str'
    assert r == '{`[@'


def test_c16_r1():
    # [R1/fronteira] Par de caracteres de fronteira '0' e '9' sem letras: string invertida
    r = solve('09')
    assert type(r).__name__ == 'str'
    assert r == '90'


def test_c17_r1():
    # [R1/fronteira] Espaço como único caractere: não é letra, string invertida (inalterada)
    r = solve(' ')
    assert type(r).__name__ == 'str'
    assert r == ' '


def test_c18_r1():
    # [R1/fronteira] Uma letra acompanhada de um não-letra: a inversão de caixa ocorre apenas na letra
    r = solve('a1')
    assert type(r).__name__ == 'str'
    assert r == 'A1'
