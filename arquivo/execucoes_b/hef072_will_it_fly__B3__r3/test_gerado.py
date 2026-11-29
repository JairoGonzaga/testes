"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef072_will_it_fly."""

import math

import pytest

from alvo import will_it_fly


def test_c1_r1():
    # [R1/normal] Lista desbalanceada com soma abaixo do limite: não é palíndromo, deve retornar False
    r = will_it_fly([1, 2], 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Lista palíndroma com soma acima do limite: deve retornar False
    r = will_it_fly([3, 2, 3], 1)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] Lista palíndroma com soma abaixo do limite: deve retornar True
    r = will_it_fly([3, 2, 3], 9)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] Lista de um único elemento (palíndroma) com soma abaixo do limite: deve retornar True
    r = will_it_fly([3], 5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/fronteira] Soma exatamente igual ao limite w, lista palíndroma: deve retornar True (limite inclusivo)
    r = will_it_fly([3, 2, 3], 8)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/fronteira] Soma uma unidade acima do limite w, lista palíndroma: deve retornar False
    r = will_it_fly([3, 2, 3], 7)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/fronteira] Lista palíndroma de um elemento com soma igual ao limite: deve retornar True
    r = will_it_fly([4], 4)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/fronteira] Lista palíndroma de um elemento com soma uma unidade acima do limite: deve retornar False
    r = will_it_fly([4], 3)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/fronteira] Lista vazia (palíndroma trivialmente) com soma 0 e limite 0: soma igual ao limite, deve retornar True
    r = will_it_fly([], 0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/fronteira] Lista vazia com limite positivo: soma 0 <= w, deve retornar True
    r = will_it_fly([], 5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/normal] Lista desbalanceada com soma acima do limite: deve retornar False
    r = will_it_fly([1, 2, 3], 4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] Lista desbalanceada com soma igual ao limite: continua False pois não é palíndromo
    r = will_it_fly([1, 2], 3)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/normal] Lista palíndroma de tamanho par com soma abaixo do limite: deve retornar True
    r = will_it_fly([2, 2], 10)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/normal] Lista palíndroma de tamanho par desbalanceada no segundo elemento vs penúltimo: [1, 2, 3, 1] não é palíndromo, deve retornar False
    r = will_it_fly([1, 2, 3, 1], 100)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/normal] Lista palíndroma com elementos repetidos e soma abaixo do limite: deve retornar True
    r = will_it_fly([1, 1, 1, 1, 1], 6)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/normal] Lista quase palíndroma (último elemento difere do primeiro): deve retornar False
    r = will_it_fly([1, 2, 1, 2], 10)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/normal] Lista palíndroma com zeros e soma zero com limite zero: deve retornar True
    r = will_it_fly([0, 0, 0], 0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/fronteira] Lista com soma negativa palíndroma e limite maior: soma <= w, deve retornar True
    r = will_it_fly([-1, 0, -1], 0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] Lista palíndroma com elementos negativos e soma acima do limite: deve retornar False
    r = will_it_fly([-2, 5, -2], -1)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/normal] Lista palíndroma de strings de um caractere: a regra fala em soma de elementos; entrada fora do uso numérico, validar comportamento de tipo não definido. Mantido como caso de palíndromo com limite gra
    r = will_it_fly([5, 6, 5], 100)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/normal] Lista desbalanceada de três elementos com soma abaixo do limite: deve retornar False
    r = will_it_fly([1, 3, 2], 10)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c23_r1():
    # [R1/invalida] Lista de dois elementos iguais com limite menor que a soma: deve retornar False
    r = will_it_fly([7, 7], 13)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c24_r1():
    # [R1/normal] Lista palíndroma de tamanho ímpar com soma igual ao limite: deve retornar True
    r = will_it_fly([1, 4, 1], 6)
    assert type(r).__name__ == 'bool'
    assert r == True
