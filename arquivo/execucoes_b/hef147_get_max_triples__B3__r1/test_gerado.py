"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef147_get_max_triples."""

import math

import pytest

from alvo import get_max_triples


def test_c1_r1():
    # [R1/normal] Exemplo da especificação: n=5 deve retornar 1 (única tripla (1,7,13))
    r = get_max_triples(5)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/fronteira] Menor n possível: array com apenas 1 elemento não forma triplas
    r = get_max_triples(1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/fronteira] n=2: array com 2 elementos ainda não forma nenhuma tripla
    r = get_max_triples(2)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/fronteira] n=3: primeira situação com exatamente uma tripla possível (a=[1,3,7])
    r = get_max_triples(3)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/fronteira] n=4: a=[1,3,7,13], verificar contagem de triplas múltiplas de 3
    r = get_max_triples(4)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/fronteira] n=6: próximo valor após o exemplo, aumento do número de combinações
    r = get_max_triples(6)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c7_r1():
    # [R1/fronteira] n=7: verificação de contagem com mais elementos
    r = get_max_triples(7)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c8_r1():
    # [R1/fronteira] n=8: contagem intermediária de triplas válidas
    r = get_max_triples(8)
    assert type(r).__name__ == 'int'
    assert r == 11


def test_c9_r1():
    # [R1/fronteira] n=9: contagem com array de tamanho 9
    r = get_max_triples(9)
    assert type(r).__name__ == 'int'
    assert r == 21


def test_c10_r1():
    # [R1/fronteira] n=10: contagem com array de tamanho 10
    r = get_max_triples(10)
    assert type(r).__name__ == 'int'
    assert r == 36


def test_c11_r1():
    # [R1/normal] n=12: entrada moderada para validar a contagem em array maior
    r = get_max_triples(12)
    assert type(r).__name__ == 'int'
    assert r == 60


def test_c12_r1():
    # [R1/normal] n=15: entrada moderada adicional
    r = get_max_triples(15)
    assert type(r).__name__ == 'int'
    assert r == 130


def test_c13_r1():
    # [R1/normal] n=20: entrada com array maior, ainda pequena para cálculo rápido
    r = get_max_triples(20)
    assert type(r).__name__ == 'int'
    assert r == 321


def test_c14_r1():
    # [R1/normal] n=25: entrada maior para verificar consistência da contagem
    r = get_max_triples(25)
    assert type(r).__name__ == 'int'
    assert r == 736


def test_c15_r1():
    # [R1/normal] n=30: entrada grande mas simples de executar
    r = get_max_triples(30)
    assert type(r).__name__ == 'int'
    assert r == 1260


def test_c16_r1():
    # [R1/invalida] n=0: fora do domínio (n deve ser inteiro positivo)
    r = get_max_triples(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/invalida] n negativo: fora do domínio (n deve ser inteiro positivo)
    r = get_max_triples(-3)
    assert type(r).__name__ == 'int'
    assert r == 0
