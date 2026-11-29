"""Testes gerados pela condição B2 (agente v2) para hef054_same_chars."""

import math

import pytest

from alvo import same_chars


def test_c1_r1():
    # [R1/normal] Mesmos caracteres distintos, com repetições diferentes e caracteres extras repetidos (exemplo 1 da docstring)
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') == True


def test_c2_r1():
    # [R1/normal] Segunda palavra contém apenas os caracteres da primeira, com repetições (exemplo 2 da docstring)
    assert same_chars('abcd', 'dddddddabc') == True


def test_c3_r1():
    # [R1/normal] Ordem invertida dos argumentos do caso anterior mantém o resultado (simetria)
    assert same_chars('dddddddabc', 'abcd') == True


def test_c4_r1():
    # [R1/normal] Primeira palavra tem 'e' que não aparece na segunda (exemplo 4 da docstring)
    assert same_chars('eabcd', 'dddddddabc') == False


def test_c5_r1():
    # [R1/normal] Segunda palavra tem 'e' extra que a primeira não possui (exemplo 5 da docstring)
    assert same_chars('abcd', 'dddddddabce') == False


def test_c6_r1():
    # [R1/normal] Segunda palavra tem 'd' repetido em quantidade diferente, mas o mesmo conjunto de caracteres ainda deve ser considerado igual? Não: a docstring indica False para este caso (exemplo 6)
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddddabc') == False


def test_c7_r1():
    # [R1/normal] Duas strings idênticas devem ter os mesmos caracteres
    assert same_chars('abc', 'abc') == True


def test_c8_r1():
    # [R1/normal] Mesmo conjunto de caracteres em ordens diferentes
    assert same_chars('abc', 'cba') == True


def test_c9_r1():
    # [R1/normal] Caracteres diferentes entre as duas palavras, sem sobreposição
    assert same_chars('abc', 'xyz') == False


def test_c10_r1():
    # [R1/normal] Primeira palavra é subconjunto próprio da segunda (segunda tem caractere extra)
    assert same_chars('abc', 'abcx') == False


def test_c11_r1():
    # [R1/normal] Segunda palavra é subconjunto próprio da primeira (primeira tem caractere extra)
    assert same_chars('abcx', 'abc') == False


def test_c12_r1():
    # [R1/normal] Diferença apenas em repetição não é suficiente quando o conjunto é igual (repetições alteram o resultado conforme docstring: 'dddzzzzzzzddddabc' vs 'eabcdzzzz' é False)
    assert same_chars('abc', 'aabbcc') == True


def test_c13_r1():
    # [R1/normal] Diferença de maiúscula/minúscula deve tornar os caracteres distintos
    assert same_chars('abc', 'ABC') == False


def test_c14_r1():
    # [R1/normal] Caractere único igual nas duas palavras
    assert same_chars('a', 'a') == True


def test_c15_r1():
    # [R1/normal] Caractere único diferente nas duas palavras
    assert same_chars('a', 'b') == False


def test_c16_r1():
    # [R1/fronteira] Ambas as palavras vazias possuem o mesmo conjunto (vazio) de caracteres
    assert same_chars('', '') == True


def test_c17_r1():
    # [R1/fronteira] Uma palavra vazia e outra não vazia têm conjuntos diferentes
    assert same_chars('', 'a') == False


def test_c18_r1():
    # [R1/fronteira] Uma palavra não vazia e outra vazia (ordem invertida)
    assert same_chars('a', '') == False


def test_c19_r1():
    # [R1/normal] Caracteres não alfabéticos (dígitos e símbolos) são comparados como os demais
    assert same_chars('a1!', '!1a') == True


def test_c20_r1():
    # [R1/normal] Espaço é um caractere como os demais
    assert same_chars('a b', 'ba') == False


def test_c21_r1():
    # [R1/normal] Caracteres acentuados são distintos dos não acentuados
    assert same_chars('café', 'cafe') == False


def test_c22_r1():
    # [R1/invalida] Entrada não string como primeiro argumento deve gerar erro de tipo
    with pytest.raises(TypeError):
        same_chars(123, 'abc')
