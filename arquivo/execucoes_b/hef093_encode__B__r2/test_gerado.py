"""Testes gerados pela condição B (agente) para hef093_encode."""

import math

import pytest

from alvo import encode


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: troca de caixa e substituição de vogais pela letra duas posições à frente (todas as letras minúsculas no exemplo 'test')
    assert encode('test') == 'TGST'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com espaços e múltiplas palavras: espaços preservados, letras com troca de caixa e vogais substituídas
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_c3_r1():
    # [R1/normal] Vogal maiúscula é substituída pela letra duas posições à frente e o resultado é minúsculo, pois a caixa original era maiúscula
    assert encode('A') == 'c'


def test_c4_r1():
    # [R1/normal] Consoante minúscula apenas troca de caixa, sem substituição
    assert encode('b') == 'B'


def test_c5_r1():
    # [R1/normal] Consoante maiúscula apenas troca de caixa, sem substituição
    assert encode('B') == 'b'


def test_c6_r1():
    # [R1/fronteira] Vogal 'u' avança duas posições e dá 'w', ultrapassando o fim das vogais
    assert encode('u') == 'W'


def test_c7_r1():
    # [R1/fronteira] Vogal 'y' não é vogal segundo a regra (apenas aeiou), portanto só troca de caixa
    assert encode('y') == 'Y'


def test_c8_r1():
    # [R1/fronteira] Vogal 'o' avança duas posições e dá 'q'
    assert encode('o') == 'Q'


def test_c9_r1():
    # [R1/fronteira] Vogal 'e' avança duas posições e dá 'g'
    assert encode('e') == 'G'


def test_c10_r1():
    # [R1/fronteira] Vogal 'i' avança duas posições e dá 'k'
    assert encode('i') == 'K'


def test_c11_r1():
    # [R1/fronteira] Vogal maiúscula 'U' gera 'w' minúsculo
    assert encode('U') == 'w'


def test_c12_r1():
    # [R1/fronteira] String vazia retorna string vazia
    assert encode('') == ''
