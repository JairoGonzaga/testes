"""Testes gerados pela condição B (agente) para hef080_is_happy."""

import math

import pytest

from alvo import is_happy


def test_c1_r1():
    # [R1/invalida] Uma única letra tem comprimento menor que 3, portanto não é feliz
    assert is_happy('a') == False


def test_c2_r1():
    # [R1/invalida] Duas letras iguais têm comprimento menor que 3, portanto não é feliz
    assert is_happy('aa') == False


def test_c3_r1():
    # [R1/normal] Quatro letras distintas: todo trio de letras consecutivas é distinto
    assert is_happy('abcd') == True


def test_c4_r1():
    # [R1/invalida] Há pares de letras iguais consecutivas dentro de trios, por isso não é feliz
    assert is_happy('aabb') == False


def test_c5_r1():
    # [R1/normal] Três letras distintas formam um único trio distinto, logo é feliz
    assert is_happy('adb') == True


def test_c6_r1():
    # [R1/invalida] Trio com as duas últimas letras iguais, não é feliz
    assert is_happy('xyy') == False


def test_c7_r1():
    # [R1/fronteira] Comprimento exatamente 3 com letras distintas (limite inferior de comprimento válido)
    assert is_happy('xyz') == True


def test_c8_r1():
    # [R1/fronteira] Comprimento exatamente 3 com a primeira e a última letra iguais, o trio não é distinto
    assert is_happy('aba') == False


def test_c9_r1():
    # [R1/normal] Letras repetidas não consecutivas com todos os trios distintos, é feliz
    assert is_happy('abcabc') == True


def test_c10_r1():
    # [R1/invalida] Uma repetição consecutiva em posição intermediária invalida a string
    assert is_happy('abcdde') == False
