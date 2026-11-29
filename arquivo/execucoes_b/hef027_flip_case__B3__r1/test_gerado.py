"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef027_flip_case."""

import math

import pytest

from alvo import flip_case


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: mistura de maiúsculas e minúsculas
    r = flip_case('Hello')
    assert type(r).__name__ == 'str'
    assert r == 'hELLO'


def test_c2_r1():
    # [R1/normal] String inteiramente minúscula vira maiúscula
    r = flip_case('abc')
    assert type(r).__name__ == 'str'
    assert r == 'ABC'


def test_c3_r1():
    # [R1/normal] String inteiramente maiúscula vira minúscula
    r = flip_case('XYZ')
    assert type(r).__name__ == 'str'
    assert r == 'xyz'


def test_c4_r1():
    # [R1/normal] Alternância de caixa em string curta
    r = flip_case('aBcDe')
    assert type(r).__name__ == 'str'
    assert r == 'AbCdE'


def test_c5_r1():
    # [R1/normal] Palavra com caixa inicial maiúscula seguida de minúsculas
    r = flip_case('Python')
    assert type(r).__name__ == 'str'
    assert r == 'pYTHON'


def test_c6_r1():
    # [R1/normal] String com espaços entre palavras
    r = flip_case('Ola Mundo')
    assert type(r).__name__ == 'str'
    assert r == 'oLA mUNDO'


def test_c7_r1():
    # [R1/normal] Caracteres não alfabéticos devem permanecer inalterados
    r = flip_case('a1B2c3!')
    assert type(r).__name__ == 'str'
    assert r == 'A1b2C3!'


def test_c8_r1():
    # [R1/normal] Somente dígitos e símbolos (sem letras) não sofrem alteração
    r = flip_case('123-456')
    assert type(r).__name__ == 'str'
    assert r == '123-456'


def test_c9_r1():
    # [R1/normal] Letra acentuada minúscula é convertida para maiúscula
    r = flip_case('é')
    assert type(r).__name__ == 'str'
    assert r == 'É'


def test_c10_r1():
    # [R1/normal] Letra acentuada maiúscula é convertida para minúscula
    r = flip_case('É')
    assert type(r).__name__ == 'str'
    assert r == 'é'


def test_c11_r1():
    # [R1/normal] Aplicar a função duas vezes deve retornar a string original (idempotência de inversão)
    r = flip_case('HeLLo wOrld')
    assert type(r).__name__ == 'str'
    assert r == 'hEllO WoRLD'


def test_c12_r1():
    # [R1/normal] Espaços no início e no fim são preservados
    r = flip_case(' aB ')
    assert type(r).__name__ == 'str'
    assert r == ' Ab '


def test_c13_r1():
    # [R1/fronteira] String vazia retorna string vazia
    r = flip_case('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c14_r1():
    # [R1/fronteira] Um único caractere minúsculo
    r = flip_case('a')
    assert type(r).__name__ == 'str'
    assert r == 'A'


def test_c15_r1():
    # [R1/fronteira] Um único caractere maiúsculo
    r = flip_case('Z')
    assert type(r).__name__ == 'str'
    assert r == 'z'


def test_c16_r1():
    # [R1/fronteira] Um único caractere não alfabético
    r = flip_case('5')
    assert type(r).__name__ == 'str'
    assert r == '5'


def test_c17_r1():
    # [R1/fronteira] Caractere limite logo abaixo de 'a' (fronteira da faixa minúscula)
    r = flip_case('`')
    assert type(r).__name__ == 'str'
    assert r == '`'


def test_c18_r1():
    # [R1/fronteira] Caractere limite logo acima de 'z' (fronteira da faixa minúscula)
    r = flip_case('{')
    assert type(r).__name__ == 'str'
    assert r == '{'


def test_c19_r1():
    # [R1/fronteira] Caractere limite logo abaixo de 'A' (fronteira da faixa maiúscula)
    r = flip_case('@')
    assert type(r).__name__ == 'str'
    assert r == '@'


def test_c20_r1():
    # [R1/fronteira] Caractere limite logo acima de 'Z' (fronteira da faixa maiúscula)
    r = flip_case('[')
    assert type(r).__name__ == 'str'
    assert r == '['


def test_c21_r1():
    # [R1/fronteira] Primeiro e último caracteres do alfabeto minúsculo
    r = flip_case('az')
    assert type(r).__name__ == 'str'
    assert r == 'AZ'


def test_c22_r1():
    # [R1/fronteira] Primeiro e último caracteres do alfabeto maiúsculo
    r = flip_case('AZ')
    assert type(r).__name__ == 'str'
    assert r == 'az'
