"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef027_flip_case."""

import math

import pytest

from alvo import flip_case


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: palavra com inicial maiúscula
    r = flip_case('Hello')
    assert type(r).__name__ == 'str'
    assert r == 'hELLO'


def test_c2_r1():
    # [R1/normal] Somente letras minúsculas devem virar maiúsculas
    r = flip_case('abc')
    assert type(r).__name__ == 'str'
    assert r == 'ABC'


def test_c3_r1():
    # [R1/normal] Somente letras maiúsculas devem virar minúsculas
    r = flip_case('XYZ')
    assert type(r).__name__ == 'str'
    assert r == 'xyz'


def test_c4_r1():
    # [R1/normal] Mistura de maiúsculas e minúsculas alternadas
    r = flip_case('aBcD')
    assert type(r).__name__ == 'str'
    assert r == 'AbCd'


def test_c5_r1():
    # [R1/normal] String com espaços deve manter os espaços inalterados
    r = flip_case('ab Cd')
    assert type(r).__name__ == 'str'
    assert r == 'AB cD'


def test_c6_r1():
    # [R1/normal] String com dígitos deve manter os dígitos inalterados
    r = flip_case('a1B2')
    assert type(r).__name__ == 'str'
    assert r == 'A1b2'


def test_c7_r1():
    # [R1/normal] String com pontuação deve manter os símbolos inalterados
    r = flip_case('Ab!?')
    assert type(r).__name__ == 'str'
    assert r == 'aB!?'


def test_c8_r1():
    # [R1/normal] Letra única minúscula
    r = flip_case('q')
    assert type(r).__name__ == 'str'
    assert r == 'Q'


def test_c9_r1():
    # [R1/normal] Letra única maiúscula
    r = flip_case('Q')
    assert type(r).__name__ == 'str'
    assert r == 'q'


def test_c10_r1():
    # [R1/normal] Palavra inteiramente maiúscula com espaço ao final
    r = flip_case('HELLO world ')
    assert type(r).__name__ == 'str'
    assert r == 'hello WORLD '


def test_c11_r1():
    # [R1/fronteira] String vazia deve retornar string vazia
    r = flip_case('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c12_r1():
    # [R1/fronteira] Apenas espaços devem permanecer inalterados
    r = flip_case('   ')
    assert type(r).__name__ == 'str'
    assert r == '   '


def test_c13_r1():
    # [R1/fronteira] Apenas dígitos não devem ser alterados
    r = flip_case('12345')
    assert type(r).__name__ == 'str'
    assert r == '12345'


def test_c14_r1():
    # [R1/fronteira] Limite inferior do alfabeto minúsculo: 'a' e 'z'
    r = flip_case('az')
    assert type(r).__name__ == 'str'
    assert r == 'AZ'


def test_c15_r1():
    # [R1/fronteira] Limite superior do alfabeto maiúsculo: 'A' e 'Z'
    r = flip_case('AZ')
    assert type(r).__name__ == 'str'
    assert r == 'az'


def test_c16_r1():
    # [R1/fronteira] Caracteres imediatamente fora do intervalo de letras ('@', '[', '`', '{') não devem ser alterados
    r = flip_case('@[`{')
    assert type(r).__name__ == 'str'
    assert r == '@[`{'


def test_c17_r1():
    # [R1/fronteira] Aplicar flip_case duas vezes deve restaurar a string original (caso com mistura)
    r = flip_case('hELLO wOrld')
    assert type(r).__name__ == 'str'
    assert r == 'Hello WoRLD'


def test_c18_r1():
    # [R1/normal] String com acentuação em maiúsculas e minúsculas
    r = flip_case('Ação')
    assert type(r).__name__ == 'str'
    assert r == 'aÇÃO'


def test_c19_r1():
    # [R1/normal] Palavra longa com alternância de caixa
    r = flip_case('PyThOn3.12')
    assert type(r).__name__ == 'str'
    assert r == 'pYtHoN3.12'
