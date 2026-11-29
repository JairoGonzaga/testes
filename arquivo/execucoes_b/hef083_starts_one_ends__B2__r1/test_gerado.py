"""Testes gerados pela condição B2 (agente v2) para hef083_starts_one_ends."""

import math

import pytest

from alvo import starts_one_ends


def test_c1_r1():
    # [R1/normal] n=1: números de 1 dígito que começam ou terminam com 1 é apenas o 1
    assert starts_one_ends(1) == 1


def test_c2_r1():
    # [R1/normal] n=2: começam com 1 (10..19 = 10 números) ou terminam com 1 (11,21,...,91 = 9 números extras, pois 11 já conta); total 18
    assert starts_one_ends(2) == 18


def test_c3_r1():
    # [R1/normal] n=3: começam com 1 (100 números) mais terminam com 1 e não começam com 1 (8*10 = 80); total 180
    assert starts_one_ends(3) == 180


def test_c4_r1():
    # [R1/normal] n=4: começam com 1 (1000) mais terminam com 1 e não começam com 1 (8*10*10 = 800); total 1800
    assert starts_one_ends(4) == 1800


def test_c5_r1():
    # [R1/normal] n=5: começam com 1 (10000) mais terminam com 1 e não começam com 1 (8*10^3 = 8000); total 18000
    assert starts_one_ends(5) == 18000


def test_c6_r1():
    # [R1/normal] n=6: fórmula 10^(n-1) + 8*10^(n-2) = 100000 + 80000 = 180000
    assert starts_one_ends(6) == 180000


def test_c7_r1():
    # [R1/normal] n=7: fórmula 10^6 + 8*10^5 = 1800000
    assert starts_one_ends(7) == 1800000


def test_c8_r1():
    # [R1/normal] n=8: fórmula 10^7 + 8*10^6 = 18000000
    assert starts_one_ends(8) == 18000000


def test_c9_r1():
    # [R1/normal] n=9: fórmula 10^8 + 8*10^7 = 180000000
    assert starts_one_ends(9) == 180000000


def test_c10_r1():
    # [R1/normal] n=10: fórmula 10^9 + 8*10^8 = 1800000000
    assert starts_one_ends(10) == 1800000000


def test_c11_r1():
    # [R1/normal] n=12: verifica a fórmula 10^11 + 8*10^10 em valor grande
    assert starts_one_ends(12) == 180000000000


def test_c12_r1():
    # [R1/normal] n=20: verifica a fórmula com inteiro muito grande (10^19 + 8*10^18)
    assert starts_one_ends(20) == 10**19 + 8*10**18


def test_c13_r1():
    # [R1/fronteira] Fronteira inferior válida n=1 com resultado 1 (único 1-dígito que começa e termina com 1)
    assert starts_one_ends(1) == 1


def test_c14_r1():
    # [R1/fronteira] Fronteira entre n=1 e n=2: o dobro de casos cresce de forma consistente com 18 para n=2
    assert starts_one_ends(2) == 18


def test_c15_r1():
    # [R1/normal] n=15: fórmula 10^14 + 8*10^13
    assert starts_one_ends(15) == 10**14 + 8*10**13


def test_c16_r1():
    # [R1/normal] n=30: fórmula 10^29 + 8*10^28
    assert starts_one_ends(30) == 10**29 + 8*10**28


def test_c17_r1():
    # [R1/normal] n=50: fórmula 10^49 + 8*10^48
    assert starts_one_ends(50) == 10**49 + 8*10**48


def test_c18_r1():
    # [R1/normal] n=100: fórmula 10^99 + 8*10^98
    assert starts_one_ends(100) == 10**99 + 8*10**98


def test_c19_r1():
    # [R1/normal] Argumento passado por keyword com n=3
    assert starts_one_ends(n=3) == 180


def test_c20_r1():
    # [R1/normal] Argumento passado por keyword com n=5
    assert starts_one_ends(n=5) == 18000


def test_c21_r1():
    # [R1/invalida] n=0 não é inteiro positivo; a especificação exige positivo
    with pytest.raises(ValueError):
        starts_one_ends(0)


def test_c22_r1():
    # [R1/invalida] n negativo não é inteiro positivo
    with pytest.raises(ValueError):
        starts_one_ends(-1)


def test_c23_r1():
    # [R1/invalida] n não inteiro (float) não é inteiro positivo
    with pytest.raises(TypeError):
        starts_one_ends(2.5)


def test_c24_r1():
    # [R1/invalida] n do tipo string não é inteiro positivo
    with pytest.raises(TypeError):
        starts_one_ends('3')
