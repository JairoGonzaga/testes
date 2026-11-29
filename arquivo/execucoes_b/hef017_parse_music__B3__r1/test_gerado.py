"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef017_parse_music."""

import math

import pytest

from alvo import parse_music


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: mistura de todas as figuras de nota
    r = parse_music('o o| .| o| o| .| .| .| .| o o')
    assert type(r).__name__ == 'list'
    assert r == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_c2_r1():
    # [R1/normal] Apenas uma semibreve ('o') deve resultar em 4 tempos
    r = parse_music('o')
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c3_r1():
    # [R1/normal] Apenas uma mínima ('o|') deve resultar em 2 tempos
    r = parse_music('o|')
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c4_r1():
    # [R1/normal] Apenas uma semínima ('.|') deve resultar em 1 tempo
    r = parse_music('.|')
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c5_r1():
    # [R1/normal] Sequência somente de semibreves separadas por espaço
    r = parse_music('o o o')
    assert type(r).__name__ == 'list'
    assert r == [4, 4, 4]


def test_c6_r1():
    # [R1/normal] Sequência somente de mínimas
    r = parse_music('o| o|')
    assert type(r).__name__ == 'list'
    assert r == [2, 2]


def test_c7_r1():
    # [R1/normal] Sequência somente de semínimas
    r = parse_music('.| .| .|')
    assert type(r).__name__ == 'list'
    assert r == [1, 1, 1]


def test_c8_r1():
    # [R1/normal] Ordem alternada entre semibreve e semínima, verificando preservação da ordem
    r = parse_music('o .| o| .|')
    assert type(r).__name__ == 'list'
    assert r == [4, 1, 2, 1]


def test_c9_r1():
    # [R1/normal] Mínima seguida de semínima, verificando que 'o|' não é confundido com 'o' seguido de '|'
    r = parse_music('o| .|')
    assert type(r).__name__ == 'list'
    assert r == [2, 1]


def test_c10_r1():
    # [R1/normal] Espaçamento simples entre notas com uma única semínima após semibreve
    r = parse_music('o .|')
    assert type(r).__name__ == 'list'
    assert r == [4, 1]


def test_c11_r1():
    # [R1/fronteira] String vazia: nenhuma nota, lista de tempos vazia
    r = parse_music('')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] Apenas espaços: nenhuma nota presente
    r = parse_music('   ')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c15_r1():
    # [R1/fronteira] Semibreve no início e no fim da sequência (bordas da string)
    r = parse_music('o .| o')
    assert type(r).__name__ == 'list'
    assert r == [4, 1, 4]


def test_c16_r1():
    # [R1/fronteira] Espaços múltiplos entre notas não devem gerar tempos extras
    r = parse_music('o  .|')
    assert type(r).__name__ == 'list'
    assert r == [4, 1]


def test_c17_r1():
    # [R1/fronteira] Espaço à esquerda e à direita da sequência é tolerado
    r = parse_music(' o| .| ')
    assert type(r).__name__ == 'list'
    assert r == [2, 1]


def test_c20_r1():
    # [R1/normal] Sequência longa de notas variadas para verificar consistência do resultado
    r = parse_music('o| o| o| o| .| .| .| .| o o o')
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2, 2, 1, 1, 1, 1, 4, 4, 4]


def test_c21_r1():
    # [R1/normal] Padrão repetido de semínima e mínima, validando o acúmulo correto
    r = parse_music('.| o| .| o|')
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 1, 2]
