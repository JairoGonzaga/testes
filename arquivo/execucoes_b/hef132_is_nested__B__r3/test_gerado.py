"""Testes gerados pela condição B (agente) para hef132_is_nested."""

import math

import pytest

from alvo import is_nested


def test_c1_r1():
    # [R1/normal] Colchetes aninhados simples '[[]]' formam subsequência válida com bracket aninhado; deve retornar True
    assert is_nested('[[]]') == True


def test_c2_r1():
    # [R1/normal] Entrada com muitos fechamentos antes da abertura e sem nesting válido; deve retornar False
    assert is_nested('[]]]]]]][[[[[]') == False


def test_c3_r1():
    # [R1/normal] Pares sequenciais '[][]' sem aninhamento em nenhuma subsequência válida; deve retornar False
    assert is_nested('[][]') == False


def test_c4_r1():
    # [R1/fronteira] Único par de colchetes '[]' não possui bracket aninhado; deve retornar False
    assert is_nested('[]') == False


def test_c5_r1():
    # [R1/normal] Par externo contendo par interno '[[][]]' possui aninhamento; deve retornar True
    assert is_nested('[[][]]') == True


def test_c6_r1():
    # [R1/normal] Subsequência válida '[[]' com aninhamento seguida de abertura sobrando '[['; deve retornar True pois existe subsequência válida aninhada
    assert is_nested('[[]][[') == True


def test_c7_r1():
    # [R1/fronteira] String vazia não contém nenhuma subsequência com bracket aninhado; deve retornar False
    assert is_nested('') == False


def test_c8_r1():
    # [R1/fronteira] Apenas um colchete de abertura não forma subsequência válida aninhada; deve retornar False
    assert is_nested('[') == False


def test_c9_r1():
    # [R1/fronteira] Apenas um colchete de fechamento não forma subsequência válida aninhada; deve retornar False
    assert is_nested(']') == False


def test_c10_r1():
    # [R1/fronteira] Par aninhado mínimo com dois níveis de abertura e dois de fechamento '[[]]' já visto; aqui par fechado isolado '][' sem colchetes válidos deve retornar False
    assert is_nested('][') == False


def test_c11_r1():
    # [R1/normal] Aninhamento profundo de três níveis '[[[]]]' deve retornar True
    assert is_nested('[[[]]]') == True
