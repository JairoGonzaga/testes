"""Testes gerados pela condição B (agente) para hef027_flip_case."""

import math

import pytest

from alvo import flip_case


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: letras maiúsculas viram minúsculas e minúsculas viram maiúsculas
    assert flip_case('Hello') == 'hELLO'


def test_c2_r1():
    # [R1/normal] String somente com minúsculas deve ser convertida para maiúsculas
    assert flip_case('abc') == 'ABC'


def test_c3_r1():
    # [R1/normal] String somente com maiúsculas deve ser convertida para minúsculas
    assert flip_case('XYZ') == 'xyz'


def test_c4_r1():
    # [R1/normal] Aplicar flip_case duas vezes deve devolver a string original (inversão é involutiva)
    assert flip_case('MiXeD cAsE') == 'mIxEd CaSe'


def test_c5_r1():
    # [R1/fronteira] String vazia deve retornar string vazia
    assert flip_case('') == ''


def test_c6_r1():
    # [R1/fronteira] String com um único caractere minúsculo
    assert flip_case('a') == 'A'


def test_c7_r1():
    # [R1/fronteira] String com um único caractere maiúsculo
    assert flip_case('A') == 'a'


def test_c8_r1():
    # [R1/normal] Caracteres que não são letras (dígitos, espaços, pontuação) devem permanecer inalterados
    assert flip_case('123 !?') == '123 !?'


def test_c9_r1():
    # [R1/normal] Mistura de letras e não-letras: apenas as letras são invertidas
    assert flip_case('a1B2c3') == 'A1b2C3'
