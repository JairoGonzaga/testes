"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef064_vowels_count."""

import math

import pytest

from alvo import vowels_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: palavra com vogais no meio, 'y' no fim não conta como vogal de meio
    r = vowels_count('abcde')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: maiúsculas e 'Y' final contam como vogal
    r = vowels_count('ACEDY')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c3_r1():
    # [R1/normal] Palavra com todas as cinco vogais minúsculas
    r = vowels_count('aeiou')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c4_r1():
    # [R1/normal] Palavra com todas as cinco vogais maiúsculas
    r = vowels_count('AEIOU')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c5_r1():
    # [R1/normal] Palavra sem nenhuma vogal nem 'y'
    r = vowels_count('bcd')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/normal] Palavra com 'y' no meio (não é final), que não deve ser contada
    r = vowels_count('bydo')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c7_r1():
    # [R1/normal] Palavra terminando em 'y' minúsculo, que deve ser contada
    r = vowels_count('happy')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c8_r1():
    # [R1/normal] Palavra terminando em 'Y' maiúsculo, que deve ser contada
    r = vowels_count('HAPPY')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c9_r1():
    # [R1/normal] Palavra com 'y' final e também 'y' no meio
    r = vowels_count('yoyo')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c10_r1():
    # [R1/normal] Palavra com vogais repetidas em sequência
    r = vowels_count('aaa')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c11_r1():
    # [R1/normal] Palavra com mistura de maiúsculas e minúsculas
    r = vowels_count('AbEcI')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c12_r1():
    # [R1/normal] Caractere único vogal
    r = vowels_count('a')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/normal] Caractere único 'y': é o último caractere, deve contar
    r = vowels_count('y')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c14_r1():
    # [R1/normal] Caractere único consoante
    r = vowels_count('z')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/fronteira] String vazia: nenhuma vogal, resultado zero
    r = vowels_count('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] Vogal no início seguida de consoantes
    r = vowels_count('ab')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c17_r1():
    # [R1/fronteira] Vogal no final da palavra, lado 'y' não é o último caractere
    r = vowels_count('ay')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c18_r1():
    # [R1/fronteira] 'y' precedido de vogal ao final: conta somente o 'y' final
    r = vowels_count('ayy')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c19_r1():
    # [R1/fronteira] Palavra com 'y' final logo após consoante, com vogal antes
    r = vowels_count('aby')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c20_r1():
    # [R1/normal] Palavra longa com vogais e 'y' final misturados
    r = vowels_count('quickly')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c21_r1():
    # [R1/invalida] Entrada com dígitos e espaço, sem vogais contáveis além de 'a' e 'e'
    r = vowels_count('a1 e2')
    assert type(r).__name__ == 'int'
    assert r == 2
