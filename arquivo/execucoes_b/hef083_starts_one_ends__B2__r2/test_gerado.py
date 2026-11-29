"""Testes gerados pela condição B2 (agente v2) para hef083_starts_one_ends."""

import math

import pytest

from alvo import starts_one_ends


def test_c1_r1():
    # [R1/normal] n=1: inteiros de 1 dígito que começam ou terminam com 1 — apenas o próprio 1
    assert starts_one_ends(1) == 1


def test_c2_r1():
    # [R1/normal] n=2: 10-19 começam com 1 (10 números) e 11,21,...,91 terminam com 1; interseção 11; total 10+9-1=18... ver cálculo: começam com 1 = 10; terminam com 1 = 9 (21..91) + 11 já contado; união = 10+8=18
    assert starts_one_ends(2) == 18


def test_c3_r1():
    # [R1/normal] n=3: começam com 1 = 100; terminam com 1 = 90; interseção = 10; união = 180
    assert starts_one_ends(3) == 180


def test_c4_r1():
    # [R1/normal] n=4: começam com 1 = 1000; terminam com 1 = 900; interseção = 100; união = 1800
    assert starts_one_ends(4) == 1800


def test_c5_r1():
    # [R1/normal] n=5: união = 18000 pela fórmula 2*10^(n-1) - 10^(n-2)
    assert starts_one_ends(5) == 18000


def test_c6_r1():
    # [R1/normal] n=6: união = 180000
    assert starts_one_ends(6) == 180000


def test_c7_r1():
    # [R1/normal] n=7: união = 1800000
    assert starts_one_ends(7) == 1800000


def test_c8_r1():
    # [R1/normal] n=8: união = 18000000
    assert starts_one_ends(8) == 18000000


def test_c9_r1():
    # [R1/normal] n=9: união = 180000000
    assert starts_one_ends(9) == 180000000


def test_c10_r1():
    # [R1/normal] n=10: união = 1800000000
    assert starts_one_ends(10) == 1800000000


def test_c11_r1():
    # [R1/normal] n=12: verificação com valor grande pela fórmula 2*10^(n-1) - 10^(n-2)
    assert starts_one_ends(12) == 2*10**11 - 10**10


def test_c12_r1():
    # [R1/normal] n=15: verificação com valor grande pela fórmula
    assert starts_one_ends(15) == 2*10**14 - 10**13


def test_c13_r1():
    # [R1/fronteira] Fronteira inferior de n: menor entrada válida n=1 retorna 1 (único caso de 1 dígito)
    assert starts_one_ends(1) == 1


def test_c14_r1():
    # [R1/fronteira] Fronteira entre n=1 e n=2 — mudança de crescimento: n=2 deve dar 18 e não 1+...
    assert starts_one_ends(2) == 18


def test_c15_r1():
    # [R1/normal] Fórmula geral para n=20 com inteiros grandes
    assert starts_one_ends(20) == 2*10**19 - 10**18


def test_c16_r1():
    # [R1/normal] Caso de inteiro grande n=30 coerente com a fórmula
    assert starts_one_ends(30) == 2*10**29 - 10**28


def test_c17_r1():
    # [R1/normal] Passagem por kwargs: n=3 informado como argumento nomeado
    assert starts_one_ends(n=3) == 180


def test_c18_r1():
    # [R1/normal] Passagem por kwargs: n=4 informado como argumento nomeado
    assert starts_one_ends(n=4) == 1800


def test_c19_r1():
    # [R1/normal] Consistência: n=2 com passagem posicional e nomeada devem coincidir (valor 18)
    assert starts_one_ends(n=2) == 18


def test_c20_r1():
    # [R1/invalida] n=0 não é inteiro positivo; a regra exige positivo
    with pytest.raises(ValueError):
        starts_one_ends(0)


def test_c21_r1():
    # [R1/invalida] n negativo não é inteiro positivo
    with pytest.raises(ValueError):
        starts_one_ends(-1)


def test_c22_r1():
    # [R1/invalida] n não inteiro (float) não atende à especificação de inteiro positivo
    with pytest.raises(TypeError):
        starts_one_ends(2.5)


def test_c23_r1():
    # [R1/invalida] n do tipo string não é inteiro
    with pytest.raises(TypeError):
        starts_one_ends('3')
