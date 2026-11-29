"""Testes gerados pela condição B2 (agente v2) para hef013_greatest_common_divisor."""

import math

import pytest

from alvo import greatest_common_divisor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: inteiros primos entre si retornam 1
    assert greatest_common_divisor(3, 5) == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: MDC de 25 e 15 é 5
    assert greatest_common_divisor(25, 15) == 5


def test_c3_r1():
    # [R1/normal] Par com um divisor comum maior que 1 e menor que os dois números
    assert greatest_common_divisor(12, 18) == 6


def test_c4_r1():
    # [R1/normal] Números iguais: o MDC é o próprio número
    assert greatest_common_divisor(7, 7) == 7


def test_c5_r1():
    # [R1/normal] Um dos números divide o outro (a maior que b)
    assert greatest_common_divisor(100, 10) == 10


def test_c6_r1():
    # [R1/normal] Um dos números divide o outro (a menor que b)
    assert greatest_common_divisor(4, 16) == 4


def test_c7_r1():
    # [R1/normal] Par de números primos distintos é primo entre si
    assert greatest_common_divisor(13, 17) == 1


def test_c8_r1():
    # [R1/normal] Números com fatores comuns múltiplos: MDC de 48 e 180
    assert greatest_common_divisor(48, 180) == 12


def test_c9_r1():
    # [R1/normal] Ordem dos argumentos não altera o resultado (ordem invertida do caso C3)
    assert greatest_common_divisor(18, 12) == 6


def test_c10_r1():
    # [R1/normal] Números grandes com MDC conhecido
    assert greatest_common_divisor(1071, 462) == 21


def test_c11_r1():
    # [R1/normal] Potências de 2 com fator comum de grau menor
    assert greatest_common_divisor(64, 48) == 16


def test_c12_r1():
    # [R1/normal] Um número é múltiplo de outro com fator comum adicional
    assert greatest_common_divisor(21, 14) == 7


def test_c13_r1():
    # [R1/normal] Valor 1 com outro inteiro: MDC é 1
    assert greatest_common_divisor(1, 999) == 1


def test_c14_r1():
    # [R1/normal] Números consecutivos são primos entre si
    assert greatest_common_divisor(35, 36) == 1


def test_c15_r1():
    # [R1/fronteira] Zero e número positivo: MDC é o número não nulo
    assert greatest_common_divisor(0, 9) == 9


def test_c16_r1():
    # [R1/fronteira] Número positivo e zero, ordem invertida
    assert greatest_common_divisor(9, 0) == 9


def test_c17_r1():
    # [R1/fronteira] Ambos os argumentos zero
    assert greatest_common_divisor(0, 0) == 0


def test_c18_r1():
    # [R1/fronteira] Menor divisor comum possível: ambos iguais a 1
    assert greatest_common_divisor(1, 1) == 1


def test_c19_r1():
    # [R1/fronteira] Valor grande com outro primo entre si
    assert greatest_common_divisor(10**18, 1) == 1


def test_c20_r1():
    # [R1/fronteira] Números grandes com MDC grande
    assert greatest_common_divisor(10**18, 10**12) == 10**12
