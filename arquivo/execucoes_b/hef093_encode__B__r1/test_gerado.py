"""Testes gerados pela condição B (agente) para hef093_encode."""

import math

import pytest

from alvo import encode


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'test' inverte maiúsculas/minúsculas e troca vogais por 2 posições à frente (e->g, e->g)
    assert encode('test') == 'TGST'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com espaços e múltiplas palavras: espaços preservados, letras invertidas e vogais substituídas
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_c3_r1():
    # [R1/normal] Apenas uma vogal minúscula 'a' deve ser trocada por 'c' (a+2) e a caixa invertida para maiúscula
    assert encode('a') == 'C'


def test_c4_r1():
    # [R1/normal] Consoante minúscula apenas troca de caixa, sem substituição
    assert encode('b') == 'B'


def test_c5_r1():
    # [R1/normal] Consoante maiúscula apenas troca de caixa para minúscula
    assert encode('Z') == 'z'


def test_c6_r1():
    # [R1/normal] Vogal maiúscula 'A' vira minúscula e é substituída pela letra 2 posições à frente ('C' -> 'c')
    assert encode('A') == 'c'


def test_c7_r1():
    # [R1/fronteira] Vogal 'u' avança duas posições e passa por 'z' sem envolver; 'u' -> 'w' e caixa invertida para 'W'
    assert encode('u') == 'W'


def test_c8_r1():
    # [R1/fronteira] Vogal 'o' tem substituto 'q' (o+2) e caixa invertida para 'Q'
    assert encode('o') == 'Q'


def test_c9_r1():
    # [R1/fronteira] Consoante 'y' (não é vogal) somente troca caixa, sem deslocamento
    assert encode('y') == 'Y'


def test_c10_r1():
    # [R1/fronteira] Vogais maiúsculas e minúsculas são todas substituídas por suas letras deslocadas e com caixa invertida ('AEIOUaeiou')
    assert encode('AEIOUaeiou') == 'caegiqcegiq'


def test_c11_r1():
    # [R1/fronteira] String vazia retorna string vazia
    assert encode('') == ''


def test_c12_r1():
    # [R1/fronteira] Mensagem somente com vogais em caixa mista 'eE' produz resultado com caixa invertida e substituição
    assert encode('eE') == 'Gg'
