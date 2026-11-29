"""Testes gerados pela condição B2 (agente v2) para hef075_is_multiply_prime."""

import math

import pytest

from alvo import is_multiply_prime


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 30 = 2*3*5 retorna True
    assert is_multiply_prime(30) == True


def test_c2_r1():
    # [R1/normal] 42 = 2*3*7 produto de 3 primos distintos retorna True
    assert is_multiply_prime(42) == True


def test_c3_r1():
    # [R1/normal] 60 = 2*2*3*5 tem 4 fatores primos (com repetição), retorna False
    assert is_multiply_prime(60) == False


def test_c4_r1():
    # [R1/normal] 8 = 2*2*2 é produto de 3 primos com repetição, retorna True
    assert is_multiply_prime(8) == True


def test_c5_r1():
    # [R1/normal] 27 = 3*3*3 é produto de 3 primos com repetição, retorna True
    assert is_multiply_prime(27) == True


def test_c6_r1():
    # [R1/normal] 12 = 2*2*3 retorna True
    assert is_multiply_prime(12) == True


def test_c7_r1():
    # [R1/normal] 18 = 2*3*3 retorna True
    assert is_multiply_prime(18) == True


def test_c8_r1():
    # [R1/normal] 66 = 2*3*11 retorna True
    assert is_multiply_prime(66) == True


def test_c9_r1():
    # [R1/normal] 70 = 2*5*7 retorna True
    assert is_multiply_prime(70) == True


def test_c10_r1():
    # [R1/normal] 90 = 2*3*3*5 possui 4 fatores primos, retorna False
    assert is_multiply_prime(90) == False


def test_c11_r1():
    # [R1/normal] 7 é primo (1 fator), retorna False
    assert is_multiply_prime(7) == False


def test_c12_r1():
    # [R1/normal] 6 = 2*3 possui apenas 2 fatores primos, retorna False
    assert is_multiply_prime(6) == False


def test_c13_r1():
    # [R1/normal] 15 = 3*5 possui apenas 2 fatores primos, retorna False
    assert is_multiply_prime(15) == False


def test_c14_r1():
    # [R1/normal] 16 = 2*2*2*2 possui 4 fatores primos, retorna False
    assert is_multiply_prime(16) == False


def test_c15_r1():
    # [R1/normal] 84 = 2*2*3*7 possui 4 fatores primos, retorna False
    assert is_multiply_prime(84) == False


def test_c16_r1():
    # [R1/fronteira] Menor produto possível de 3 primos: 2*2*2 = 8, retorna True
    assert is_multiply_prime(8) == True


def test_c17_r1():
    # [R1/fronteira] Logo abaixo do menor produto de 3 primos: 7 (primo) retorna False
    assert is_multiply_prime(7) == False


def test_c18_r1():
    # [R1/fronteira] Maior valor válido próximo ao limite: 99 = 3*3*11 retorna True
    assert is_multiply_prime(99) == True


def test_c19_r1():
    # [R1/fronteira] Maior valor abaixo de 100 com 3 primos: 98 = 2*7*7 retorna True
    assert is_multiply_prime(98) == True


def test_c20_r1():
    # [R1/fronteira] Valor 100 no limite (não é menor que 100) = 2*2*5*5, 4 fatores; retorna False
    assert is_multiply_prime(100) == False


def test_c21_r1():
    # [R1/fronteira] Valor 1 (sem fatores primos) retorna False
    assert is_multiply_prime(1) == False


def test_c22_r1():
    # [R1/normal] Número primo grande abaixo de 100: 97 retorna False
    assert is_multiply_prime(97) == False


def test_c23_r1():
    # [R1/normal] Potência de primo 2^4 (4 fatores) retorna False; já coberto por 16. Caso adicional: 2*2*2*3 = 24 retorna True
    assert is_multiply_prime(24) == True


def test_c24_r1():
    # [R1/normal] 45 = 3*3*5 retorna True
    assert is_multiply_prime(45) == True
