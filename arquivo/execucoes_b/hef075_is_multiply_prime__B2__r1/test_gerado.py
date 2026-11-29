"""Testes gerados pela condição B2 (agente v2) para hef075_is_multiply_prime."""

import math

import pytest

from alvo import is_multiply_prime


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 30 = 2*3*5 retorna True
    assert is_multiply_prime(30) == True


def test_c2_r1():
    # [R1/normal] Produto de três primos distintos 2*3*7=42 retorna True
    assert is_multiply_prime(42) == True


def test_c3_r1():
    # [R1/normal] Produto de três primos 2*2*2=8 (primos repetidos) retorna True
    assert is_multiply_prime(8) == True


def test_c4_r1():
    # [R1/normal] Produto de três primos 3*3*3=27 retorna True
    assert is_multiply_prime(27) == True


def test_c5_r1():
    # [R1/normal] Produto de três primos 2*2*3=12 retorna True
    assert is_multiply_prime(12) == True


def test_c6_r1():
    # [R1/normal] Produto de três primos 2*5*7=70 retorna True
    assert is_multiply_prime(70) == True


def test_c7_r1():
    # [R1/normal] Produto de três primos 3*3*11=99 (maior valor válido) retorna True
    assert is_multiply_prime(99) == True


def test_c8_r1():
    # [R1/normal] Primo simples 7 não é produto de três primos, retorna False
    assert is_multiply_prime(7) == False


def test_c9_r1():
    # [R1/normal] Produto de dois primos 2*3=6 retorna False
    assert is_multiply_prime(6) == False


def test_c10_r1():
    # [R1/normal] Produto de quatro primos 2*2*2*2=16 retorna False
    assert is_multiply_prime(16) == False


def test_c11_r1():
    # [R1/normal] Produto de quatro primos 2*3*5*7=210 excede o limite, mas é produto de quatro primos; avalia-se como False
    assert is_multiply_prime(210) == False


def test_c12_r1():
    # [R1/normal] Número composto 4 (2*2) não é produto de três primos, retorna False
    assert is_multiply_prime(4) == False


def test_c13_r1():
    # [R1/normal] Número composto 9 (3*3) não é produto de três primos, retorna False
    assert is_multiply_prime(9) == False


def test_c14_r1():
    # [R1/normal] Número 15 = 3*5 é produto de dois primos, retorna False
    assert is_multiply_prime(15) == False


def test_c15_r1():
    # [R1/normal] Número 49 = 7*7 é produto de dois primos, retorna False
    assert is_multiply_prime(49) == False


def test_c16_r1():
    # [R1/fronteira] Limite inferior: 1 não é produto de três primos, retorna False
    assert is_multiply_prime(1) == False


def test_c17_r1():
    # [R1/fronteira] Valor 0 fora do domínio natural, não é produto de três primos, retorna False
    assert is_multiply_prime(0) == False


def test_c18_r1():
    # [R1/fronteira] Logo abaixo do limite superior: 98 = 2*7*7 é produto de três primos, retorna True
    assert is_multiply_prime(98) == True


def test_c19_r1():
    # [R1/fronteira] Limite superior: 100 não é menor que 100, entrada fora do domínio especificado
    with pytest.raises(ValueError):
        is_multiply_prime(100)


def test_c20_r1():
    # [R1/invalida] Valor acima do limite (a < 100) deve ser rejeitado
    with pytest.raises(ValueError):
        is_multiply_prime(101)


def test_c21_r1():
    # [R1/invalida] Valor muito acima do limite (a < 100) deve ser rejeitado
    with pytest.raises(ValueError):
        is_multiply_prime(1000)


def test_c22_r1():
    # [R1/invalida] Número negativo está fora do domínio de inteiros positivos
    with pytest.raises(ValueError):
        is_multiply_prime(-30)


def test_c23_r1():
    # [R1/invalida] Tipo de entrada não numérico (string) deve ser rejeitado
    with pytest.raises(TypeError):
        is_multiply_prime('30')
