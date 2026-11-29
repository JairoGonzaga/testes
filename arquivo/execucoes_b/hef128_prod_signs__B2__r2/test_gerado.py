"""Testes gerados pela condição B2 (agente v2) para hef128_prod_signs."""

import math

import pytest

from alvo import prod_signs


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: magnitudes somadas multiplicadas pelo produto dos sinais ([1,2,2,-4]: soma das magnitudes 9, produto dos sinais -1)
    assert prod_signs([1, 2, 2, -4]) == -9


def test_c2_r1():
    # [R1/normal] Exemplo com zero na lista: produto dos sinais é 0, resultado 0
    assert prod_signs([0, 1]) == 0


def test_c3_r1():
    # [R1/normal] Lista vazia retorna None
    assert prod_signs([]) == None


def test_c4_r1():
    # [R1/normal] Único elemento positivo: magnitude 5, produto dos sinais 1
    assert prod_signs([5]) == 5


def test_c5_r1():
    # [R1/normal] Único elemento negativo: magnitude 5, produto dos sinais -1
    assert prod_signs([-5]) == -5


def test_c6_r1():
    # [R1/normal] Dois negativos: produto dos sinais positivo, soma das magnitudes 3+4=7
    assert prod_signs([-3, -4]) == 7


def test_c7_r1():
    # [R1/normal] Três negativos: produto dos sinais negativo, soma das magnitudes 1+2+3=6
    assert prod_signs([-1, -2, -3]) == -6


def test_c8_r1():
    # [R1/normal] Todos positivos: soma das magnitudes 1+2+3=6 com produto dos sinais 1
    assert prod_signs([1, 2, 3]) == 6


def test_c9_r1():
    # [R1/normal] Mistura de positivos e negativos com número ímpar de negativos: 1+2+3+4=10 vezes -1
    assert prod_signs([1, -2, 3, 4]) == -10


def test_c10_r1():
    # [R1/normal] Mistura com número par de negativos: magnitudes 1+2+3+4=10 vezes +1
    assert prod_signs([1, -2, 3, -4]) == 10


def test_c11_r1():
    # [R1/normal] Zero no meio de uma lista com negativos: resultado zero independentemente dos demais
    assert prod_signs([-7, 0, -2]) == 0


def test_c12_r1():
    # [R1/normal] Apenas zeros: produto dos sinais zero, resultado zero
    assert prod_signs([0, 0, 0]) == 0


def test_c13_r1():
    # [R1/normal] Lista com apenas um zero: resultado zero
    assert prod_signs([0]) == 0


def test_c14_r1():
    # [R1/fronteira] Magnitude mínima positiva (1): soma das magnitudes 1 com sinal positivo
    assert prod_signs([1]) == 1


def test_c15_r1():
    # [R1/fronteira] Magnitude mínima negativa (-1): soma das magnitudes 1 com sinal negativo
    assert prod_signs([-1]) == -1


def test_c16_r1():
    # [R1/fronteira] Par de sinais iguais ao limite de dois negativos com magnitudes unitárias: soma 2 com produto positivo
    assert prod_signs([-1, -1]) == 2


def test_c17_r1():
    # [R1/fronteira] Lista com um zero e um positivo: zero domina, resultado zero (lado do limite com zero)
    assert prod_signs([3, 0]) == 0


def test_c18_r1():
    # [R1/fronteira] Um negativo e um positivo: produto dos sinais -1, soma das magnitudes 2
    assert prod_signs([2, -1]) == -3


def test_c19_r1():
    # [R1/normal] Valores grandes: magnitudes 1000 e 2000 com dois negativos, soma 3000
    assert prod_signs([-1000, -2000]) == 3000


def test_c20_r1():
    # [R1/normal] Lista longa mista com cinco negativos e magnitudes 1..6: soma 21 com produto negativo
    assert prod_signs([-1, 2, -3, 4, -5, 6]) == 21


def test_c21_r1():
    # [R1/normal] Valores grandes com número ímpar de negativos: magnitudes 10**9 e 10**9 com sinal negativo
    assert prod_signs([-1000000000, 1000000000, 1000000000]) == -3000000000


def test_c22_r1():
    # [R1/invalida] Entrada None não é uma lista de inteiros; a função não define tratamento para ela, portanto a exceção esperada é TypeError
    with pytest.raises(TypeError):
        prod_signs(None)
