"""Testes gerados pela condição B (agente) para hef137_compare_one."""

import math

import pytest

from alvo import compare_one


def test_c1_r1():
    # [R1/normal] Inteiro menor que float retorna o float maior
    assert compare_one(1, 2.5) == pytest.approx(2.5)


def test_c2_r1():
    # [R1/normal] Inteiro vs string com vírgula decimal retorna a string maior, preservando o tipo
    assert compare_one(1, '2,3') == '2,3'


def test_c3_r1():
    # [R1/normal] Duas strings numéricas: retorna a maior, preservando o tipo string
    assert compare_one('5,1', '6') == '6'


def test_c4_r1():
    # [R1/normal] String representando número igual ao inteiro retorna None (valores iguais)
    assert compare_one('1', 1) == None


def test_c5_r1():
    # [R1/normal] Inteiros diferentes: retorna o maior no seu tipo original
    assert compare_one(3, 7) == 7


def test_c6_r1():
    # [R1/normal] Inteiro maior que o outro inteiro retorna o primeiro argumento
    assert compare_one(9, 4) == 9


def test_c7_r1():
    # [R1/normal] Floats diferentes: retorna o maior
    assert compare_one(1.5, 2.25) == pytest.approx(2.25)


def test_c8_r1():
    # [R1/normal] Strings com ponto decimal são comparadas numericamente e a maior é retornada como string
    assert compare_one('1.5', '1.25') == '1.5'


def test_c9_r1():
    # [R1/normal] Vírgula e ponto como separador decimal são equivalentes na comparação de strings
    assert compare_one('2,5', '2.5') == None


def test_c10_r1():
    # [R1/normal] Float igual a inteiro retorna None
    assert compare_one(2, 2.0) == None


def test_c11_r1():
    # [R1/normal] Mesmo inteiro nos dois argumentos retorna None
    assert compare_one(5, 5) == None


def test_c12_r1():
    # [R1/normal] Mesma string nos dois argumentos retorna None
    assert compare_one('3,5', '3,5') == None


def test_c13_r1():
    # [R1/normal] Float maior que string inteira retorna o float
    assert compare_one(4.5, '4') == pytest.approx(4.5)


def test_c14_r1():
    # [R1/fronteira] Números negativos: retorna o maior (menos negativo)
    assert compare_one(-3, -1) == -1


def test_c15_r1():
    # [R1/fronteira] Comparação entre zero e número negativo
    assert compare_one(0, -0.5) == 0


def test_c16_r1():
    # [R1/fronteira] String negativa com vírgula versus inteiro positivo
    assert compare_one('-2,5', 1) == 1


def test_c17_r1():
    # [R1/fronteira] Valores muito próximos como strings com vírgula
    assert compare_one('0,001', '0,0011') == '0,0011'


def test_c18_r1():
    # [R1/fronteira] Inteiro grande (além de 2^53) comparado com float menor preserva precisão
    assert compare_one(10**30, 1.0) == 10**30


def test_c19_r1():
    # [R1/fronteira] Strings de mesmo valor numérico com representações diferentes (zeros à esquerda) retornam None
    assert compare_one('01', '1') == None


def test_c20_r1():
    # [R1/invalida] String que não representa número real deve gerar erro
    with pytest.raises(ValueError):
        compare_one('abc', 1)
