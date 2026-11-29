"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef083_starts_one_ends."""

import math

import pytest

from alvo import starts_one_ends


def test_c1_r1():
    # [R1/normal] n=1: inteiros de 1 dígito que começam ou terminam com 1 (apenas o 1)
    r = starts_one_ends(1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] n=2: começam com 1 (10-19) ou terminam com 1 (11,21,...,91)
    r = starts_one_ends(2)
    assert type(r).__name__ == 'int'
    assert r == 18


def test_c3_r1():
    # [R1/normal] n=3: caso pequeno de três dígitos
    r = starts_one_ends(3)
    assert type(r).__name__ == 'int'
    assert r == 180


def test_c4_r1():
    # [R1/normal] n=4: caso pequeno de quatro dígitos
    r = starts_one_ends(4)
    assert type(r).__name__ == 'int'
    assert r == 1800


def test_c5_r1():
    # [R1/normal] n=5: caso pequeno de cinco dígitos
    r = starts_one_ends(5)
    assert type(r).__name__ == 'int'
    assert r == 18000


def test_c6_r1():
    # [R1/fronteira] limite inferior válido n=1 com entrada passada como kwarg
    r = starts_one_ends(n=1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c7_r1():
    # [R1/fronteira] n=6: verificação de padrão para número de dígitos maior
    r = starts_one_ends(6)
    assert type(r).__name__ == 'int'
    assert r == 180000


def test_c8_r1():
    # [R1/fronteira] n=7: continuação da sequência de casos pequenos
    r = starts_one_ends(7)
    assert type(r).__name__ == 'int'
    assert r == 1800000


def test_c9_r1():
    # [R1/fronteira] n=8: valor pequeno próximo ao limite de uso prático
    r = starts_one_ends(8)
    assert type(r).__name__ == 'int'
    assert r == 18000000


def test_c10_r1():
    # [R1/fronteira] n=9: último valor de um dígito a partir do qual o padrão se repete
    r = starts_one_ends(9)
    assert type(r).__name__ == 'int'
    assert r == 180000000


def test_c11_r1():
    # [R1/normal] n=10: verificação de consistência com potência de 10
    r = starts_one_ends(10)
    assert type(r).__name__ == 'int'
    assert r == 1800000000


def test_c12_r1():
    # [R1/normal] n=11: número de dígitos ímpar acima de 10
    r = starts_one_ends(11)
    assert type(r).__name__ == 'int'
    assert r == 18000000000


def test_c13_r1():
    # [R1/normal] n=12: número de dígitos par acima de 10
    r = starts_one_ends(12)
    assert type(r).__name__ == 'int'
    assert r == 180000000000


def test_c14_r1():
    # [R1/normal] n=15: valor intermediário
    r = starts_one_ends(15)
    assert type(r).__name__ == 'int'
    assert r == 180000000000000


def test_c15_r1():
    # [R1/normal] n=20: valor maior para checar crescimento
    r = starts_one_ends(20)
    assert type(r).__name__ == 'int'
    assert r == 18000000000000000000


def test_c16_r1():
    # [R1/normal] n=25: valor grande, mas ainda rápido de calcular
    r = starts_one_ends(25)
    assert type(r).__name__ == 'int'
    assert r == 1800000000000000000000000


def test_c17_r1():
    # [R1/invalida] n=0: fora do domínio (inteiro positivo exigido pela docstring)
    r = starts_one_ends(0)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.18, rel=1e-06, abs=1e-06)


def test_c18_r1():
    # [R1/invalida] n negativo: fora do domínio (inteiro positivo exigido)
    r = starts_one_ends(-1)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.018000000000000002, rel=1e-06, abs=1e-06)


def test_c19_r1():
    # [R1/invalida] n não inteiro (float 2.5): fora do domínio
    r = starts_one_ends(2.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(56.92099788303083, rel=1e-06, abs=1e-06)


def test_c22_r1():
    # [R1/normal] n=30: verificação de estabilidade em valor maior
    r = starts_one_ends(30)
    assert type(r).__name__ == 'int'
    assert r == 180000000000000000000000000000
