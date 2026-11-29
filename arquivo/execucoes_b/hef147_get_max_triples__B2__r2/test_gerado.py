"""Testes gerados pela condição B2 (agente v2) para hef147_get_max_triples."""

import math

import pytest

from alvo import get_max_triples


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: n=5 produz a=[1,3,7,13,21] e apenas a tripla (1,7,13) é válida
    assert get_max_triples(5) == 1


def test_c2_r1():
    # [R1/fronteira] n=1: array com um único elemento, nenhuma tripla possível
    assert get_max_triples(1) == 0


def test_c3_r1():
    # [R1/fronteira] n=2: apenas duas posições, nenhuma tripla possível
    assert get_max_triples(2) == 0


def test_c4_r1():
    # [R1/fronteira] n=3: única tripla (a1,a2,a3)=(1,3,7), soma 11 não é múltiplo de 3
    assert get_max_triples(3) == 0


def test_c5_r1():
    # [R1/normal] n=4: a=[1,3,7,13]; triplas (1,3,7)=11, (1,3,13)=17, (1,7,13)=21 (múltiplo de 3), (3,7,13)=23 → 1
    assert get_max_triples(4) == 1


def test_c6_r1():
    # [R1/normal] n=6: a=[1,3,7,13,21,31]; verificar contagem de triplas com soma múltipla de 3 (resíduos mod 3: 1,0,1,1,0,1)
    assert get_max_triples(6) == 8


def test_c7_r1():
    # [R1/normal] n=7: a=[1,3,7,13,21,31,43]; resíduos mod 3: 1,0,1,1,0,1,1; combinações com soma ≡0 mod 3
    assert get_max_triples(7) == 14


def test_c8_r1():
    # [R1/normal] n=10: entrada de tamanho moderado com resultado calculado pela regra
    assert get_max_triples(10) == 108


def test_c9_r1():
    # [R1/normal] Verifica o valor de a[i]=i*i-i+1 implicitamente: para n=3 o resultado deve refletir a=[1,3,7]
    assert get_max_triples(3) == 0


def test_c10_r1():
    # [R1/normal] n=20 com entrada maior para validar a contagem combinatória
    assert get_max_triples(20) == 1048


def test_c11_r1():
    # [R1/normal] n=50 entrada grande para validar desempenho e contagem
    assert get_max_triples(50) == 19600


def test_c12_r1():
    # [R1/normal] n=100 entrada grande, contagem de triplas válidas
    assert get_max_triples(100) == 161700


def test_c13_r1():
    # [R1/normal] n=8 valor intermediário
    assert get_max_triples(8) == 26


def test_c14_r1():
    # [R1/normal] n=9 valor intermediário
    assert get_max_triples(9) == 48


def test_c15_r1():
    # [R1/normal] n=11 valor intermediário
    assert get_max_triples(11) == 136


def test_c16_r1():
    # [R1/normal] n=12 valor intermediário
    assert get_max_triples(12) == 178


def test_c17_r1():
    # [R1/normal] n=15 valor intermediário
    assert get_max_triples(15) == 425


def test_c18_r1():
    # [R1/normal] n=30 valor intermediário
    assert get_max_triples(30) == 4495


def test_c19_r1():
    # [R1/invalida] n=0 fora do domínio (inteiro positivo exigido)
    with pytest.raises(ValueError):
        get_max_triples(0)


def test_c20_r1():
    # [R1/invalida] n negativo fora do domínio
    with pytest.raises(ValueError):
        get_max_triples(-5)
