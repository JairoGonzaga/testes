"""Testes gerados pela condição B (agente) para hef016_count_distinct_characters."""

import math

import pytest

from alvo import count_distinct_characters


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: letras repetidas em caixas diferentes contam como o mesmo caractere (x/X, y/Y, z/Z), resultando em 3 distintos
    assert count_distinct_characters('xyzXYZ') == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'J','e','r','y' são distintos e o 'r' se repete, resultando em 4 distintos
    assert count_distinct_characters('Jerry') == 4


def test_c3_r1():
    # [R1/fronteira] String vazia não contém caracteres, portanto zero caracteres distintos
    assert count_distinct_characters('') == 0


def test_c4_r1():
    # [R1/fronteira] Um único caractere resulta em exatamente 1 caractere distinto
    assert count_distinct_characters('a') == 1


def test_c5_r1():
    # [R1/normal] Todos os caracteres são iguais ignorando caixa ('aAaA'), contando como um único distinto
    assert count_distinct_characters('aAaA') == 1


def test_c6_r1():
    # [R1/normal] Caracteres sem letras repetidos todos distintos entre si (sem caixa envolvida)
    assert count_distinct_characters('abc') == 3


def test_c7_r1():
    # [R1/normal] Maiúsculas e minúsculas de letras diferentes são unificadas mesmo quando todas aparecem em caixa alternada: 'AbCdEf' tem 6 letras sem repetição após normalização
    assert count_distinct_characters('AbCdEf') == 6


def test_c8_r1():
    # [R1/normal] Caracteres não alfabéticos (dígitos, espaços, pontuação) também são contados como caracteres distintos
    assert count_distinct_characters('a1 a1!') == 5
