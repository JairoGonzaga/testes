"""Testes gerados pela condição B (agente) para hef151_double_the_difference."""

import math

import pytest

from alvo import double_the_difference


def test_c1_r1():
    # [R1/normal] Soma dos quadrados dos ímpares, ignorando pares (zero incluído como par)
    assert double_the_difference([1, 3, 2, 0]) == 10


def test_c2_r1():
    # [R1/normal] Lista somente com negativos e zero resulta em 0
    assert double_the_difference([-1, -2, 0]) == 0


def test_c3_r1():
    # [R1/normal] Negativos são ignorados mesmo sendo ímpares; apenas o positivo ímpar conta
    assert double_the_difference([9, -2]) == 81


def test_c4_r1():
    # [R1/normal] Lista com apenas zero resulta em 0
    assert double_the_difference([0]) == 0


def test_c5_r1():
    # [R1/fronteira] Lista vazia deve retornar 0
    assert double_the_difference([]) == 0


def test_c6_r1():
    # [R1/fronteira] Um único ímpar positivo (1) retorna seu quadrado
    assert double_the_difference([1]) == 1


def test_c7_r1():
    # [R1/fronteira] Um único par positivo (2) não contribui, retorna 0
    assert double_the_difference([2]) == 0


def test_c8_r1():
    # [R1/fronteira] Um único negativo ímpar (-1) é ignorado, retorna 0
    assert double_the_difference([-1]) == 0


def test_c9_r1():
    # [R1/normal] Todos os elementos são ímpares positivos, soma dos quadrados de todos
    assert double_the_difference([1, 3, 5, 7]) == 84


def test_c10_r1():
    # [R1/normal] Ímpar positivo grande, verifica o quadrado sem limitação de valor
    assert double_the_difference([99]) == 9801


def test_c11_r1():
    # [R1/normal] Mistura de positivos e negativos ímpares e pares; apenas positivos ímpares somam
    assert double_the_difference([-3, 5, -4, 7, 0, -1, 2]) == 74


def test_c12_r1():
    # [R1/normal] Números não inteiros (floats) são ignorados
    assert double_the_difference([1.5, 3.0, 5]) == 25


def test_c13_r1():
    # [R1/normal] Floats com valor inteiro ímpar, como 3.0, são ignorados por não serem inteiros
    assert double_the_difference([3.0]) == 0
