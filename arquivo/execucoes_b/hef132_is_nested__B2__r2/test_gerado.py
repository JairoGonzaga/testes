"""Testes gerados pela condição B2 (agente v2) para hef132_is_nested."""

import math

import pytest

from alvo import is_nested


def test_c1_r1():
    # [R1/normal] Par aninhado simples '[[]]' deve retornar True
    assert is_nested('[[]]') == True


def test_c2_r1():
    # [R1/normal] Sequência longa com subsequência válida aninhada no início e lixo no final deve retornar False
    assert is_nested('[]]]]]]][[[[[]') == False


def test_c3_r1():
    # [R1/normal] Pares sequenciais sem aninhamento '[][]' deve retornar False
    assert is_nested('[][]') == False


def test_c4_r1():
    # [R1/normal] Par único '[]' sem aninhamento deve retornar False
    assert is_nested('[]') == False


def test_c5_r1():
    # [R1/normal] Aninhamento com par interno e externo '[[][]]' deve retornar True
    assert is_nested('[[][]]') == True


def test_c6_r1():
    # [R1/normal] Aninhamento seguido de colchete de abertura não pareado '[[]][[' deve retornar True
    assert is_nested('[[]][[') == True


def test_c7_r1():
    # [R1/normal] Aninhamento profundo de três níveis '[[[]]]' deve retornar True
    assert is_nested('[[[]]]') == True


def test_c8_r1():
    # [R1/normal] Aninhamento no meio da string com prefixo e sufixo não aninhados '[][[]][]' deve retornar True
    assert is_nested('[][[]][]') == True


def test_c9_r1():
    # [R1/normal] Dois pares sequenciais de par único em par externo sem aninhamento real '[[]][]' deve retornar True por conter subsequência aninhada
    assert is_nested('[[]][]') == True


def test_c10_r1():
    # [R1/normal] Apenas colchetes de fechamento '[]]]' sem par aninhado válido deve retornar False
    assert is_nested(']]]]') == False


def test_c11_r1():
    # [R1/normal] Apenas colchetes de abertura '[[[[' sem fechamento não forma subsequência válida aninhada deve retornar False
    assert is_nested('[[[[') == False


def test_c12_r1():
    # [R1/normal] Aninhamento invertido com fechamento antes de abertura ']][[' sem par válido deve retornar False
    assert is_nested(']][[') == False


def test_c13_r1():
    # [R1/normal] Múltiplos pares sequenciais em sequência sem aninhamento '[][][]' deve retornar False
    assert is_nested('[][][]') == False


def test_c14_r1():
    # [R1/normal] Par aninhado precedido de fechamento inválido ']][[]]' deve retornar True pela subsequência válida aninhada
    assert is_nested(']][[]]') == True


def test_c15_r1():
    # [R1/fronteira] Entrada vazia não contém subsequência aninhada e deve retornar False
    assert is_nested('') == False


def test_c16_r1():
    # [R1/fronteira] Um único colchete de abertura '[' não forma par e deve retornar False
    assert is_nested('[') == False


def test_c17_r1():
    # [R1/fronteira] Um único colchete de fechamento ']' não forma par e deve retornar False
    assert is_nested(']') == False


def test_c18_r1():
    # [R1/fronteira] Limite inferior de aninhamento: exatamente dois níveis '[[]]' é o menor caso True
    assert is_nested('[[]]') == True


def test_c19_r1():
    # [R1/fronteira] Limite inferior sem aninhamento: exatamente um par '[]' deve ser False
    assert is_nested('[]') == False


def test_c20_r1():
    # [R1/fronteira] Aninhamento logo após o limite: três colchetes de abertura e um fechamento '[[]' contém par aninhado válido e deve retornar True
    assert is_nested('[[]') == True


def test_c21_r1():
    # [R1/fronteira] Fechamento antes de abertura sem par aninhado válido '][' deve retornar False
    assert is_nested('][') == False


def test_c22_r1():
    # [R1/normal] Aninhamento com colchetes não pareados externos '[[]]]' deve retornar True
    assert is_nested('[[]]]') == True
