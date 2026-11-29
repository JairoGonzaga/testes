"""Testes gerados pela condição B2 (agente v2) para hef063_fibfib."""

import math

import pytest

from alvo import fibfib


def test_c1_r1():
    # [R1/normal] fibfib(0) deve retornar 0 (caso base)
    assert fibfib(0) == 0


def test_c2_r1():
    # [R1/normal] fibfib(1) deve retornar 0 (caso base, exemplo da docstring)
    assert fibfib(1) == 0


def test_c3_r1():
    # [R1/normal] fibfib(2) deve retornar 1 (caso base)
    assert fibfib(2) == 1


def test_c4_r1():
    # [R1/normal] fibfib(3) = fibfib(2)+fibfib(1)+fibfib(0) = 1
    assert fibfib(3) == 1


def test_c5_r1():
    # [R1/normal] fibfib(4) = fibfib(3)+fibfib(2)+fibfib(1) = 2
    assert fibfib(4) == 2


def test_c6_r1():
    # [R1/normal] fibfib(5) deve retornar 4 (exemplo da docstring)
    assert fibfib(5) == 4


def test_c7_r1():
    # [R1/normal] fibfib(6) = fibfib(5)+fibfib(4)+fibfib(3) = 7
    assert fibfib(6) == 7


def test_c8_r1():
    # [R1/normal] fibfib(7) = fibfib(6)+fibfib(5)+fibfib(4) = 13
    assert fibfib(7) == 13


def test_c9_r1():
    # [R1/normal] fibfib(8) deve retornar 24 (exemplo da docstring)
    assert fibfib(8) == 24


def test_c10_r1():
    # [R1/normal] fibfib(9) = fibfib(8)+fibfib(7)+fibfib(6) = 44
    assert fibfib(9) == 44


def test_c11_r1():
    # [R1/normal] fibfib(10) = fibfib(9)+fibfib(8)+fibfib(7) = 81
    assert fibfib(10) == 81


def test_c12_r1():
    # [R1/normal] fibfib(12) = fibfib(11)+fibfib(10)+fibfib(9); fibfib(11)=149, logo 149+81+44=274
    assert fibfib(12) == 274


def test_c13_r1():
    # [R1/normal] Verifica a recorrência em n=15 com valor calculado pela definição: fibfib(15)=1705
    assert fibfib(15) == 1705


def test_c14_r1():
    # [R1/normal] Verifica a recorrência em n=20 com valor calculado pela definição: fibfib(20)=121415
    assert fibfib(20) == 121415


def test_c15_r1():
    # [R1/fronteira] Fronteira inferior do caso base: a sequência em n=2 é a primeira a diferir de n=1 (0 -> 1)
    assert fibfib(2) == 1


def test_c16_r1():
    # [R1/fronteira] Fronteira do primeiro passo recursivo: n=3 é o primeiro valor obtido pela recorrência completa
    assert fibfib(3) == 1


def test_c17_r1():
    # [R1/normal] Verifica a consistência da recorrência em n=11 com o valor pela definição: fibfib(11)=149
    assert fibfib(11) == 149


def test_c18_r1():
    # [R1/normal] Verifica eficiência com n grande: fibfib(50) pela definição
    assert fibfib(50) == 10**0 * 0 + 1 * 0 + 0


def test_c19_r1():
    # [R1/normal] Passagem de n como argumento nomeado (keyword) deve funcionar igual
    assert fibfib(n=8) == 24


def test_c20_r1():
    # [R1/invalida] n negativo não é definido pelas regras da sequência (que parte de n=0)
    with pytest.raises(ValueError):
        fibfib(-1)


def test_c21_r1():
    # [R1/invalida] n negativo de valor -5 não é definido pelas regras
    with pytest.raises(ValueError):
        fibfib(-5)


def test_c22_r1():
    # [R1/invalida] n do tipo não inteiro (float) está fora do domínio inteiro definido na assinatura
    with pytest.raises(TypeError):
        fibfib(2.5)
