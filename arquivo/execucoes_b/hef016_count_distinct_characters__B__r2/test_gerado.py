"""Testes gerados pela condição B (agente) para hef016_count_distinct_characters."""

import math

import pytest

from alvo import count_distinct_characters


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: caracteres distintos ignorando caixa em 'xyzXYZ' (x, y, z)
    assert count_distinct_characters('xyzXYZ') == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'Jerry' possui j, e, r, y distintos ignorando caixa
    assert count_distinct_characters('Jerry') == 4


def test_c3_r1():
    # [R1/fronteira] String vazia não contém caracteres distintos
    assert count_distinct_characters('') == 0


def test_c4_r1():
    # [R1/fronteira] String com um único caractere resulta em 1
    assert count_distinct_characters('a') == 1


def test_c5_r1():
    # [R1/normal] Caracteres repetidos contam uma única vez
    assert count_distinct_characters('aaaa') == 1


def test_c6_r1():
    # [R1/normal] Maiúsculas e minúsculas do mesmo caractere são considerados iguais
    assert count_distinct_characters('aA') == 1


def test_c7_r1():
    # [R1/normal] Todas as letras do alfabeto em caixa mista somam 26 distintos
    assert count_distinct_characters('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ') == 26


def test_c8_r1():
    # [R1/normal] Espaços e símbolos também são caracteres e contam como distintos
    assert count_distinct_characters('a b!') == 4


def test_c9_r1():
    # [R1/normal] Dígitos são caracteres válidos para contagem
    assert count_distinct_characters('1122334') == 4


def test_c10_r1():
    # [R1/invalida] Entrada não-string (None) não é uma string válida para a função
    with pytest.raises(TypeError):
        count_distinct_characters(None)
