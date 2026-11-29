"""Testes gerados pela condição B2 (agente v2) para hef016_count_distinct_characters."""

import math

import pytest

from alvo import count_distinct_characters


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: letras maiúsculas e minúsculas contam como o mesmo caractere (xyzXYZ tem 3 distintos)
    assert count_distinct_characters('xyzXYZ') == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'Jerry' tem J, e, r, y (r aparece duas vezes)
    assert count_distinct_characters('Jerry') == 4


def test_c3_r1():
    # [R1/fronteira] String vazia não possui caracteres, resultado zero
    assert count_distinct_characters('') == 0


def test_c4_r1():
    # [R1/fronteira] Um único caractere resulta em 1
    assert count_distinct_characters('a') == 1


def test_c5_r1():
    # [R1/fronteira] Um único caractere maiúsculo resulta em 1
    assert count_distinct_characters('Z') == 1


def test_c6_r1():
    # [R1/normal] Todos os caracteres repetidos iguais resultam em 1
    assert count_distinct_characters('aaaaaa') == 1


def test_c7_r1():
    # [R1/normal] Caracteres todos distintos e minúsculos
    assert count_distinct_characters('abcdef') == 6


def test_c8_r1():
    # [R1/normal] Caracteres todos distintos com mistura de maiúsculas e minúsculas do mesmo conjunto
    assert count_distinct_characters('AbCdEf') == 6


def test_c9_r1():
    # [R1/normal] Mesma letra em caixa alta e baixa conta como um só caractere
    assert count_distinct_characters('aA') == 1


def test_c10_r1():
    # [R1/normal] Múltiplas repetições com diferentes capitalizações da mesma letra
    assert count_distinct_characters('aAaAbBbB') == 2


def test_c11_r1():
    # [R1/normal] Palavra com letras repetidas em caixas diferentes
    assert count_distinct_characters('Mississippi') == 4


def test_c12_r1():
    # [R1/normal] Caracteres numéricos são contados como distintos
    assert count_distinct_characters('1122334455') == 5


def test_c13_r1():
    # [R1/normal] Dígitos e letras contam juntos como caracteres distintos
    assert count_distinct_characters('a1a1b2') == 4


def test_c14_r1():
    # [R1/normal] Espaço é um caractere e conta como distinto
    assert count_distinct_characters('a a') == 2


def test_c15_r1():
    # [R1/normal] Pontuação é contada como caractere distinto
    assert count_distinct_characters('a,b.c!') == 5


def test_c16_r1():
    # [R1/normal] Caracteres acentuados em minúscula e maiúscula contam como o mesmo
    assert count_distinct_characters('éÉ') == 1


def test_c17_r1():
    # [R1/normal] Espaços repetidos contam como um único caractere distinto
    assert count_distinct_characters('   ') == 1


def test_c18_r1():
    # [R1/normal] Alfabeto completo em minúsculas resulta em 26
    assert count_distinct_characters('abcdefghijklmnopqrstuvwxyz') == 26


def test_c19_r1():
    # [R1/normal] Alfabeto completo em maiúsculas resulta em 26
    assert count_distinct_characters('ABCDEFGHIJKLMNOPQRSTUVWXYZ') == 26


def test_c20_r1():
    # [R1/normal] Alfabeto em minúsculas e maiúsculas juntos ainda resulta em 26
    assert count_distinct_characters('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ') == 26


def test_c21_r1():
    # [R1/invalida] Entrada que não é string (inteiro) deve gerar exceção de tipo
    with pytest.raises(TypeError):
        count_distinct_characters(123)


def test_c22_r1():
    # [R1/invalida] Entrada None deve gerar exceção de tipo
    with pytest.raises(TypeError):
        count_distinct_characters(None)
