"""Testes gerados pela condição B2 (agente v2) para hef080_is_happy."""

import math

import pytest

from alvo import is_happy


def test_c1_r1():
    # [R1/invalida] String de tamanho 1 não atinge o comprimento mínimo de 3, logo não é feliz (exemplo 'a')
    assert is_happy('a') == False


def test_c2_r1():
    # [R1/invalida] String de tamanho 2 não atinge o comprimento mínimo de 3 (exemplo 'aa')
    assert is_happy('aa') == False


def test_c3_r1():
    # [R1/fronteira] String vazia tem comprimento 0, abaixo do mínimo de 3
    assert is_happy('') == False


def test_c4_r1():
    # [R1/fronteira] Comprimento exatamente 3 com três letras distintas é feliz (limite inferior válido)
    assert is_happy('adb') == True


def test_c5_r1():
    # [R1/normal] Comprimento 4 com todas as letras distintas é feliz (exemplo 'abcd')
    assert is_happy('abcd') == True


def test_c6_r1():
    # [R1/normal] Comprimento maior com todas as letras distintas é feliz
    assert is_happy('abcdefghij') == True


def test_c7_r1():
    # [R1/normal] Três letras iguais consecutivas violam a regra de distinção (exemplo 'aaa')
    assert is_happy('aaa') == False


def test_c8_r1():
    # [R1/normal] Par de letras iguais no início da janela de 3 viola a regra (exemplo 'xyy' com 'y' repetido nas posições 2 e 3)
    assert is_happy('xyy') == False


def test_c9_r1():
    # [R1/normal] Repetição de letras não consecutivas em janelas de 3 viola a regra ('aba' tem 'a' e 'a' na mesma janela)
    assert is_happy('aba') == False


def test_c10_r1():
    # [R1/normal] Par repetido no meio viola a regra: 'abba' tem 'b' 'b' consecutivos na janela 'abb'
    assert is_happy('abba') == False


def test_c11_r1():
    # [R1/normal] Repetição de letras em janelas de 3 viola a regra (exemplo 'aabb')
    assert is_happy('aabb') == False


def test_c12_r1():
    # [R1/fronteira] Letra repetida separada por exatamente duas posições (janela de 3 distinta) mantém feliz: 'abca' tem janelas 'abc' e 'bca', todas distintas
    assert is_happy('abca') == True


def test_c13_r1():
    # [R1/fronteira] Letra repetida na posição 1 e 4 (distância 3) não está na mesma janela de 3 e portanto é feliz: 'abcda'
    assert is_happy('abcda') == True


def test_c14_r1():
    # [R1/normal] Uma única janela de 3 com todas distintas, string de comprimento 3 com letras distintas, é feliz com caracteres variados
    assert is_happy('xyz') == True


def test_c15_r1():
    # [R1/normal] Violação apenas na última janela deve torná-la infeliz: 'abcdcc'
    assert is_happy('abcdcc') == False


def test_c16_r1():
    # [R1/normal] Violação apenas na primeira janela deve torná-la infeliz: 'aabcd'
    assert is_happy('aabcd') == False


def test_c17_r1():
    # [R1/normal] Padrão de repetição com distância 2 em toda a string ('ababab') viola a regra porque cada janela contém repetição
    assert is_happy('ababab') == False


def test_c18_r1():
    # [R1/normal] Sequência longa de letras distintas com violação no meio deve ser infeliz: 'abcdeffghi'
    assert is_happy('abcdeffghi') == False


def test_c19_r1():
    # [R1/normal] Caracteres não alfabéticos são tratados como letras para fins de distinção: '1 2' com espaço distinto e sem repetição na janela
    assert is_happy('1 2') == True


def test_c20_r1():
    # [R1/normal] Caracteres não alfabéticos repetidos em janela de 3 violam a regra ('1_1' tem '1' repetido)
    assert is_happy('1_1') == False


def test_c21_r1():
    # [R1/normal] Letras maiúsculas e minúsculas são caracteres distintos: 'aAa' com 'a' repetido nas posições 1 e 3 viola a regra
    assert is_happy('aAa') == False


def test_c22_r1():
    # [R1/normal] Case-sensitivity: 'aAb' tem todas as letras distintas entre maiúsculas e minúsculas e é feliz
    assert is_happy('aAb') == True
