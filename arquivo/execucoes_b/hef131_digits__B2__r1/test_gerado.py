"""Testes gerados pela condição B2 (agente v2) para hef131_digits."""

import math

import pytest

from alvo import digits


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: um único dígito ímpar retorna ele mesmo
    assert digits(1) == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: todos os dígitos pares retornam 0
    assert digits(4) == 0


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: produto dos ímpares de 235 é 3*5=15
    assert digits(235) == 15


def test_c4_r1():
    # [R1/normal] Dígito ímpar 3 isolado
    assert digits(3) == 3


def test_c5_r1():
    # [R1/normal] Dígito par 2 isolado retorna 0
    assert digits(2) == 0


def test_c6_r1():
    # [R1/normal] Dígito par 8 isolado retorna 0
    assert digits(8) == 0


def test_c7_r1():
    # [R1/normal] Dígito ímpar 9 isolado
    assert digits(9) == 9


def test_c8_r1():
    # [R1/normal] Todos os dígitos ímpares: 1357 -> 1*3*5*7=105
    assert digits(1357) == 105


def test_c9_r1():
    # [R1/normal] Mistura de pares e ímpares: 2468 contém só pares -> 0
    assert digits(2468) == 0


def test_c10_r1():
    # [R1/normal] Par no início, ímpares depois: 246 -> 0 (6 par)
    assert digits(246) == 0


def test_c11_r1():
    # [R1/normal] Pares ignorados, ímpares multiplicados: 1234 -> 1*3=3
    assert digits(1234) == 3


def test_c12_r1():
    # [R1/normal] Dois ímpares com pares intercalados: 9182 -> 9*1=9
    assert digits(9182) == 9


def test_c13_r1():
    # [R1/normal] Zero intermediário em número com ímpares: 103 -> 1*3=3
    assert digits(103) == 3


def test_c14_r1():
    # [R1/normal] Número com 0 e ímpar: 10 -> 1 (0 é par, é ignorado)
    assert digits(10) == 1


def test_c15_r1():
    # [R1/normal] Somente 0 é par e não há ímpar: 0 -> 0
    assert digits(0) == 0


def test_c16_r1():
    # [R1/normal] Ímpares repetidos: 1111 -> 1
    assert digits(1111) == 1


def test_c17_r1():
    # [R1/normal] Ímpares repetidos: 999 -> 729
    assert digits(999) == 729


def test_c18_r1():
    # [R1/normal] Número grande com ímpares e pares: 13579 -> 945
    assert digits(13579) == 945


def test_c19_r1():
    # [R1/normal] Número grande somente pares: 2468024 -> 0
    assert digits(2468024) == 0


def test_c20_r1():
    # [R1/normal] Número grande com um único ímpar no meio: 2480 -> 0; 24801 -> 1
    assert digits(24801) == 1


def test_c21_r1():
    # [R1/fronteira] Limite inferior do domínio: menor inteiro positivo 1 (ímpar)
    assert digits(1) == 1


def test_c22_r1():
    # [R1/fronteira] Logo acima do limite inferior: 2 (par) retorna 0
    assert digits(2) == 0


def test_c23_r1():
    # [R1/fronteira] Transição de um para dois dígitos: 10 -> 1
    assert digits(10) == 1


def test_c24_r1():
    # [R1/fronteira] Transição de dois para três dígitos com ímpar: 100 -> 1
    assert digits(100) == 1


def test_c25_r1():
    # [R1/invalida] Entrada negativa: as regras só definem inteiros positivos; nenhuma exceção é especificada
    with pytest.raises(ValueError):
        digits(-1)
