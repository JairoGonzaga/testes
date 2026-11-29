"""Testes gerados pela condição B (agente) para hef163_generate_integers."""

import math

import pytest

from alvo import generate_integers


def test_c1_r1():
    # [R1/normal] Intervalo crescente com dígitos pares: retorna os pares entre a e b em ordem crescente (exemplo da docstring)
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_c2_r1():
    # [R1/normal] Argumentos invertidos (a > b) produzem o mesmo resultado, em ordem crescente (exemplo da docstring)
    assert generate_integers(8, 2) == [2, 4, 6, 8]


def test_c3_r1():
    # [R1/normal] Intervalo sem nenhum dígito par retorna lista vazia (exemplo da docstring)
    assert generate_integers(10, 14) == []


def test_c4_r1():
    # [R1/fronteira] Intervalo de um único inteiro par retorna esse dígito par
    assert generate_integers(4, 4) == [4]


def test_c5_r1():
    # [R1/fronteira] Intervalo de um único inteiro ímpar retorna lista vazia
    assert generate_integers(5, 5) == []


def test_c6_r1():
    # [R1/fronteira] Limites inclusivos: a e b pares são incluídos no resultado
    assert generate_integers(2, 4) == [2, 4]


def test_c7_r1():
    # [R1/normal] Somente dígitos (0 a 9) são considerados: inteiros de dois dígitos não contam como dígitos, então o intervalo 10 a 14 não produz pares
    assert generate_integers(1, 20) == [2, 4, 6, 8]


def test_c8_r1():
    # [R1/fronteira] Intervalo que inclui o zero: 0 é par e deve ser retornado
    assert generate_integers(0, 3) == [0, 2]
