"""Testes gerados pela condição B (agente) para hef080_is_happy."""

import math

import pytest

from alvo import is_happy


def test_c1_r1():
    # [R1/invalida] String de tamanho 1 (menor que 3) deve ser não feliz
    assert is_happy('a') == False


def test_c2_r1():
    # [R1/invalida] String de tamanho 2 (menor que 3) deve ser não feliz mesmo com letras distintas
    assert is_happy('aa') == False


def test_c3_r1():
    # [R1/fronteira] String de tamanho 2 com letras distintas ainda não é feliz, pois o tamanho mínimo é 3
    assert is_happy('ab') == False


def test_c4_r1():
    # [R1/fronteira] Tamanho exatamente 3 com três letras distintas é feliz (limite inferior do tamanho)
    assert is_happy('adb') == True


def test_c5_r1():
    # [R1/normal] Tamanho 4 com todas as letras de cada trinca distintas é feliz
    assert is_happy('abcd') == True


def test_c6_r1():
    # [R1/normal] Trinca consecutiva com letras repetidas não é feliz (aabb: 'aab' tem repetição)
    assert is_happy('aabb') == False


def test_c7_r1():
    # [R1/normal] Repetição em trinca consecutiva no final da string torna a string não feliz (xyy)
    assert is_happy('xyy') == False


def test_c8_r1():
    # [R1/normal] Letras repetidas que não estão em trinca consecutiva (a...a separadas por distância 3) mantêm a string feliz
    assert is_happy('abca') == True


def test_c9_r1():
    # [R1/normal] Repetição de letra em posições de trinca consecutiva ('abb' no meio) torna a string não feliz
    assert is_happy('abbcd') == False


def test_c10_r1():
    # [R1/normal] Todas as trincas consecutivas distintas em string longa resultam em feliz
    assert is_happy('abcabcabc') == True
