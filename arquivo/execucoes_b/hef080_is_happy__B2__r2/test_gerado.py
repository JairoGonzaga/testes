"""Testes gerados pela condição B2 (agente v2) para hef080_is_happy."""

import math

import pytest

from alvo import is_happy


def test_c1_r1():
    # [R1/normal] String de tamanho 1 não é feliz (abaixo do mínimo de 3)
    assert is_happy('a') == False


def test_c2_r1():
    # [R1/normal] String de tamanho 2 com letras iguais não é feliz
    assert is_happy('aa') == False


def test_c3_r1():
    # [R1/normal] String de tamanho 4 com todas as letras distintas é feliz
    assert is_happy('abcd') == True


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'aabb' não é feliz (há 3 letras consecutivas iguais em posições com repetição)
    assert is_happy('aabb') == False


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 'adb' é feliz (tamanho 3, todas distintas)
    assert is_happy('adb') == True


def test_c6_r1():
    # [R1/normal] Exemplo da docstring: 'xyy' não é feliz (duas letras finais iguais)
    assert is_happy('xyy') == False


def test_c7_r1():
    # [R1/fronteira] Tamanho 2 (um abaixo do limite) com letras distintas não é feliz
    assert is_happy('ab') == False


def test_c8_r1():
    # [R1/fronteira] Tamanho exatamente 3 com letras distintas é feliz (limite inferior válido)
    assert is_happy('abc') == True


def test_c9_r1():
    # [R1/fronteira] Tamanho 3 com a primeira e a última letra iguais não é feliz
    assert is_happy('aba') == False


def test_c10_r1():
    # [R1/fronteira] Tamanho 3 com a primeira e a segunda letras iguais não é feliz
    assert is_happy('aab') == False


def test_c11_r1():
    # [R1/fronteira] Tamanho 3 com a segunda e a terceira letras iguais não é feliz
    assert is_happy('abb') == False


def test_c12_r1():
    # [R1/fronteira] Tamanho 3 com todas as letras iguais não é feliz
    assert is_happy('aaa') == False


def test_c13_r1():
    # [R1/normal] String feliz de tamanho 5 com todas as letras distintas
    assert is_happy('abcde') == True


def test_c14_r1():
    # [R1/normal] Tamanho 5 em que a repetição ocorre a uma distância de 3 posições (letras i e i+3 iguais, mas janelas de 3 distintas) é feliz
    assert is_happy('abcab') == True


def test_c15_r1():
    # [R1/normal] Tamanho 5 com letras iguais em janela de 3 consecutivas na posição final não é feliz
    assert is_happy('abcdd') == False


def test_c16_r1():
    # [R1/normal] Tamanho 5 com letras iguais em janela de 3 consecutivas no meio não é feliz
    assert is_happy('abbcd') == False


def test_c17_r1():
    # [R1/normal] Tamanho 6 com todas janelas de 3 distintas, usando repetição a distância 3, é feliz
    assert is_happy('xyzxyz') == True


def test_c18_r1():
    # [R1/normal] Tamanho 6 com uma única janela de 3 com letra repetida no início não é feliz
    assert is_happy('xxyzab') == False


def test_c19_r1():
    # [R1/normal] Tamanho 6 com repetição de letra em janela de 3 no fim não é feliz
    assert is_happy('abcdee') == False


def test_c20_r1():
    # [R1/normal] Tamanho 7 alternando três letras distintas é feliz
    assert is_happy('abcabca') == True


def test_c21_r1():
    # [R1/invalida] String vazia: as regras não definem comportamento além do mínimo de 3 letras, portanto o resultado esperado é falso por tamanho insuficiente
    assert is_happy('') == False
