"""Testes gerados pela condição B2 (agente v2) para hef016_count_distinct_characters."""

import math

import pytest

from alvo import count_distinct_characters


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: letras maiúsculas e minúsculas contam como o mesmo caractere (x/X, y/Y, z/Z), resultando em 3 distintos
    assert count_distinct_characters('xyzXYZ') == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'Jerry' tem J, e, r, y (r aparece duas vezes), resultando em 4 distintos
    assert count_distinct_characters('Jerry') == 4


def test_c3_r1():
    # [R1/fronteira] String vazia não possui caracteres, logo 0 distintos
    assert count_distinct_characters('') == 0


def test_c4_r1():
    # [R1/fronteira] Um único caractere resulta em 1 distinto
    assert count_distinct_characters('a') == 1


def test_c5_r1():
    # [R1/fronteira] Um único caractere maiúsculo resulta em 1 distinto
    assert count_distinct_characters('Z') == 1


def test_c6_r1():
    # [R1/normal] Todos os caracteres iguais contam como um único distinto
    assert count_distinct_characters('aaaaaa') == 1


def test_c7_r1():
    # [R1/normal] Mesma letra em caixas diferentes ('aA') conta como um único distinto
    assert count_distinct_characters('aA') == 1


def test_c8_r1():
    # [R1/normal] Caracteres todos distintos e sem repetição de caixa: cada um conta
    assert count_distinct_characters('abcdef') == 6


def test_c9_r1():
    # [R1/normal] Alfabeto minúsculo completo com maiúsculas repetidas resulta em 26
    assert count_distinct_characters('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ') == 26


def test_c10_r1():
    # [R1/normal] Palavra com letras repetidas em caixas mistas: 'Mississippi' tem m, i, s, p (case-insensitive)
    assert count_distinct_characters('Mississippi') == 4


def test_c11_r1():
    # [R1/normal] Espaços são caracteres e contam como distintos quando presentes
    assert count_distinct_characters('a b') == 3


def test_c12_r1():
    # [R1/normal] Múltiplos espaços consecutivos contam como um único caractere distinto
    assert count_distinct_characters('a   a') == 2


def test_c13_r1():
    # [R1/normal] Dígitos são caracteres e são contados como distintos
    assert count_distinct_characters('1122334') == 4


def test_c14_r1():
    # [R1/normal] Pontuação é contada como caractere distinto
    assert count_distinct_characters('!!??.,') == 4


def test_c15_r1():
    # [R1/normal] Mistura de letras, dígitos e símbolos com repetições
    assert count_distinct_characters('a1B2c3!a1') == 7


def test_c16_r1():
    # [R1/normal] Letras acentuadas são caracteres distintos das não acentuadas
    assert count_distinct_characters('aáà') == 3


def test_c17_r1():
    # [R1/normal] Letra acentuada maiúscula e minúscula equivalentes (Á/á) contam como um distinto
    assert count_distinct_characters('áÁ') == 1


def test_c18_r1():
    # [R1/normal] String apenas com espaços: o espaço é um único caractere distinto
    assert count_distinct_characters('     ') == 1


def test_c19_r1():
    # [R1/normal] Palavra palindrômica com letras repetidas: 'Racecar' tem r, a, c, e (case-insensitive)
    assert count_distinct_characters('Racecar') == 4


def test_c20_r1():
    # [R1/normal] Caso de caixa alta e baixa com letras repetidas: 'AaBbCc' contém 3 letras distintas
    assert count_distinct_characters('AaBbCc') == 3


def test_c21_r1():
    # [R1/normal] Entrada longa com muitas repetições: apenas 2 caracteres distintos
    assert count_distinct_characters('ab') == 2


def test_c22_r1():
    # [R1/invalida] Entrada não-string (None) não é coberta pelas regras; não há comportamento definido, portanto caso omitido
    with pytest.raises(TypeError):
        count_distinct_characters(None)
