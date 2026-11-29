"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef132_is_nested."""

import math

import pytest

from alvo import is_nested


def test_c1_r1():
    # [R1/normal] Aninhamento simples: par interno dentro de par externo retorna True
    r = is_nested('[[]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] Sequência com colchetes desbalanceados no fim e início de aninhamento; exemplo da docstring que retorna False
    r = is_nested('[]]]]]]][[[[[]')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] Dois pares independentes sequenciais, sem aninhamento, retorna False
    r = is_nested('[][]')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/fronteira] Único par de colchetes, o menor caso válido sem aninhamento, retorna False
    r = is_nested('[]')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/normal] Par externo contendo dois pares, um deles sem aninhamento, com aninhamento presente retorna True
    r = is_nested('[[][]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] Aninhamento seguido de colchete de abertura sem fechamento correspondente, retorna True
    r = is_nested('[[]][[')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/fronteira] String vazia não contém subsequência válida com aninhamento, retorna False
    r = is_nested('')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/fronteira] Apenas um colchete de abertura, sem subsequência válida, retorna False
    r = is_nested('[')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/fronteira] Apenas um colchete de fechamento, sem subsequência válida, retorna False
    r = is_nested(']')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/fronteira] Par invertido de fechamento seguido de abertura, sem aninhamento válido, retorna False
    r = is_nested('][')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] Três níveis de aninhamento, retorna True
    r = is_nested('[[[]]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/normal] Aninhamento precedido de pares independentes, subsequência válida com aninhamento existe, retorna True
    r = is_nested('[][[]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/normal] Aninhamento seguido de par independente, retorna True
    r = is_nested('[[]][]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/normal] Colchetes de abertura sem fechamento seguidos de par simples, sem aninhamento, retorna False
    r = is_nested('[[]')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/normal] Múltiplos pares sem nenhum aninhamento, retorna False
    r = is_nested('[][][]')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/normal] Fechamentos em excesso antes de um aninhamento válido, aninhamento ainda presente, retorna True
    r = is_nested(']][[]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/normal] Aninhamento profundo em sequência com colchetes extras, retorna True
    r = is_nested('[[[[]]]]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/normal] Apenas fechamentos, nenhuma subsequência válida, retorna False
    r = is_nested(']]]')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/normal] Apenas aberturas, nenhuma subsequência válida, retorna False
    r = is_nested('[[[')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/normal] Aninhamento válido mesmo com colchetes de fechamento extras no meio, retorna True
    r = is_nested('[[]]]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/normal] Par interno aninhado precedido por abertura não fechada, retorna True
    r = is_nested('[[[]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c23_r1():
    # [R1/fronteira] Par interno vazio dentro de par externo, limite entre True e False
    r = is_nested('[ []]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c24_r1():
    # [R1/normal] Sequência alternada sem aninhamento válido, retorna False
    r = is_nested('[]][]')
    assert type(r).__name__ == 'bool'
    assert r == False
