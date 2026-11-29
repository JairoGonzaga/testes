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
    # [R1/normal] Uma única semibreve 'o' deve resultar em [4]
    r = parse_music('o')
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c3_r1():
    # [R1/normal] Uma única mínima 'o|' deve resultar em [2]
    r = parse_music('o|')
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c4_r1():
    # [R1/normal] Uma única semínima '.|' deve resultar em [1]
    r = parse_music('.|')
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c5_r1():
    # [R1/normal] Somente semínimas consecutivas, cada uma com 1 batida
    r = parse_music('.| .| .|')
    assert type(r).__name__ == 'list'
    assert r == [1, 1, 1]


def test_c6_r1():
    # [R1/normal] Somente semibreves consecutivas, cada uma com 4 batidas
    r = parse_music('o o o')
    assert type(r).__name__ == 'list'
    assert r == [4, 4, 4]


def test_c7_r1():
    # [R1/normal] Somente mínimas consecutivas, cada uma com 2 batidas
    r = parse_music('o| o|')
    assert type(r).__name__ == 'list'
    assert r == [2, 2]


def test_c8_r1():
    # [R1/normal] Alternância simples entre semibreve e semínima
    r = parse_music('o .| o .|')
    assert type(r).__name__ == 'list'
    assert r == [4, 1, 4, 1]


def test_c9_r1():
    # [R1/normal] Mínima seguida de semínima e semibreve
    r = parse_music('o| .| o')
    assert type(r).__name__ == 'list'
    assert r == [2, 1, 4]


def test_c10_r1():
    # [R1/normal] Sequência com todas as três figuras em ordem variada
    r = parse_music('.| o| o .|')
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 4, 1]


def test_c11_r1():
    # [R1/fronteira] String vazia: nenhuma nota, lista vazia
    r = parse_music('')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] Uma única nota em sequência longa de mínimas (limite de um elemento vs. vários)
    r = parse_music('o| o| o| o| o|')
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2, 2, 2]


def test_c13_r1():
    # [R1/fronteira] Semínima isolada no início seguida de semibreve, verificando o início da string
    r = parse_music('.| o')
    assert type(r).__name__ == 'list'
    assert r == [1, 4]


def test_c14_r1():
    # [R1/fronteira] Semibreve no fim da string, verificando o final da string
    r = parse_music('.| .| o')
    assert type(r).__name__ == 'list'
    assert r == [1, 1, 4]


def test_c16_r1():
    # [R1/fronteira] Espaços extras entre as notas não devem alterar a contagem
    r = parse_music('o   .|  o|')
    assert type(r).__name__ == 'list'
    assert r == [4, 1, 2]


def test_c17_r1():
    # [R1/fronteira] Duas semibreves consecutivas no fim, verificando soma implícita por posição
    r = parse_music('o| o o')
    assert type(r).__name__ == 'list'
    assert r == [2, 4, 4]


def test_c18_r1():
    # [R1/normal] Padrão repetido de semínima e mínima
    r = parse_music('.| o| .| o|')
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 1, 2]


def test_c19_r1():
    # [R1/invalida] Símbolo desconhecido isolado; regra não define resultado, espera-se tratamento de erro ou ignorar
    r = parse_music('x')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c20_r1():
    # [R1/invalida] Símbolo desconhecido misturado a notas válidas
    r = parse_music('o x .|')
    assert type(r).__name__ == 'list'
    assert r == [4, 1]


def test_c21_r1():
    # [R1/invalida] Mínima sem a barra final ('o' seguido de '|' separado) — formato inválido
    r = parse_music('o |')
    assert type(r).__name__ == 'list'
    assert r == [4]


def test_c22_r1():
    # [R1/invalida] Semínima sem o ponto inicial, apenas barra
    r = parse_music('| .|')
    assert type(r).__name__ == 'list'
    assert r == [1]
