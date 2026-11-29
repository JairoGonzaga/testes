"""Testes gerados pela condição B (agente) para hef083_starts_one_ends."""

import math

import pytest

from alvo import starts_one_ends


def test_c1_r1():
    # [R1/normal] n=1: os únicos inteiros positivos de 1 dígito que começam ou terminam com 1 é o próprio 1, logo a contagem é 1
    assert starts_one_ends(1) == 1


def test_c2_r1():
    # [R1/normal] n=2: números de 2 dígitos que começam com 1 (10 a 19, 10 números) ou terminam com 1 (11,21,...,91, 9 números adicionais sem contar o 11 repetido) totalizam 18
    assert starts_one_ends(2) == 18


def test_c3_r1():
    # [R1/normal] n=3: contagem de inteiros de 3 dígitos que começam ou terminam com 1 (inclusão-exclusão: 100 começam com 1, 100 terminam com 1, 10 começam e terminam com 1, total 180)
    assert starts_one_ends(3) == 180


def test_c4_r1():
    # [R1/fronteira] n=4: valor intermediário para verificar a fórmula geral 2*10^(n-1) - 8*10^(n-2)
    assert starts_one_ends(4) == 1800


def test_c5_r1():
    # [R1/invalida] n=0 não é um inteiro positivo; a regra exige n positivo
    with pytest.raises(ValueError):
        starts_one_ends(0)


def test_c6_r1():
    # [R1/invalida] n negativo não é um inteiro positivo; a regra exige n positivo
    with pytest.raises(ValueError):
        starts_one_ends(-1)
