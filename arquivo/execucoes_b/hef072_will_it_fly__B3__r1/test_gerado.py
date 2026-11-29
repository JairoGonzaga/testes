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
    # [R1/normal] Lista de um único elemento (palíndroma) com soma abaixo do limite: True
    r = will_it_fly([3], 5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/fronteira] Lista palíndroma com soma exatamente igual ao limite w: deve retornar True (limite inclusivo)
    r = will_it_fly([3, 2, 3], 8)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/fronteira] Lista palíndroma com soma uma unidade acima do limite: deve retornar False
    r = will_it_fly([3, 2, 3], 7)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/fronteira] Lista de um elemento com soma igual ao limite: True
    r = will_it_fly([5], 5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/fronteira] Lista de um elemento com soma uma unidade acima do limite: False
    r = will_it_fly([5], 4)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/fronteira] Lista vazia (palíndroma, soma 0) com limite 0: soma igual ao limite, deve retornar True
    r = will_it_fly([], 0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/fronteira] Lista vazia (palíndroma, soma 0) com limite positivo: True
    r = will_it_fly([], 10)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] Lista de dois elementos iguais (palíndroma) com soma abaixo do limite: True
    r = will_it_fly([4, 4], 10)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/normal] Lista de dois elementos diferentes (não palíndroma) com soma abaixo do limite: False
    r = will_it_fly([4, 5], 10)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] Lista de quatro elementos não palíndroma, soma abaixo do limite: False
    r = will_it_fly([1, 2, 3, 4], 20)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/normal] Lista de quatro elementos palíndroma, soma abaixo do limite: True
    r = will_it_fly([1, 2, 2, 1], 10)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/normal] Lista palíndroma de comprimento ímpar com elemento central diferente: True se soma couber
    r = will_it_fly([1, 9, 1], 11)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/normal] Lista quase palíndroma (diferença só no último elemento), soma abaixo do limite: False
    r = will_it_fly([1, 2, 3, 2, 2], 100)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/normal] Lista palíndroma com zeros e soma zero, limite zero: True
    r = will_it_fly([0, 0, 0], 0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/normal] Lista palíndroma com um elemento de valor 0 e limite positivo: True
    r = will_it_fly([0], 1)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/fronteira] Lista desbalanceada com soma igual ao limite: deve retornar False (balanceamento é obrigatório)
    r = will_it_fly([1, 2], 3)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/fronteira] Lista desbalanceada com soma acima do limite: False
    r = will_it_fly([1, 2], 2)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/normal] Lista palíndroma com elementos negativos e soma abaixo do limite: True
    r = will_it_fly([-1, 2, -1], 5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/normal] Lista palíndroma de strings? Fora do domínio numérico; evitado. Lista palíndroma de inteiros grandes-pequenos com soma no limite: True
    r = will_it_fly([10, 20, 10], 40)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c23_r1():
    # [R1/fronteira] Lista palíndroma de comprimento par com soma exatamente igual ao limite: True
    r = will_it_fly([2, 3, 3, 2], 10)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c24_r1():
    # [R1/normal] Limite w negativo com lista palíndroma de soma positiva: soma acima do limite, False
    r = will_it_fly([1, 1], -1)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c25_r1():
    # [R1/invalida] Entrada q não é lista (tupla palíndroma): regra só define listas; evita-se asserção sobre o resultado
    r = will_it_fly((1, 2, 1), 10)
    assert type(r).__name__ == 'bool'
    assert r == True
