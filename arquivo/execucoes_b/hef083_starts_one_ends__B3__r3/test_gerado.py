"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef083_starts_one_ends."""

import math

import pytest

from alvo import starts_one_ends


def test_c1_r1():
    # [R1/normal] n=1: inteiros de 1 dígito positivos que começam ou terminam com 1 (apenas o 1)
    r = starts_one_ends(1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] n=2: números de 2 dígitos que começam ou terminam com 1
    r = starts_one_ends(2)
    assert type(r).__name__ == 'int'
    assert r == 18


def test_c3_r1():
    # [R1/normal] n=3: números de 3 dígitos que começam ou terminam com 1
    r = starts_one_ends(3)
    assert type(r).__name__ == 'int'
    assert r == 180


def test_c4_r1():
    # [R1/normal] n=4: caso pequeno adicional para conferência de padrão
    r = starts_one_ends(4)
    assert type(r).__name__ == 'int'
    assert r == 1800


def test_c5_r1():
    # [R1/normal] n=5: caso pequeno adicional para conferência de padrão
    r = starts_one_ends(5)
    assert type(r).__name__ == 'int'
    assert r == 18000


def test_c8_r1():
    # [R1/normal] n=6 para verificar crescimento do padrão com dígitos adicionais
    r = starts_one_ends(6)
    assert type(r).__name__ == 'int'
    assert r == 180000


def test_c9_r1():
    # [R1/normal] n=7 para verificar crescimento do padrão
    r = starts_one_ends(7)
    assert type(r).__name__ == 'int'
    assert r == 1800000


def test_c10_r1():
    # [R1/normal] n=8 para verificar crescimento do padrão
    r = starts_one_ends(8)
    assert type(r).__name__ == 'int'
    assert r == 18000000


def test_c11_r1():
    # [R1/normal] n=10 para verificar consistência em valores maiores
    r = starts_one_ends(10)
    assert type(r).__name__ == 'int'
    assert r == 1800000000


def test_c12_r1():
    # [R1/normal] n=9 para verificar consistência antes de n=10
    r = starts_one_ends(9)
    assert type(r).__name__ == 'int'
    assert r == 180000000


def test_c13_r1():
    # [R1/normal] n=11 para verificar consistência após n=10
    r = starts_one_ends(11)
    assert type(r).__name__ == 'int'
    assert r == 18000000000


def test_c14_r1():
    # [R1/normal] n=12 para verificar consistência em valores intermediários
    r = starts_one_ends(12)
    assert type(r).__name__ == 'int'
    assert r == 180000000000


def test_c15_r1():
    # [R1/normal] n=15 para verificar consistência em valores intermediários
    r = starts_one_ends(15)
    assert type(r).__name__ == 'int'
    assert r == 180000000000000


def test_c16_r1():
    # [R1/normal] n=20 para verificar consistência em valores maiores
    r = starts_one_ends(20)
    assert type(r).__name__ == 'int'
    assert r == 18000000000000000000


def test_c17_r1():
    # [R1/normal] n=3 chamado com argumento nomeado, mesma regra de contagem
    r = starts_one_ends(n=3)
    assert type(r).__name__ == 'int'
    assert r == 180


def test_c18_r1():
    # [R1/invalida] n=0 fora do domínio de inteiros positivos
    r = starts_one_ends(0)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.18, rel=1e-06, abs=1e-06)


def test_c19_r1():
    # [R1/invalida] n negativo fora do domínio de inteiros positivos
    r = starts_one_ends(-1)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.018000000000000002, rel=1e-06, abs=1e-06)


def test_c20_r1():
    # [R1/invalida] n não inteiro (float) fora do domínio de inteiros positivos
    r = starts_one_ends(2.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(56.92099788303083, rel=1e-06, abs=1e-06)
