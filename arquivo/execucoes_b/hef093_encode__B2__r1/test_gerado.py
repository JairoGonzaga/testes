"""Testes gerados pela condição B2 (agente v2) para hef093_encode."""

import math

import pytest

from alvo import encode


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: troca caixa de todas as letras e substitui vogais pela letra 2 posições à frente
    assert encode('test') == 'TGST'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com espaços e múltiplas palavras; espaços permanecem inalterados
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_c3_r1():
    # [R1/normal] String vazia retorna string vazia
    assert encode('') == ''


def test_c4_r1():
    # [R1/normal] Única letra consoante minúscula: apenas troca de caixa
    assert encode('b') == 'B'


def test_c5_r1():
    # [R1/normal] Única consoante maiúscula: apenas troca de caixa para minúscula
    assert encode('Z') == 'z'


def test_c6_r1():
    # [R1/normal] Vogal minúscula 'a' é substituída pela letra 2 posições à frente ('c') e a caixa é trocada para maiúscula
    assert encode('a') == 'C'


def test_c7_r1():
    # [R1/normal] Vogal maiúscula 'A' é substituída por 'C' (2 à frente) e a caixa é trocada para minúscula
    assert encode('A') == 'c'


def test_c8_r1():
    # [R1/normal] Vogal 'e' minúscula: 2 posições à frente é 'g', que vira 'G'
    assert encode('e') == 'G'


def test_c9_r1():
    # [R1/normal] Vogal 'i' minúscula: 2 posições à frente é 'k', que vira 'K'
    assert encode('i') == 'K'


def test_c10_r1():
    # [R1/normal] Vogal 'o' minúscula: 2 posições à frente é 'q', que vira 'Q'
    assert encode('o') == 'Q'


def test_c11_r1():
    # [R1/normal] Vogal 'u' minúscula: 2 posições à frente é 'w', que vira 'W'
    assert encode('u') == 'W'


def test_c12_r1():
    # [R1/normal] Vogal 'E' maiúscula: 'G' minúscula após troca de caixa
    assert encode('E') == 'g'


def test_c13_r1():
    # [R1/normal] Vogal 'U' maiúscula: 'W' minúscula após troca de caixa
    assert encode('U') == 'w'


def test_c14_r1():
    # [R1/fronteira] Vogal 'y' não é vogal: apenas troca de caixa para 'Y'
    assert encode('y') == 'Y'


def test_c15_r1():
    # [R1/fronteira] Consoante 'w' (vizinha da vogal 'u') não é substituída, apenas troca de caixa
    assert encode('w') == 'W'


def test_c16_r1():
    # [R1/fronteira] Consoante 'x' logo após a vogal 'u' não é substituída; apenas troca de caixa
    assert encode('x') == 'X'


def test_c17_r1():
    # [R1/normal] Sequência de vogais todas substituídas e caixa trocada
    assert encode('aeiou') == 'CGKQW'


def test_c18_r1():
    # [R1/normal] Sequência de vogais maiúsculas: substituição e troca de caixa
    assert encode('AEIOU') == 'cgkqw'


def test_c19_r1():
    # [R1/normal] Mistura de maiúsculas e minúsculas com consoantes e vogais
    assert encode('HeLLo') == 'hGllQ'


def test_c20_r1():
    # [R1/normal] Palavra composta apenas por consoantes: somente troca de caixa
    assert encode('rhythm') == 'RHYTHM'


def test_c21_r1():
    # [R1/normal] Vogais repetidas consecutivamente são cada uma substituída
    assert encode('aaa') == 'CCC'


def test_c22_r1():
    # [R1/normal] Caso com espaços múltiplos e pontuação não letra preservada: espaços permanecem
    assert encode('a  e') == 'C  G'


def test_c23_r1():
    # [R1/invalida] Entrada não-string (inteiro) não é tratada pelas regras, que assumem apenas letras
    with pytest.raises(TypeError):
        encode(123)
