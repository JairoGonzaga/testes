"""Testes gerados pela condição B2 (agente v2) para hef093_encode."""

import math

import pytest

from alvo import encode


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: troca caixa e substitui vogais (e->g, t->... sem vogal) em 'test'
    assert encode('test') == 'TGST'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com espaços e múltiplas palavras
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_c3_r1():
    # [R1/normal] String vazia retorna string vazia
    assert encode('') == ''


def test_c4_r1():
    # [R1/normal] Uma única consoante minúscula tem apenas a caixa trocada
    assert encode('b') == 'B'


def test_c5_r1():
    # [R1/normal] Uma única consoante maiúscula tem apenas a caixa trocada
    assert encode('B') == 'b'


def test_c6_r1():
    # [R1/normal] Vogal minúscula 'a' é substituída pela letra 2 posições à frente ('c') e tem caixa trocada ('C')
    assert encode('a') == 'C'


def test_c7_r1():
    # [R1/normal] Vogal maiúscula 'A' vira 'C' minúscula (troca de caixa após substituição)
    assert encode('A') == 'c'


def test_c8_r1():
    # [R1/normal] Vogal 'e' minúscula vira 'G' maiúscula
    assert encode('e') == 'G'


def test_c9_r1():
    # [R1/normal] Vogal 'E' maiúscula vira 'g' minúscula
    assert encode('E') == 'g'


def test_c10_r1():
    # [R1/fronteira] Vogal 'u' (última vogal): 2 posições à frente é 'w', com caixa trocada vira 'W'
    assert encode('u') == 'W'


def test_c11_r1():
    # [R1/fronteira] Vogal 'U' maiúscula: 2 posições à frente é 'W', com caixa trocada vira 'w'
    assert encode('U') == 'w'


def test_c12_r1():
    # [R1/fronteira] Vogal 'o' (uma das vogais do meio do alfabeto): 2 posições à frente é 'q', maiúscula 'Q'
    assert encode('o') == 'Q'


def test_c13_r1():
    # [R1/fronteira] Vogal 'i' minúscula: 2 posições à frente é 'k', maiúscula 'K'
    assert encode('i') == 'K'


def test_c14_r1():
    # [R1/normal] Consoante 'x' não é vogal: apenas troca caixa para 'X'
    assert encode('x') == 'X'


def test_c15_r1():
    # [R1/normal] Consoante 'Z' não é vogal: apenas troca caixa para 'z'
    assert encode('Z') == 'z'


def test_c16_r1():
    # [R1/normal] Palavra só com vogais minúsculas 'aeiou'
    assert encode('aeiou') == 'CGKQW'


def test_c17_r1():
    # [R1/normal] Palavra só com vogais maiúsculas 'AEIOU'
    assert encode('AEIOU') == 'cgkqw'


def test_c18_r1():
    # [R1/normal] Mistura de caixas em palavra com vogais e consoantes: 'Python'
    assert encode('Python') == 'pYTHON'


def test_c19_r1():
    # [R1/normal] Palavra com vogal repetida 'banana'
    assert encode('banana') == 'BCNCNC'


def test_c20_r1():
    # [R1/normal] Espaços são preservados e não são alterados
    assert encode('  a  ') == '  C  '


def test_c21_r1():
    # [R1/invalida] Entrada não-string (inteiro) não é tratada pela especificação de letras
    with pytest.raises(TypeError):
        encode(123)
