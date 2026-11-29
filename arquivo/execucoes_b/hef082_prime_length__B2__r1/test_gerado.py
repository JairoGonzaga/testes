"""Testes gerados pela condição B2 (agente v2) para hef082_prime_length."""

import math

import pytest

from alvo import prime_length


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'Hello' tem 5 caracteres (primo), retorna True
    assert prime_length('Hello') == True


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'abcdcba' tem 7 caracteres (primo), retorna True
    assert prime_length('abcdcba') == True


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'kittens' tem 7 caracteres (primo), retorna True
    assert prime_length('kittens') == True


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'orange' tem 6 caracteres (composto), retorna False
    assert prime_length('orange') == False


def test_c5_r1():
    # [R1/fronteira] Comprimento 0 não é número primo, retorna False
    assert prime_length('') == False


def test_c6_r1():
    # [R1/fronteira] Comprimento 1 não é número primo, retorna False
    assert prime_length('a') == False


def test_c7_r1():
    # [R1/fronteira] Comprimento 2 é o menor primo, retorna True
    assert prime_length('ab') == True


def test_c8_r1():
    # [R1/fronteira] Comprimento 3 é primo, retorna True
    assert prime_length('abc') == True


def test_c9_r1():
    # [R1/fronteira] Comprimento 4 é composto (2*2), retorna False
    assert prime_length('abcd') == False


def test_c10_r1():
    # [R1/fronteira] Comprimento 5 é primo, retorna True
    assert prime_length('abcde') == True


def test_c11_r1():
    # [R1/normal] Comprimento 6 é composto (2*3), retorna False
    assert prime_length('abcdef') == False


def test_c12_r1():
    # [R1/normal] Comprimento 8 é composto (2*4), retorna False
    assert prime_length('abcdefgh') == False


def test_c13_r1():
    # [R1/normal] Comprimento 9 é composto (3*3), retorna False
    assert prime_length('abcdefghi') == False


def test_c14_r1():
    # [R1/normal] Comprimento 11 é primo, retorna True
    assert prime_length('abcdefghijk') == True


def test_c15_r1():
    # [R1/normal] Comprimento 13 é primo, retorna True
    assert prime_length('abcdefghijklm') == True


def test_c16_r1():
    # [R1/normal] Comprimento 15 é composto (3*5), retorna False
    assert prime_length('abcdefghijklmno') == False


def test_c17_r1():
    # [R1/normal] Comprimento 97 é primo, retorna True
    assert prime_length('a' * 97) == True


def test_c18_r1():
    # [R1/normal] Comprimento 100 é composto, retorna False
    assert prime_length('a' * 100) == False


def test_c19_r1():
    # [R1/normal] String com espaços: 'a b c' tem 5 caracteres (primo), retorna True
    assert prime_length('a b c') == True


def test_c20_r1():
    # [R1/normal] String com caracteres especiais: 'a!b@c' tem 5 caracteres (primo), retorna True
    assert prime_length('a!b@c') == True


def test_c21_r1():
    # [R1/normal] String com caracteres especiais: 'a!b@cd' tem 6 caracteres (composto), retorna False
    assert prime_length('a!b@cd') == False


def test_c22_r1():
    # [R1/invalida] Entrada None não é string; comportamento de erro esperado por ser tipo inválido
    with pytest.raises(TypeError):
        prime_length(None)


def test_c23_r1():
    # [R1/invalida] Entrada inteira não é string; comportamento de erro esperado por ser tipo inválido
    with pytest.raises(TypeError):
        prime_length(5)
