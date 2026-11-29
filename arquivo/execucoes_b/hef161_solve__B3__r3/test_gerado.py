"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef161_solve."""

import math

import pytest

from alvo import solve


def test_c1_r1():
    # [R1/normal] Apenas dígitos: não há letras, a string inteira deve ser invertida
    r = solve('1234')
    assert type(r).__name__ == 'str'
    assert r == '4321'


def test_c2_r1():
    # [R1/normal] Duas letras minúsculas: ambas devem trocar para maiúsculas
    r = solve('ab')
    assert type(r).__name__ == 'str'
    assert r == 'AB'


def test_c3_r1():
    # [R1/normal] Mistura de símbolos e letras: letras invertem caixa, símbolos permanecem
    r = solve('#a@C')
    assert type(r).__name__ == 'str'
    assert r == '#A@c'


def test_c4_r1():
    # [R1/normal] Uma única letra minúscula deve ser convertida para maiúscula
    r = solve('a')
    assert type(r).__name__ == 'str'
    assert r == 'A'


def test_c5_r1():
    # [R1/normal] Uma única letra maiúscula deve ser convertida para minúscula
    r = solve('A')
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c6_r1():
    # [R1/normal] Palavra toda em minúsculas deve ficar toda em maiúsculas
    r = solve('hello')
    assert type(r).__name__ == 'str'
    assert r == 'HELLO'


def test_c7_r1():
    # [R1/normal] Palavra toda em maiúsculas deve ficar toda em minúsculas
    r = solve('WORLD')
    assert type(r).__name__ == 'str'
    assert r == 'world'


def test_c8_r1():
    # [R1/normal] Caixa mista alternada: cada letra inverte individualmente
    r = solve('aBcD')
    assert type(r).__name__ == 'str'
    assert r == 'AbCd'


def test_c9_r1():
    # [R1/normal] Espaços e pontuação são mantidos; letras invertem caixa
    r = solve('Hi there!')
    assert type(r).__name__ == 'str'
    assert r == 'hI THERE!'


def test_c10_r1():
    # [R1/normal] Letras misturadas com dígitos: dígitos preservados, letras invertidas
    r = solve('a1B2')
    assert type(r).__name__ == 'str'
    assert r == 'A1b2'


def test_c11_r1():
    # [R1/normal] Somente símbolos e espaços (sem letras): string deve ser invertida
    r = solve('#@! ')
    assert type(r).__name__ == 'str'
    assert r == ' !@#'


def test_c12_r1():
    # [R1/normal] Letras acentuadas minúsculas: caixa deve ser invertida para maiúscula
    r = solve('é')
    assert type(r).__name__ == 'str'
    assert r == 'É'


def test_c13_r1():
    # [R1/fronteira] String vazia: não há letras, deve ser invertida (resultado vazio)
    r = solve('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c14_r1():
    # [R1/fronteira] Um único dígito: sem letras, inversão trivial mantém o caractere
    r = solve('7')
    assert type(r).__name__ == 'str'
    assert r == '7'


def test_c15_r1():
    # [R1/fronteira] Um único símbolo sem letras: inversão mantém o caractere
    r = solve('#')
    assert type(r).__name__ == 'str'
    assert r == '#'


def test_c16_r1():
    # [R1/fronteira] Uma letra cercada por símbolos: apenas a letra troca de caixa
    r = solve('#q#')
    assert type(r).__name__ == 'str'
    assert r == '#Q#'


def test_c17_r1():
    # [R1/fronteira] Limite entre sem-letra e com-letra: string com apenas um espaço deve ser invertida trivialmente
    r = solve(' ')
    assert type(r).__name__ == 'str'
    assert r == ' '


def test_c18_r1():
    # [R1/fronteira] Letra no fim da string: apenas a última letra inverte caixa
    r = solve('123a')
    assert type(r).__name__ == 'str'
    assert r == '123A'


def test_c19_r1():
    # [R1/fronteira] Letra no início da string: apenas a primeira letra inverte caixa
    r = solve('a123')
    assert type(r).__name__ == 'str'
    assert r == 'A123'
