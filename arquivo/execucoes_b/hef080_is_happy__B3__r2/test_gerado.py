"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef080_is_happy."""

import math

import pytest

from alvo import is_happy


def test_c1_r1():
    # [R1/normal] string vazia tem comprimento < 3, logo não é feliz
    r = is_happy('')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] uma única letra, comprimento 1, não é feliz
    r = is_happy('a')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] duas letras iguais, comprimento 2, não é feliz
    r = is_happy('aa')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/normal] duas letras distintas, comprimento 2, não é feliz (limite inferior de tamanho)
    r = is_happy('ab')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/fronteira] comprimento exatamente 3 com três letras distintas: feliz
    r = is_happy('abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/fronteira] comprimento 3 com duas letras iguais: não feliz
    r = is_happy('aab')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/fronteira] comprimento 3 com primeira e última iguais: não feliz
    r = is_happy('aba')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/fronteira] comprimento 3 com última e primeira letras distintas: feliz
    r = is_happy('adb')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] exemplo da docstring: 'xyy' não é feliz
    r = is_happy('xyy')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/normal] exemplo da docstring: 'abcd' é feliz (4 letras todas distintas)
    r = is_happy('abcd')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] exemplo da docstring: 'aabb' não é feliz
    r = is_happy('aabb')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] comprimento 4 com janela de 3 repetida no meio: 'abca' é feliz (cada janela de 3 tem letras distintas)
    r = is_happy('abca')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/normal] comprimento 4 com letras consecutivas repetidas no final: 'abcc' não é feliz
    r = is_happy('abcc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/normal] comprimento 5 com todas as janelas distintas: 'abcde' é feliz
    r = is_happy('abcde')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/normal] comprimento 5 com repetição a distância 2 ('abab'-like, janela 'aba'): 'ababa' não é feliz
    r = is_happy('ababa')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/normal] comprimento 5 com repetição a distância 3 ('abcab'): é feliz, pois cada janela de 3 tem letras distintas
    r = is_happy('abcab')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/normal] comprimento 6 com uma janela de 3 com letra repetida no meio: 'abcdda' não é feliz
    r = is_happy('abcdda')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/normal] comprimento 6 com repetição a distância 3 apenas: 'abcabc' é feliz
    r = is_happy('abcabc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/normal] letras maiúsculas e minúsculas distintas: 'aBc' é feliz
    r = is_happy('aBc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] caracteres não alfabéticos (dígitos) tratados como letras: '123' é feliz
    r = is_happy('123')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/normal] três caracteres iguais consecutivos: 'aaa' não é feliz
    r = is_happy('aaa')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/normal] comprimento 7 com janela não distinta na metade: 'abcdcxy' ... 'abcdeed' não é feliz
    r = is_happy('abcdeed')
    assert type(r).__name__ == 'bool'
    assert r == False
