"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef017_parse_music."""

import math

import pytest

from alvo import parse_music


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com mistura de todas as figuras
    r = parse_music('o o| .| o| o| .| .| .| .| o o')
    assert type(r).__name__ == 'list'
    assert r == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_c2_r1():
    # [R1/normal] Apenas uma nota inteira deve retornar [4]
    r = parse_music('o')
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c3_r1():
    # [R1/normal] Apenas uma meia nota deve retornar [2]
    r = parse_music('o|')
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c4_r1():
    # [R1/normal] Apenas uma semínima deve retornar [1]
    r = parse_music('.|')
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c5_r1():
    # [R1/normal] Somente semínimas consecutivas
    r = parse_music('.| .| .|')
    assert type(r).__name__ == 'list'
    assert r == [1, 1, 1]


def test_c6_r1():
    # [R1/normal] Somente notas inteiras consecutivas
    r = parse_music('o o o')
    assert type(r).__name__ == 'list'
    assert r == [4, 4, 4]


def test_c7_r1():
    # [R1/normal] Somente meias notas consecutivas
    r = parse_music('o| o|')
    assert type(r).__name__ == 'list'
    assert r == [2, 2]


def test_c8_r1():
    # [R1/normal] Ordem preservada com figuras alternadas
    r = parse_music('o| .| o')
    assert type(r).__name__ == 'list'
    assert r == [2, 1, 4]


def test_c9_r1():
    # [R1/normal] Duas figuras de tipos distintos separadas por espaço
    r = parse_music('.| o|')
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c10_r1():
    # [R1/fronteira] String vazia: nenhuma nota, lista vazia
    r = parse_music('')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c11_r1():
    # [R1/fronteira] Única nota inteira no fim sem espaço final
    r = parse_music('o o|')
    assert type(r).__name__ == 'list'
    assert r == [4, 2]


def test_c12_r1():
    # [R1/fronteira] Espaço no início e no fim não deve gerar nota
    r = parse_music(' o| ')
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c13_r1():
    # [R1/fronteira] Espaços múltiplos entre notas
    r = parse_music('o|   .|')
    assert type(r).__name__ == 'list'
    assert r == [2, 1]


def test_c15_r1():
    # [R1/fronteira] Sequência longa para verificar que a lista cresce corretamente
    r = parse_music('o o| .| .| o| o o .| o|')
    assert type(r).__name__ == 'list'
    assert r == [4, 2, 1, 1, 2, 4, 4, 1, 2]


def test_c16_r1():
    # [R1/fronteira] Nota inteira seguida de semínima sem separador extra
    r = parse_music('o .|')
    assert type(r).__name__ == 'list'
    assert r == [4, 1]


def test_c17_r1():
    # [R1/fronteira] Meia nota seguida de inteira
    r = parse_music('o| o')
    assert type(r).__name__ == 'list'
    assert r == [2, 4]


def test_c18_r1():
    # [R1/fronteira] Somente espaços resulta em lista vazia
    r = parse_music('   ')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c19_r1():
    # [R1/invalida] Símbolo desconhecido entre notas válidas (fora da legenda)
    r = parse_music('o x| .|')
    assert type(r).__name__ == 'list'
    assert r == [4, 1]


def test_c20_r1():
    # [R1/invalida] Letra maiúscula não faz parte da legenda
    r = parse_music('O o|')
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c22_r1():
    # [R1/normal] Padrão repetido longo com as três figuras
    r = parse_music('o| .| o .| o| o|')
    assert type(r).__name__ == 'list'
    assert r == [2, 1, 4, 1, 2, 2]
