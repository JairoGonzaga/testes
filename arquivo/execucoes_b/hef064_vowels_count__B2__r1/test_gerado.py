"""Testes gerados pela condição B2 (agente v2) para hef064_vowels_count."""

import math

import pytest

from alvo import vowels_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: vogais a e e em 'abcde'
    assert vowels_count('abcde') == 2


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com maiúsculas e Y final como vogal
    assert vowels_count('ACEDY') == 3


def test_c3_r1():
    # [R1/normal] String vazia não tem vogais
    assert vowels_count('') == 0


def test_c4_r1():
    # [R1/normal] Palavra composta somente por vogais minúsculas
    assert vowels_count('aeiou') == 5


def test_c5_r1():
    # [R1/normal] Palavra composta somente por vogais maiúsculas
    assert vowels_count('AEIOU') == 5


def test_c6_r1():
    # [R1/normal] Mistura de vogais em caixa alta e baixa
    assert vowels_count('AeIoU') == 5


def test_c7_r1():
    # [R1/normal] Somente consoantes, nenhuma vogal
    assert vowels_count('bcdfg') == 0


def test_c8_r1():
    # [R1/normal] Palavra com vogais repetidas é contada por ocorrência
    assert vowels_count('banana') == 3


def test_c9_r1():
    # [R1/normal] Y no meio da palavra não conta como vogal
    assert vowels_count('yellow') == 1


def test_c10_r1():
    # [R1/normal] Y no meio não conta; apenas as vogais explícitas
    assert vowels_count('python') == 1


def test_c11_r1():
    # [R1/fronteira] Y isolado no final: palavra só com 'y' é contada como vogal
    assert vowels_count('y') == 1


def test_c12_r1():
    # [R1/fronteira] Y maiúsculo no final é contado como vogal
    assert vowels_count('DAY') == 2


def test_c13_r1():
    # [R1/fronteira] Y no final de palavra com outras consoantes
    assert vowels_count('rhythmy') == 1


def test_c14_r1():
    # [R1/fronteira] Y no final mas antecedido de vogal, contado junto com a vogal
    assert vowels_count('enjoy') == 3


def test_c15_r1():
    # [R1/fronteira] Y no final de palavra, sem outras vogais: 'sky'
    assert vowels_count('sky') == 1


def test_c16_r1():
    # [R1/fronteira] Y logo antes do fim não é final: 'yes' tem apenas o e
    assert vowels_count('yes') == 1


def test_c17_r1():
    # [R1/fronteira] Palavra formada só por Y: Y no final é contado, o do início não é final
    assert vowels_count('yy') == 1


def test_c18_r1():
    # [R1/fronteira] Vogal exatamente na última posição da palavra
    assert vowels_count('tree') == 2


def test_c19_r1():
    # [R1/fronteira] Vogal exatamente na primeira posição da palavra
    assert vowels_count('apple') == 2


def test_c20_r1():
    # [R1/normal] Palavra longa com várias vogais e Y final
    assert vowels_count('Supercalifragilisticexpialidocious') == 16


def test_c21_r1():
    # [R1/normal] Caracteres não alfabéticos não são vogais
    assert vowels_count('123 !@#') == 0


def test_c22_r1():
    # [R1/invalida] Entrada que não é string deve gerar erro de tipo
    with pytest.raises(TypeError):
        vowels_count(123)
