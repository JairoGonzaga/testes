"""Testes gerados pela condição B (agente) para hef130_tri."""

import math

import pytest

from alvo import tri


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: tri(3) deve retornar [1, 3, 2, 8]
    assert tri(3) == [1, 3, 2, 8]


def test_c2_r1():
    # [R1/fronteira] n = 0 deve retornar a lista com apenas o primeiro termo, tri(0) = 1 (0 é par: 1 + 0/2)
    assert tri(0) == [1]


def test_c3_r1():
    # [R1/normal] n = 1 deve retornar os dois primeiros termos [1, 3], com tri(1) = 3 dado pela definição
    assert tri(1) == [1, 3]


def test_c4_r1():
    # [R1/normal] n = 2 deve retornar [1, 3, 2], com tri(2) = 1 + 2/2 = 2
    assert tri(2) == [1, 3, 2]


def test_c5_r1():
    # [R1/normal] n = 4 deve incluir tri(4) = 1 + 4/2 = 3 como último elemento
    assert tri(4) == [1, 3, 2, 8, 3]


def test_c6_r1():
    # [R1/normal] Termos ímpares seguem tri(n) = tri(n-1) + tri(n-2) + tri(n+1); tri(5) = tri(4) + tri(3) + tri(6) = 3 + 8 + 4 = 15 com tri(6) = 1 + 6/2 = 4
    assert tri(5) == [1, 3, 2, 8, 3, 15]


def test_c7_r1():
    # [R1/normal] A lista retornada tem exatamente n + 1 elementos
    assert tri(6) == [1, 3, 2, 8, 3, 15, 4]


def test_c8_r1():
    # [R1/invalida] Entrada negativa está fora do domínio (a especificação exige inteiro não negativo); não se define retorno válido
    with pytest.raises(ValueError):
        tri(-1)
