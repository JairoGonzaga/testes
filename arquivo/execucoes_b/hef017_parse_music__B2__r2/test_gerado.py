"""Testes gerados pela condição B2 (agente v2) para hef017_parse_music."""

import math

import pytest

from alvo import parse_music


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: mistura de todas as figuras
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_c2_r1():
    # [R1/normal] Única figura 'o' (semibreve) produz 4 tempos
    assert parse_music('o') == [4]


def test_c3_r1():
    # [R1/normal] Única figura 'o|' (mínima) produz 2 tempos
    assert parse_music('o|') == [2]


def test_c4_r1():
    # [R1/normal] Única figura '.|' (semínima) produz 1 tempo
    assert parse_music('.|') == [1]


def test_c5_r1():
    # [R1/normal] Somente semibreves consecutivas
    assert parse_music('o o o') == [4, 4, 4]


def test_c6_r1():
    # [R1/normal] Somente mínimas consecutivas
    assert parse_music('o| o| o|') == [2, 2, 2]


def test_c7_r1():
    # [R1/normal] Somente semínimas consecutivas
    assert parse_music('.| .| .| .|') == [1, 1, 1, 1]


def test_c8_r1():
    # [R1/normal] Sequência alternando semibreve e semínima
    assert parse_music('o .| o .|') == [4, 1, 4, 1]


def test_c9_r1():
    # [R1/normal] Sequência alternando mínima e semínima
    assert parse_music('o| .| o| .|') == [2, 1, 2, 1]


def test_c10_r1():
    # [R1/normal] Ordem preservada: semínima antes de semibreve
    assert parse_music('.| o') == [1, 4]


def test_c11_r1():
    # [R1/normal] Ordem preservada: mínima antes de semínima
    assert parse_music('o| .|') == [2, 1]


def test_c12_r1():
    # [R1/normal] Ordem preservada com as três figuras em sequência
    assert parse_music('.| o| o') == [1, 2, 4]


def test_c13_r1():
    # [R1/normal] Sequência com todas as figuras repetidas em ordem variada
    assert parse_music('o| o o| .| o .| o| o') == [2, 4, 2, 1, 4, 1, 2, 4]


def test_c14_r1():
    # [R1/normal] Espaços múltiplos entre figuras não alteram o resultado
    assert parse_music('o   o|    .|') == [4, 2, 1]


def test_c15_r1():
    # [R1/fronteira] Entrada vazia produz lista vazia (nenhuma figura)
    assert parse_music('') == []


def test_c16_r1():
    # [R1/fronteira] Entrada somente com espaços produz lista vazia
    assert parse_music('   ') == []


def test_c17_r1():
    # [R1/fronteira] Valor de cada figura no limite inferior (semínima, 1 tempo) em sequência longa
    assert parse_music('.| .| .| .| .| .| .| .| .| .|') == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]


def test_c18_r1():
    # [R1/fronteira] Diferença de um tempo entre mínima e semínima: 'o|' não é confundida com '.|'
    assert parse_music('o| .|') == [2, 1]


def test_c19_r1():
    # [R1/fronteira] 'o' sem barra é semibreve (4), e não é confundida com 'o|' (2) quando seguida de espaço
    assert parse_music('o o|') == [4, 2]


def test_c20_r1():
    # [R1/fronteira] Sequência longa de semibreves no limite de tamanho do exemplo (10 figuras)
    assert parse_music('o o o o o o o o o o') == [4, 4, 4, 4, 4, 4, 4, 4, 4, 4]


def test_c21_r1():
    # [R1/invalida] Símbolo que não pertence à legenda deve gerar erro
    with pytest.raises(ValueError):
        parse_music('x')


def test_c22_r1():
    # [R1/invalida] Figura desconhecida no meio da sequência deve gerar erro
    with pytest.raises(ValueError):
        parse_music('o x| .|')
