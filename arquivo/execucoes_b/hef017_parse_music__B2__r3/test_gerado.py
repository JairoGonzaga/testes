"""Testes gerados pela condição B2 (agente v2) para hef017_parse_music."""

import math

import pytest

from alvo import parse_music


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: mistura de todas as figuras
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_c2_r1():
    # [R1/normal] Única nota inteira 'o' vale quatro batidas
    assert parse_music('o') == [4]


def test_c3_r1():
    # [R1/normal] Única meia nota 'o|' vale duas batidas
    assert parse_music('o|') == [2]


def test_c4_r1():
    # [R1/normal] Única semínima '.|' vale uma batida
    assert parse_music('.|') == [1]


def test_c5_r1():
    # [R1/normal] Somente notas inteiras consecutivas
    assert parse_music('o o o') == [4, 4, 4]


def test_c6_r1():
    # [R1/normal] Somente meias notas consecutivas
    assert parse_music('o| o| o|') == [2, 2, 2]


def test_c7_r1():
    # [R1/normal] Somente semínimas consecutivas
    assert parse_music('.| .| .| .|') == [1, 1, 1, 1]


def test_c8_r1():
    # [R1/normal] Ordem das figuras é preservada na saída (semínima antes de inteira)
    assert parse_music('.| o') == [1, 4]


def test_c9_r1():
    # [R1/normal] Ordem preservada com meia nota antes de semínima
    assert parse_music('o| .|') == [2, 1]


def test_c10_r1():
    # [R1/normal] Alternância de inteira e semínima
    assert parse_music('o .| o .|') == [4, 1, 4, 1]


def test_c11_r1():
    # [R1/normal] Alternância de meia nota e inteira
    assert parse_music('o| o o| o') == [2, 4, 2, 4]


def test_c12_r1():
    # [R1/normal] Sequência com as três figuras e repetições
    assert parse_music('.| o| o .| o') == [1, 2, 4, 1, 4]


def test_c13_r1():
    # [R1/normal] Início e fim com figuras diferentes do meio
    assert parse_music('.| o| o o| .|') == [1, 2, 4, 2, 1]


def test_c14_r1():
    # [R1/normal] Duas figuras separadas por espaço múltiplo ou não
    assert parse_music('o|o|') == [2, 2]


def test_c15_r1():
    # [R1/fronteira] String vazia não contém notas e deve resultar em lista vazia
    assert parse_music('') == []


def test_c16_r1():
    # [R1/fronteira] Apenas espaços não contém notas e deve resultar em lista vazia
    assert parse_music('   ') == []


def test_c17_r1():
    # [R1/fronteira] Espaços extras no início e no fim são ignorados
    assert parse_music('  o o|  ') == [4, 2]


def test_c18_r1():
    # [R1/fronteira] Espaços múltiplos entre notas não alteram o resultado
    assert parse_music('o    .|   o|') == [4, 1, 2]


def test_c19_r1():
    # [R1/fronteira] Diferença de um caractere: 'o|' (meia) não pode ser lido como inteira seguida de barra
    assert parse_music('o|') == [2]


def test_c20_r1():
    # [R1/normal] Longa sequência mista com muitas repetições
    assert parse_music('o o| .| o| o| .| .| .| .| o o o| .| o .| o o|') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4, 2, 1, 4, 1, 4, 2]


def test_c21_r1():
    # [R1/normal] Entrada apenas com meias e semínimas alternadas
    assert parse_music('.| o| .| o|') == [1, 2, 1, 2]


def test_c22_r1():
    # [R1/invalida] Símbolo não reconhecido na string deve gerar erro
    with pytest.raises(ValueError):
        parse_music('x')
