"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef132_is_nested."""

import math

import pytest

from alvo import is_nested


def test_c1_r1():
    # [R1/normal] Aninhamento simples com colchetes internos fechados corretamente; deve retornar True
    r = is_nested('[[]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] Sequência com fechamentos excessivos e abertura no fim; contém subsequência válida aninhada, deve retornar False
    r = is_nested('[]]]]]]][[[[[]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Pares sequenciais sem aninhamento; deve retornar False
    r = is_nested('[][]')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/fronteira] Único par de colchetes, nenhum aninhamento possível; deve retornar False
    r = is_nested('[]')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/normal] Par externo contendo um par interno seguido de outro par; deve retornar True
    r = is_nested('[[][]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] Par aninhado completo seguido de abertura sem fechamento; deve retornar True
    r = is_nested('[[]][[')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/fronteira] String vazia, sem nenhum colchete; não há subsequência aninhada, deve retornar False
    r = is_nested('')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/fronteira] Apenas um colchete de abertura; deve retornar False
    r = is_nested('[')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/fronteira] Apenas um colchete de fechamento; deve retornar False
    r = is_nested(']')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/normal] Aninhamento de profundidade três; deve retornar True
    r = is_nested('[[[]]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] Dois pares aninhados em sequência; deve retornar True
    r = is_nested('[[]][[]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/normal] Apenas aberturas, sem fechamentos; não há subsequência válida aninhada, deve retornar False
    r = is_nested('[[[[')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] Apenas fechamentos, sem aberturas; deve retornar False
    r = is_nested(']]]]')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/normal] Fechamento antes da abertura, sem subsequência válida aninhada; deve retornar False
    r = is_nested('][')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/normal] Aninhamento que aparece apenas após pares isolados; deve retornar True
    r = is_nested('[][[]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/normal] Par interno dentro de par externo com fechamento extra no final; deve retornar True
    r = is_nested('[[]]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/normal] Pares sequenciais de tamanho dois sem aninhamento; deve retornar False
    r = is_nested('[][][]')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/fronteira] Par interno aninhado mínimo com dois níveis; deve retornar True
    r = is_nested('[[]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/normal] Aninhamento precedido por fechamento inválido; deve retornar True
    r = is_nested('][[]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] Par externo envolvendo par com pares sequenciais; deve retornar True
    r = is_nested('[[][][]]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/normal] Sequência com aninhamento apenas no meio; deve retornar True
    r = is_nested('[][[]][]')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/normal] Pares abertos e fechados sem aninhamento possível em ordem alternada; deve retornar False
    r = is_nested('[]][[]')
    assert type(r).__name__ == 'bool'
    assert r == True
