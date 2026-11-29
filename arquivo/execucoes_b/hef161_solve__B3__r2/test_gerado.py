"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef161_solve."""

import math

import pytest

from alvo import solve


def test_c1_r1():
    # [R1/normal] String apenas com dígitos, sem letras: deve ser invertida
    r = solve('1234')
    assert type(r).__name__ == 'str'
    assert r == '4321'


def test_c2_r1():
    # [R1/normal] Duas letras minúsculas: ambas devem virar maiúsculas
    r = solve('ab')
    assert type(r).__name__ == 'str'
    assert r == 'AB'


def test_c3_r1():
    # [R1/normal] Mistura de símbolos, letra minúscula e maiúscula: só as letras trocam de caixa
    r = solve('#a@C')
    assert type(r).__name__ == 'str'
    assert r == '#A@c'


def test_c4_r1():
    # [R1/normal] Única letra minúscula entre dígitos: inverte caixa e mantém os dígitos
    r = solve('1a2')
    assert type(r).__name__ == 'str'
    assert r == '1A2'


def test_c5_r1():
    # [R1/normal] Única letra maiúscula entre dígitos: vira minúscula
    r = solve('1A2')
    assert type(r).__name__ == 'str'
    assert r == '1a2'


def test_c6_r1():
    # [R1/normal] Palavra toda minúscula: deve virar toda maiúscula
    r = solve('hello')
    assert type(r).__name__ == 'str'
    assert r == 'HELLO'


def test_c7_r1():
    # [R1/normal] Palavra toda maiúscula: deve virar toda minúscula
    r = solve('WORLD')
    assert type(r).__name__ == 'str'
    assert r == 'world'


def test_c8_r1():
    # [R1/normal] Letras alternadas em caixa: cada uma inverte independentemente
    r = solve('aBcD')
    assert type(r).__name__ == 'str'
    assert r == 'AbCd'


def test_c9_r1():
    # [R1/normal] Símbolos e espaços puros, sem letras: deve inverter a string inteira
    r = solve('a b!')
    assert type(r).__name__ == 'str'
    assert r == 'A B!'


def test_c10_r1():
    # [R1/normal] Somente símbolos sem letras: deve ser invertida
    r = solve('#@!')
    assert type(r).__name__ == 'str'
    assert r == '!@#'


def test_c11_r1():
    # [R1/normal] String com letras e dígitos misturados: letras invertem caixa, dígitos permanecem
    r = solve('a1B2c3')
    assert type(r).__name__ == 'str'
    assert r == 'A1b2C3'


def test_c12_r1():
    # [R1/normal] Letras com símbolos ao redor: símbolos intactos
    r = solve('*x*Y*')
    assert type(r).__name__ == 'str'
    assert r == '*X*y*'


def test_c13_r1():
    # [R1/normal] Espaços separando letras: espaços mantidos, letras invertidas
    r = solve('a B c')
    assert type(r).__name__ == 'str'
    assert r == 'A b C'


def test_c14_r1():
    # [R1/fronteira] Um único caractere letra minúscula: deve virar maiúscula
    r = solve('a')
    assert type(r).__name__ == 'str'
    assert r == 'A'


def test_c15_r1():
    # [R1/fronteira] Um único caractere letra maiúscula: deve virar minúscula
    r = solve('Z')
    assert type(r).__name__ == 'str'
    assert r == 'z'


def test_c16_r1():
    # [R1/fronteira] Um único caractere não-letra: sem letras, deve ser invertido (trivialmente igual)
    r = solve('7')
    assert type(r).__name__ == 'str'
    assert r == '7'


def test_c17_r1():
    # [R1/fronteira] String vazia: sem letras, a inversão resulta em string vazia
    r = solve('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c18_r1():
    # [R1/fronteira] Letra no início e no fim, símbolos no meio: apenas as letras mudam de caixa
    r = solve('a#b')
    assert type(r).__name__ == 'str'
    assert r == 'A#B'


def test_c19_r1():
    # [R1/fronteira] Letra no último caractere apenas: troca de caixa só nele
    r = solve('12z')
    assert type(r).__name__ == 'str'
    assert r == '12Z'


def test_c20_r1():
    # [R1/fronteira] Letra no primeiro caractere apenas: troca de caixa só nele
    r = solve('q34')
    assert type(r).__name__ == 'str'
    assert r == 'Q34'


def test_c21_r1():
    # [R1/fronteira] Par de dígitos sem letras: inversão da string
    r = solve('12')
    assert type(r).__name__ == 'str'
    assert r == '21'
