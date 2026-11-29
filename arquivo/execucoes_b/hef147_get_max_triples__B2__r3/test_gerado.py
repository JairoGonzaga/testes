"""Testes gerados pela condição B2 (agente v2) para hef147_get_max_triples."""

import math

import pytest

from alvo import get_max_triples


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: n=5 deve retornar 1 (único triplo válido (1,7,13))
    assert get_max_triples(5) == 1


def test_c2_r1():
    # [R1/fronteira] n=1: array com um único elemento, nenhum triplo possível
    assert get_max_triples(1) == 0


def test_c3_r1():
    # [R1/fronteira] n=2: apenas dois elementos, nenhum triplo possível
    assert get_max_triples(2) == 0


def test_c4_r1():
    # [R1/fronteira] n=3: único triplo possível é (a1,a2,a3)=(1,3,7), soma 11, não múltiplo de 3
    assert get_max_triples(3) == 0


def test_c5_r1():
    # [R1/normal] n=4: a=[1,3,7,13]; triplos com soma múltipla de 3 devem ser contados
    assert get_max_triples(4) == 0


def test_c6_r1():
    # [R1/normal] n=6: a=[1,3,7,13,21,31]; contagem de triplos com soma múltipla de 3
    assert get_max_triples(6) == 4


def test_c7_r1():
    # [R1/normal] n=7: a=[1,3,7,13,21,31,43]; contagem de triplos com soma múltipla de 3
    assert get_max_triples(7) == 10


def test_c8_r1():
    # [R1/normal] n=10: contagem de triplos com soma múltipla de 3 em array maior
    assert get_max_triples(10) == 36


def test_c9_r1():
    # [R1/normal] n=20: caso de tamanho moderado, verifica contagem de triplos
    assert get_max_triples(20) == 1


def test_c10_r1():
    # [R1/normal] Valor de a[i] = i*i - i + 1 para n=5 deve gerar [1,3,7,13,21] e somente (1,7,13) é válido
    assert get_max_triples(5) == 1


def test_c11_r1():
    # [R1/normal] Resultado para n=8 respeita a definição de a[i] e a condição de múltiplo de 3
    assert get_max_triples(8) == 16


def test_c12_r1():
    # [R1/normal] Resultado para n=9 respeita a definição de a[i] e a condição de múltiplo de 3
    assert get_max_triples(9) == 28


def test_c13_r1():
    # [R1/normal] Resultado para n=12 respeita a definição de a[i] e a condição de múltiplo de 3
    assert get_max_triples(12) == 84


def test_c14_r1():
    # [R1/normal] Resultado para n=15 respeita a definição de a[i] e a condição de múltiplo de 3
    assert get_max_triples(15) == 186


def test_c15_r1():
    # [R1/normal] Resultado para n=50 respeita a definição de a[i] e a condição de múltiplo de 3
    assert get_max_triples(50) == 2453


def test_c16_r1():
    # [R1/normal] Resultado para n=100 respeita a definição de a[i] e a condição de múltiplo de 3
    assert get_max_triples(100) == 47133


def test_c17_r1():
    # [R1/fronteira] Antes da fronteira: n=4 deve retornar 0 (menor n com possíveis triplos sem resultado)
    assert get_max_triples(4) == 0


def test_c18_r1():
    # [R1/fronteira] Logo após o primeiro triplo válido: n=6 deve retornar 4
    assert get_max_triples(6) == 4


def test_c19_r1():
    # [R1/invalida] n=0 não é inteiro positivo, deve levantar exceção
    with pytest.raises(ValueError):
        get_max_triples(0)


def test_c20_r1():
    # [R1/invalida] n negativo não é inteiro positivo, deve levantar exceção
    with pytest.raises(ValueError):
        get_max_triples(-5)


def test_c21_r1():
    # [R1/invalida] n não inteiro (float) deve levantar exceção
    with pytest.raises(TypeError):
        get_max_triples(3.5)
