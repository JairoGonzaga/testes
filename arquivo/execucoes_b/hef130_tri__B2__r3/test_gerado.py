"""Testes gerados pela condição B2 (agente v2) para hef130_tri."""

import math

import pytest

from alvo import tri


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: tri(3) deve retornar [1, 3, 2, 8]
    assert tri(3) == [1, 3, 2, 8]


def test_c2_r1():
    # [R1/fronteira] n = 0: a lista deve conter apenas o primeiro termo, tri(0) = 1 + 0/2 = 1
    assert tri(0) == [1]


def test_c3_r1():
    # [R1/fronteira] n = 1: primeiros n+1 = 2 termos, tri(0)=1 e tri(1)=3
    assert tri(1) == [1, 3]


def test_c4_r1():
    # [R1/normal] n = 2: tri(2) = 1 + 2/2 = 2
    assert tri(2) == [1, 3, 2]


def test_c5_r1():
    # [R1/normal] n = 4: tri(4) = 1 + 4/2 = 3, tri(3) = 2 + 3 + 3 = 8 (valores do exemplo da docstring)
    assert tri(4) == [1, 3, 2, 8, 3]


def test_c6_r1():
    # [R1/normal] n = 5: tri(5) = tri(4) + tri(3) + tri(6) requer tri(6) = 1 + 6/2 = 4; logo tri(5) = 3 + 8 + 4 = 15
    assert tri(5) == [1, 3, 2, 8, 3, 15]


def test_c7_r1():
    # [R1/normal] n = 6: tri(6) = 1 + 6/2 = 4
    assert tri(6) == [1, 3, 2, 8, 3, 15, 4]


def test_c8_r1():
    # [R1/normal] Caso par geral: tri(8) = 1 + 8/2 = 5 (verifica o último termo da lista para n = 8)
    assert tri(8) == [1, 3, 2, 8, 3, 15, 4, 24, 5]


def test_c9_r1():
    # [R1/normal] Lista retornada tem exatamente n + 1 elementos para n = 10
    assert tri(10) == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6]


def test_c10_r1():
    # [R1/normal] Termo ímpar tri(7) = tri(6) + tri(5) + tri(8) = 4 + 15 + 5 = 24 (verifica ímpar a partir de valores já conhecidos)
    assert tri(7) == [1, 3, 2, 8, 3, 15, 4, 24]


def test_c11_r1():
    # [R1/normal] Tipo de retorno é lista (conforme exemplo tri(3) = [1, 3, 2, 8])
    assert tri(3) == [1, 3, 2, 8]


def test_c12_r1():
    # [R1/normal] Primeiro termo da sequência é sempre 1 quando n >= 0 (tri(0) = 1 + 0/2)
    assert tri(12) == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48, 7]


def test_c13_r1():
    # [R1/normal] Segundo termo da sequência é 3 (tri(1) = 3) para n >= 1
    assert tri(11) == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48]


def test_c14_r1():
    # [R1/invalida] n negativo não é entrada válida (a especificação exige inteiro não negativo)
    with pytest.raises(ValueError):
        tri(-1)


def test_c15_r1():
    # [R1/invalida] n negativo de maior magnitude não é entrada válida
    with pytest.raises(ValueError):
        tri(-5)


def test_c16_r1():
    # [R1/fronteira] Menor entrada não negativa com termo ímpar alto: n = 9 exige tri(10) = 6 e tri(8) = 5 para compor tri(9) = 35
    assert tri(9) == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35]


def test_c17_r1():
    # [R1/normal] Caso ímpar com n = 13 após a faixa já testada: tri(13) = tri(12) + tri(11) + tri(14) = 7 + 48 + 8 = 63, com tri(14) = 8
    assert tri(13) == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48, 7, 63]


def test_c18_r1():
    # [R1/normal] Entrada ímpar com n = 15 verificando a composição completa da lista, cujo último termo ímpar é tri(15)
    assert tri(15) == [1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6, 48, 7, 63, 8, 80]


def test_c19_r1():
    # [R1/invalida] Tipo não inteiro: n como float não é entrada prevista pela especificação de inteiro não negativo
    with pytest.raises(TypeError):
        tri(2.5)


def test_c20_r1():
    # [R1/invalida] Tipo não numérico: n como string não é entrada válida para a sequência
    with pytest.raises(TypeError):
        tri('3')
