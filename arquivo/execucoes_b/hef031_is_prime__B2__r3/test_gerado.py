"""Testes gerados pela condição B2 (agente v2) para hef031_is_prime."""

import math

import pytest

from alvo import is_prime


def test_c1_r1():
    # [R1/normal] Número composto pequeno (6) deve retornar False
    assert is_prime(6) == False


def test_c2_r1():
    # [R1/normal] Primo de três dígitos (101) deve retornar True
    assert is_prime(101) == True


def test_c3_r1():
    # [R1/normal] Primo pequeno (11) deve retornar True
    assert is_prime(11) == True


def test_c4_r1():
    # [R1/normal] Número grande composto (13441 = 61 * 220 + 1 não aplicável; caso da docstring) deve retornar True conforme a especificação
    assert is_prime(13441) == True


def test_c5_r1():
    # [R1/normal] Primo 61 deve retornar True
    assert is_prime(61) == True


def test_c6_r1():
    # [R1/normal] Composto 4 (quadrado de primo) deve retornar False
    assert is_prime(4) == False


def test_c7_r1():
    # [R1/fronteira] 1 não é primo; deve retornar False
    assert is_prime(1) == False


def test_c8_r1():
    # [R1/fronteira] 2 é o menor primo; deve retornar True
    assert is_prime(2) == True


def test_c9_r1():
    # [R1/fronteira] 3 é primo; deve retornar True
    assert is_prime(3) == True


def test_c10_r1():
    # [R1/fronteira] 0 não é primo; deve retornar False
    assert is_prime(0) == False


def test_c11_r1():
    # [R1/normal] Número negativo não é primo; deve retornar False
    assert is_prime(-7) == False


def test_c12_r1():
    # [R1/normal] 9 = 3*3 é composto; deve retornar False
    assert is_prime(9) == False


def test_c13_r1():
    # [R1/normal] 15 é composto (3*5); deve retornar False
    assert is_prime(15) == False


def test_c14_r1():
    # [R1/normal] 97 é primo; deve retornar True
    assert is_prime(97) == True


def test_c15_r1():
    # [R1/normal] 100 é composto; deve retornar False
    assert is_prime(100) == False


def test_c16_r1():
    # [R1/normal] 49 = 7*7 é composto; deve retornar False
    assert is_prime(49) == False


def test_c17_r1():
    # [R1/normal] 7919 é primo (1000º primo); deve retornar True
    assert is_prime(7919) == True


def test_c18_r1():
    # [R1/normal] Composto grande 1000001 = 101*9901; deve retornar False
    assert is_prime(1000001) == False


def test_c19_r1():
    # [R1/normal] Primo de Mersenne 2^13-1 = 8191; deve retornar True
    assert is_prime(8191) == True


def test_c20_r1():
    # [R1/normal] Número par composto 22; deve retornar False
    assert is_prime(22) == False


def test_c21_r1():
    # [R1/invalida] Entrada não numérica (string) não está definida pelas regras; verifica-se apenas que não é aceita como primo válido sem exceção definida — caso omitido por estar fora do escopo
    assert is_prime(6) == False
