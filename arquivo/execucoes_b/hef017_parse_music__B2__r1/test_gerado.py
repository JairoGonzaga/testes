"""Testes gerados pela condição B2 (agente v2) para hef017_parse_music."""

import math

import pytest

from alvo import parse_music


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: mistura de whole, half e quarter notes
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_c2_r1():
    # [R1/normal] Única nota whole note ('o') dura quatro batidas
    assert parse_music('o') == [4]


def test_c3_r1():
    # [R1/normal] Única half note ('o|') dura duas batidas
    assert parse_music('o|') == [2]


def test_c4_r1():
    # [R1/normal] Única quarter note ('.|') dura uma batida
    assert parse_music('.|') == [1]


def test_c5_r1():
    # [R1/normal] Somente whole notes separadas por espaço
    assert parse_music('o o o') == [4, 4, 4]


def test_c6_r1():
    # [R1/normal] Somente half notes separadas por espaço
    assert parse_music('o| o| o|') == [2, 2, 2]


def test_c7_r1():
    # [R1/normal] Somente quarter notes separadas por espaço
    assert parse_music('.| .| .| .|') == [1, 1, 1, 1]


def test_c8_r1():
    # [R1/normal] Sequência alternando whole e quarter notes
    assert parse_music('o .| o .|') == [4, 1, 4, 1]


def test_c9_r1():
    # [R1/normal] Sequência alternando half e quarter notes
    assert parse_music('o| .| o| .|') == [2, 1, 2, 1]


def test_c10_r1():
    # [R1/normal] Sequência com as três figuras na ordem whole, half, quarter
    assert parse_music('o o| .|') == [4, 2, 1]


def test_c11_r1():
    # [R1/normal] Ordem invertida: quarter, half, whole
    assert parse_music('.| o| o') == [1, 2, 4]


def test_c12_r1():
    # [R1/normal] Sequência longa de quarter notes repetidas
    assert parse_music('.| .| .| .| .| .| .| .| .| .|') == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]


def test_c13_r1():
    # [R1/normal] Compassos típicos de 4/4 com as três figuras misturadas
    assert parse_music('o| .| .| o o .| .| o|') == [2, 1, 1, 4, 4, 1, 1, 2]


def test_c14_r1():
    # [R1/normal] Duas whole notes consecutivas
    assert parse_music('o o') == [4, 4]


def test_c15_r1():
    # [R1/normal] Duas half notes consecutivas
    assert parse_music('o| o|') == [2, 2]


def test_c16_r1():
    # [R1/normal] Duas quarter notes consecutivas
    assert parse_music('.| .|') == [1, 1]


def test_c17_r1():
    # [R1/fronteira] String vazia não contém notas e resulta em lista vazia
    assert parse_music('') == []


def test_c18_r1():
    # [R1/fronteira] Apenas espaços não contém notas e resulta em lista vazia
    assert parse_music('   ') == []


def test_c19_r1():
    # [R1/fronteira] Espaços extras entre notas não alteram o resultado
    assert parse_music('o   o|    .|') == [4, 2, 1]


def test_c20_r1():
    # [R1/fronteira] Espaços no início e no fim da string são ignorados
    assert parse_music('  o .|  ') == [4, 1]


def test_c21_r1():
    # [R1/fronteira] Half note colada à próxima nota sem espaço é interpretada corretamente pelo legenda
    assert parse_music('o|.|') == [2, 1]


def test_c22_r1():
    # [R1/invalida] Símbolo que não pertence à legenda não corresponde a nenhuma figura musical
    with pytest.raises(ValueError):
        parse_music('x')
