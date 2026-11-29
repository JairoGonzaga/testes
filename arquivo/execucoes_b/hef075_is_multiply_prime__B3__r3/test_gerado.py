"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef075_is_multiply_prime."""

import math

import pytest

from alvo import is_multiply_prime


def test_c1_r1():
    # [R1/normal] Produto de 3 primos distintos (30 = 2*3*5) deve retornar True
    r = is_multiply_prime(30)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] Produto de 3 primos iguais (8 = 2*2*2) deve retornar True
    r = is_multiply_prime(8)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Produto de 3 primos com repetição (12 = 2*2*3) deve retornar True
    r = is_multiply_prime(12)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] Produto de 3 primos (18 = 2*3*3) deve retornar True
    r = is_multiply_prime(18)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] Produto de 3 primos (42 = 2*3*7) deve retornar True
    r = is_multiply_prime(42)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] Produto de 3 primos (63 = 3*3*7) deve retornar True
    r = is_multiply_prime(63)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/normal] Produto de 3 primos (99 = 3*3*11) deve retornar True
    r = is_multiply_prime(99)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] Produto de 2 primos (6 = 2*3) deve retornar False
    r = is_multiply_prime(6)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/normal] Número primo (7) deve retornar False
    r = is_multiply_prime(7)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/normal] Produto de 4 primos (16 = 2*2*2*2) deve retornar False
    r = is_multiply_prime(16)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/normal] Produto de 4 primos (60 = 2*2*3*5) deve retornar False
    r = is_multiply_prime(60)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] Produto de 3 primos com multiplicidade 4 (24 = 2*2*2*3) deve retornar False
    r = is_multiply_prime(24)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] Número composto com fator não primo (10 = 2*5) deve retornar False
    r = is_multiply_prime(10)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/normal] Número com fator não primo e 3 fatores (20 = 2*2*5) deve retornar True
    r = is_multiply_prime(20)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/fronteira] Limite superior válido próximo a 100 (98 = 2*7*7) deve retornar True
    r = is_multiply_prime(98)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/fronteira] Valor 100, no limite excluído pela regra (a < 100), deve ser tratado como entrada inválida
    r = is_multiply_prime(100)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/fronteira] Valor 1 (produto vazio, sem primos) deve retornar False
    r = is_multiply_prime(1)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/fronteira] Valor 0 na fronteira inferior, sem decomposição em primos
    r = is_multiply_prime(0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/invalida] Valor negativo (-30) fora do domínio natural do problema
    r = is_multiply_prime(-30)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/invalida] Valor acima do limite (150) que a regra exclui (a < 100)
    r = is_multiply_prime(150)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c23_r1():
    # [R1/normal] Primo 2 isolado deve retornar False
    r = is_multiply_prime(2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c24_r1():
    # [R1/normal] Quadrado de primo (49 = 7*7) deve retornar False
    r = is_multiply_prime(49)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c25_r1():
    # [R1/normal] Produto de 3 primos maiores (77 = 7*11) com apenas 2 fatores deve retornar False
    r = is_multiply_prime(77)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c26_r1():
    # [R1/normal] Produto de 3 primos (45 = 3*3*5) deve retornar True
    r = is_multiply_prime(45)
    assert type(r).__name__ == 'bool'
    assert r == True
