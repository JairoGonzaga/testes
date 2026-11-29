"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef080_is_happy."""

import math

import pytest

from alvo import is_happy


def test_c1_r1():
    # [R1/normal] string de tamanho 1 não é feliz (length < 3)
    r = is_happy('a')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] string de tamanho 2 com letras iguais não é feliz (length < 3)
    r = is_happy('aa')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] string de tamanho 2 com letras distintas não é feliz (length < 3)
    r = is_happy('ab')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/fronteira] vazio tem length 0 < 3, logo não é feliz
    r = is_happy('')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/fronteira] tamanho 3 com três letras distintas é feliz (limite inferior de length)
    r = is_happy('abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/fronteira] tamanho 3 com a primeira e a última letra iguais: trigramas distintos exigidos, 'aba' tem 'a' repetida
    r = is_happy('aba')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] exemplo da docstring: 'adb' é feliz
    r = is_happy('adb')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] exemplo da docstring: 'xyy' não é feliz (últimas letras repetidas)
    r = is_happy('xyy')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/normal] exemplo da docstring: 'abcd' é feliz (todos os trigramas distintos)
    r = is_happy('abcd')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] exemplo da docstring: 'aabb' não é feliz (trigrama 'aab' com letras repetidas)
    r = is_happy('aabb')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/normal] trigrama interno com letra repetida no meio ('aba' em posição central) torna a string infeliz
    r = is_happy('xaby')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/normal] string longa e feliz: todos os trigramas consecutivos distintos
    r = is_happy('abcdef')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/normal] string longa infeliz por um único trigrama com letras repetidas no fim
    r = is_happy('abcdeff')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/normal] string com letras repetidas não consecutivas mas trigramas distintos é feliz
    r = is_happy('abab')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/normal] string com repetição de trigrama em posições não adjacentes ('abcabc' tem trigramas abc,bca,cab,abc: 'abc' repete mas ele não é trigrama com letras iguais; verifica regra de letras distintas dentro de
    r = is_happy('abcabc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/fronteira] tamanho 4 com a primeira janela inválida e resto válido ('aabc' tem 'aab')
    r = is_happy('aabc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] tamanho 4 com última janela inválida ('abcc' tem 'bcc')
    r = is_happy('abcc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/normal] string com caracteres não alfabéticos distintos é feliz (letras distintas em cada janela)
    r = is_happy('1@#')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/normal] string com trigrama de caracteres numéricos repetidos ('112') não é feliz
    r = is_happy('112')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/normal] string com 'abcb' onde a janela 'bcb' repete b nas pontas, não é feliz
    r = is_happy('abcb')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/normal] string feliz de tamanho 5 com trigramas todos distintos ('abcde')
    r = is_happy('abcde')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/normal] string infeliz de tamanho 5 por janela central ('abbcd' tem 'bbc')
    r = is_happy('abbcd')
    assert type(r).__name__ == 'bool'
    assert r == False
