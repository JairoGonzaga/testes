"""Testes gerados pela condição B (agente) para hef093_encode."""

import math

import pytest

from alvo import encode


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: troca maiúsculas/minúsculas e substitui vogais pela letra duas posições à frente (palavra 'test')
    assert encode('test') == 'TGST'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com espaços e múltiplas palavras, verificando que espaços são preservados e apenas letras são transformadas
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_c3_r1():
    # [R1/normal] Vogal minúscula 'a' é substituída por 'c' (duas posições à frente) e a caixa é invertida, resultando em 'C' maiúsculo
    assert encode('a') == 'C'


def test_c4_r1():
    # [R1/normal] Vogal maiúscula 'A' é trocada para minúscula e substituída pela letra duas posições à frente ('c')
    assert encode('A') == 'c'


def test_c5_r1():
    # [R1/fronteira] Vogal 'u' (última vogal) avança duas posições e passa para 'w'; caixa invertida gera 'W'
    assert encode('u') == 'W'


def test_c6_r1():
    # [R1/fronteira] Vogal 'y' não é vogal segundo a regra usada nos exemplos; apenas troca de caixa é esperada para consoantes, verificando que 'y' vira 'Y'
    assert encode('y') == 'Y'


def test_c7_r1():
    # [R1/normal] Consoante minúscula apenas tem a caixa invertida, sem substituição
    assert encode('b') == 'B'


def test_c8_r1():
    # [R1/normal] Consoante maiúscula apenas tem a caixa invertida, sem substituição
    assert encode('Z') == 'z'


def test_c9_r1():
    # [R1/fronteira] Vogal 'o' avança duas posições para 'q' e a caixa é invertida gerando 'Q'
    assert encode('o') == 'Q'


def test_c10_r1():
    # [R1/fronteira] Entrada vazia deve retornar string vazia
    assert encode('') == ''
