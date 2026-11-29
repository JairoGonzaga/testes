"""Testes gerados pela condição B2 (agente v2) para hef072_will_it_fly."""

import math

import pytest

from alvo import will_it_fly


def test_c1_r1():
    # [R1/normal] lista desbalanceada com soma menor que w: deve retornar False (não é palíndroma)
    assert will_it_fly([1, 2], 5) == False


def test_c2_r1():
    # [R1/normal] lista balanceada cuja soma excede w: deve retornar False
    assert will_it_fly([3, 2, 3], 1) == False


def test_c3_r1():
    # [R1/normal] lista balanceada com soma menor que w: deve retornar True
    assert will_it_fly([3, 2, 3], 9) == True


def test_c4_r1():
    # [R1/normal] lista com um único elemento balanceada e soma menor que w: deve retornar True
    assert will_it_fly([3], 5) == True


def test_c5_r1():
    # [R1/normal] lista vazia é palíndroma com soma 0; com w positivo deve retornar True
    assert will_it_fly([], 5) == True


def test_c6_r1():
    # [R1/normal] lista desbalanceada com soma excedendo w: deve retornar False
    assert will_it_fly([1, 2, 3], 4) == False


def test_c7_r1():
    # [R1/normal] lista desbalanceada com soma igual a w: deve retornar False (balanceamento é necessário)
    assert will_it_fly([1, 2, 1, 2], 6) == False


def test_c8_r1():
    # [R1/normal] palíndromo de quatro elementos com soma menor que w: deve retornar True
    assert will_it_fly([1, 2, 2, 1], 10) == True


def test_c9_r1():
    # [R1/normal] palíndromo de cinco elementos com soma menor que w: deve retornar True
    assert will_it_fly([5, 1, 0, 1, 5], 20) == True


def test_c10_r1():
    # [R1/normal] palíndromo com elementos zero e soma zero, w positivo: deve retornar True
    assert will_it_fly([0, 0, 0], 1) == True


def test_c11_r1():
    # [R1/normal] palíndromo com elementos negativos e soma menor que w: deve retornar True
    assert will_it_fly([-1, 2, -1], 5) == True


def test_c12_r1():
    # [R1/normal] palíndromo cuja soma é negativa e menor que w: deve retornar True
    assert will_it_fly([-3, 1, -3], 0) == True


def test_c13_r1():
    # [R1/normal] palíndromo com todos elementos iguais e soma menor que w: deve retornar True
    assert will_it_fly([7, 7, 7, 7], 100) == True


def test_c14_r1():
    # [R1/normal] palíndromo com soma muito acima de w: deve retornar False
    assert will_it_fly([10, 20, 10], 30) == False


def test_c15_r1():
    # [R1/normal] lista de um elemento cujo valor excede w: deve retornar False
    assert will_it_fly([9], 5) == False


def test_c16_r1():
    # [R1/fronteira] palíndromo com soma exatamente igual a w: deve retornar True (limite inclusivo)
    assert will_it_fly([3, 2, 3], 8) == True


def test_c17_r1():
    # [R1/fronteira] palíndromo com soma uma unidade acima de w: deve retornar False
    assert will_it_fly([3, 2, 3], 7) == False


def test_c18_r1():
    # [R1/fronteira] palíndromo com soma uma unidade abaixo de w: deve retornar True
    assert will_it_fly([3, 2, 3], 9) == True


def test_c19_r1():
    # [R1/fronteira] lista vazia com w igual a zero: soma 0 <= 0, deve retornar True
    assert will_it_fly([], 0) == True


def test_c20_r1():
    # [R1/fronteira] palíndromo de soma zero com w zero: deve retornar True
    assert will_it_fly([0, 0], 0) == True


def test_c21_r1():
    # [R1/fronteira] palíndromo de um elemento com valor igual a w: deve retornar True
    assert will_it_fly([5], 5) == True


def test_c22_r1():
    # [R1/fronteira] palíndromo de um elemento com valor uma unidade acima de w: deve retornar False
    assert will_it_fly([6], 5) == False


def test_c23_r1():
    # [R1/fronteira] lista desbalanceada com soma igual a w: deve retornar False
    assert will_it_fly([2, 1], 3) == False


def test_c24_r1():
    # [R1/invalida] q não é uma lista (tipo incorreto) pode levantar exceção; w é usado na comparação com soma
    with pytest.raises(TypeError):
        will_it_fly((1, 2, 1), 10)
