"""Testes gerados pela condição B (agente) para hef132_is_nested."""

import math

import pytest

from alvo import is_nested


def test_c1_r1():
    # [R1/normal] Colchetes aninhados válidos ('[[]]') devem retornar True
    assert is_nested('[[]]') == True


def test_c2_r1():
    # [R1/normal] Sequência com colchetes simples sem aninhamento ('[][]') deve retornar False
    assert is_nested('[][]') == False


def test_c3_r1():
    # [R1/normal] Um único par de colchetes ('[]') não possui aninhamento e deve retornar False
    assert is_nested('[]') == False


def test_c4_r1():
    # [R1/normal] Aninhamento ocorrendo em uma subsequência válida mesmo com outro par adjacente ('[[][]]') deve retornar True
    assert is_nested('[[][]]') == True


def test_c5_r1():
    # [R1/normal] Subsequência válida aninhada seguida de colchete de abertura sem fechamento ('[[]][[') deve retornar True, pois existe subsequência válida com aninhamento
    assert is_nested('[[]][[') == True


def test_c6_r1():
    # [R1/normal] Excesso de fechamentos com colchetes sem subsequência aninhada válida ('[]]]]]]][[[[[]') deve retornar False
    assert is_nested('[]]]]]]][[[[[]') == False


def test_c7_r1():
    # [R1/fronteira] String vazia não contém subsequência válida com aninhamento e deve retornar False
    assert is_nested('') == False


def test_c8_r1():
    # [R1/fronteira] Apenas um colchete de abertura não forma subsequência válida e deve retornar False
    assert is_nested('[') == False


def test_c9_r1():
    # [R1/fronteira] Apenas um colchete de fechamento não forma subsequência válida e deve retornar False
    assert is_nested(']') == False


def test_c10_r1():
    # [R1/fronteira] Par aninhado mínimo com dois pares sobrepostos ('[[]]' já coberto); aninhamento dentro de sequência com apenas aberturas antes do fechamento ('[[]') deve retornar True
    assert is_nested('[[]') == True
