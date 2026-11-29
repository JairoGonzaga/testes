"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef132_is_nested."""

import math

import pytest

from alvo import is_nested


def test_c1_r1():
    # [R1/normal] Par aninhado simples retorna True
    r = is_nested('[[]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] Sequência com colchetes desbalanceados e sem aninhamento válido retorna False
    r = is_nested('[]]]]]]][[[[[]')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] Pares sequenciais sem aninhamento retornam False
    r = is_nested('[][]')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/fronteira] Único par de colchetes, sem aninhamento, retorna False
    r = is_nested('[]')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/normal] Aninhamento seguido de par irmão retorna True
    r = is_nested('[[][]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] Par aninhado seguido de abertura sem fechamento retorna True
    r = is_nested('[[]][[')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/fronteira] String vazia não possui subsequência aninhada
    r = is_nested('')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/fronteira] Apenas um colchete de abertura não forma aninhamento válido
    r = is_nested('[')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/fronteira] Apenas um colchete de fechamento não forma aninhamento válido
    r = is_nested(']')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/fronteira] Dois colchetes de abertura sem fechamento não formam subsequência válida aninhada
    r = is_nested('[[')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/fronteira] Dois colchetes de fechamento sem abertura não formam subsequência válida aninhada
    r = is_nested(']]')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/fronteira] Par '][' invertido não forma subsequência válida aninhada
    r = is_nested('][')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] Aninhamento triplo retorna True
    r = is_nested('[[[]]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/normal] Aninhamento precedido de fechamento solto retorna True
    r = is_nested(']][[]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/normal] Aninhamento no meio de sequência com pares irmãos retorna True
    r = is_nested('[][[]][]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/normal] Aninhamento em sequência com colchete de abertura solto retorna True
    r = is_nested('[[]')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] Par aninhado de profundidade dois com um único par externo fechando depois retorna True
    r = is_nested('[][[]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/fronteira] Sequência alternada sem aninhamento retorna False
    r = is_nested('[]()[]')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/normal] Vários pares independentes sem aninhamento retornam False
    r = is_nested('[][][]')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/normal] Aninhamento com fechamento antecipado depois de abertura retorna True
    r = is_nested('[[]][]]]')
    assert type(r).__name__ == 'bool'
    assert r == True
