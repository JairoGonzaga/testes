"""Testes gerados pela condição B (agente) para hef080_is_happy."""

import math

import pytest

from alvo import is_happy


def test_c1_r1():
    # [R1/invalida] String com um único caractere tem comprimento menor que 3, logo não é feliz
    assert is_happy('a') == False


def test_c2_r1():
    # [R1/invalida] String com dois caracteres iguais tem comprimento menor que 3, logo não é feliz
    assert is_happy('aa') == False


def test_c3_r1():
    # [R1/normal] String de 4 letras distintas: todo trio de letras consecutivas é distinto
    assert is_happy('abcd') == True


def test_c4_r1():
    # [R1/normal] String de 4 letras com trio consecutivo distinto e sem repetições adjacentes em 3 posições
    assert is_happy('aabb') == False


def test_c5_r1():
    # [R1/fronteira] Menor comprimento válido (3) com três letras distintas
    assert is_happy('adb') == True


def test_c6_r1():
    # [R1/fronteira] Comprimento 3 com dois caracteres iguais consecutivos no trio, não é feliz
    assert is_happy('xyy') == False
