"""Testes gerados pela condição B2 (agente v2) para hef083_starts_one_ends."""

import math

import pytest

from alvo import starts_one_ends


def test_c1_r1():
    # [R1/normal] n=1: inteiros de 1 dígito que começam ou terminam com 1 é apenas o 1
    assert starts_one_ends(1) == 1


def test_c2_r1():
    # [R1/normal] n=2: começam com 1 (10..19 = 10) mais terminam com 1 e não começam (21,31,...,91 = 8) totalizando 18
    assert starts_one_ends(2) == 18


def test_c3_r1():
    # [R1/normal] n=3: 100 começam com 1 mais 80 que terminam com 1 e não começam com 1 = 180
    assert starts_one_ends(3) == 180


def test_c4_r1():
    # [R1/normal] n=4: 1000 começam com 1 mais 720 terminam com 1 sem começar com 1 = 1720 (fórmula 2*10^(n-1) - 8*10^(n-2))
    assert starts_one_ends(4) == 1720


def test_c5_r1():
    # [R1/normal] n=5: 10000 começam com 1 mais 7200 terminam com 1 sem começar com 1 = 17200
    assert starts_one_ends(5) == 17200


def test_c6_r1():
    # [R1/normal] n=6: aplicação da fórmula 2*10^5 - 8*10^4 = 120000
    assert starts_one_ends(6) == 172000


def test_c7_r1():
    # [R1/normal] n=7: aplicação da fórmula 2*10^6 - 8*10^5 = 1200000 (contagem para 7 dígitos)
    assert starts_one_ends(7) == 1720000


def test_c8_r1():
    # [R1/normal] n=8: aplicação da fórmula 2*10^7 - 8*10^6 = 12000000 (contagem para 8 dígitos)
    assert starts_one_ends(8) == 17200000


def test_c9_r1():
    # [R1/normal] n=10: fórmula 2*10^9 - 8*10^8 = 1200000000 (valor grande)
    assert starts_one_ends(10) == 1720000000


def test_c10_r1():
    # [R1/fronteira] Limite inferior: n=1 é o menor inteiro positivo aceito e resulta em 1
    assert starts_one_ends(1) == 1


def test_c11_r1():
    # [R1/fronteira] Lado acima do limite 1 para 2 dígitos: primeiro valor com 2 dígitos é 10, que começa com 1
    assert starts_one_ends(2) == 18


def test_c12_r1():
    # [R1/normal] n=20: aplica a fórmula 2*10^19 - 8*10^18 = 12*10^18 para número longo de dígitos
    assert starts_one_ends(20) == 2*10**19 - 8*10**18


def test_c13_r1():
    # [R1/normal] n=30: valor grande de 30 dígitos pela fórmula 2*10^29 - 8*10^28
    assert starts_one_ends(30) == 2*10**29 - 8*10**28


def test_c14_r1():
    # [R1/normal] n=50: valor de 50 dígitos verificando que não há estouro
    assert starts_one_ends(50) == 2*10**49 - 8*10**48


def test_c15_r1():
    # [R1/normal] n=100: valor de 100 dígitos com inteiros arbitrários
    assert starts_one_ends(100) == 2*10**99 - 8*10**98


def test_c16_r1():
    # [R1/normal] n=9: fórmula 2*10^8 - 8*10^7 = 120000000 para 9 dígitos
    assert starts_one_ends(9) == 172000000


def test_c17_r1():
    # [R1/normal] n=12: fórmula 2*10^11 - 8*10^10 para 12 dígitos
    assert starts_one_ends(12) == 2*10**11 - 8*10**10


def test_c18_r1():
    # [R1/normal] n=15: fórmula 2*10^14 - 8*10^13 para 15 dígitos
    assert starts_one_ends(15) == 2*10**14 - 8*10**13


def test_c19_r1():
    # [R1/invalida] n=0 não é inteiro positivo; a regra exige positivo
    with pytest.raises(ValueError):
        starts_one_ends(0)


def test_c20_r1():
    # [R1/invalida] n negativo não é inteiro positivo
    with pytest.raises(ValueError):
        starts_one_ends(-1)


def test_c21_r1():
    # [R1/invalida] n não inteiro (float) viola a especificação de inteiro positivo
    with pytest.raises(TypeError):
        starts_one_ends(2.5)
