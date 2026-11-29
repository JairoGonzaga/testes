"""Testes gerados pela condição B (agente) para hef132_is_nested."""

import math

import pytest

from alvo import is_nested


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: colchetes aninhados em sequência válida devem retornar True
    assert is_nested('[[]]') == True


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: sequência inválida com fechamentos excedentes e aberturas no final deve retornar False
    assert is_nested('[]]]]]]][[[[[]') == False


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: colchetes válidos mas sem nenhum aninhamento devem retornar False
    assert is_nested('[][]') == False


def test_c4_r1():
    # [R1/fronteira] Único par de colchetes sem aninhamento deve retornar False
    assert is_nested('[]') == False


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: aninhamento presente dentro de uma subsequência válida mais ampla deve retornar True
    assert is_nested('[[][]]') == True


def test_c6_r1():
    # [R1/normal] Exemplo da docstring: existe subsequência válida com aninhamento mesmo havendo abertura solta no final deve retornar True
    assert is_nested('[[]][[') == True


def test_c7_r1():
    # [R1/fronteira] String vazia não contém nenhuma subsequência com aninhamento e deve retornar False
    assert is_nested('') == False


def test_c8_r1():
    # [R1/fronteira] Apenas um colchete de abertura não forma subsequência válida aninhada e deve retornar False
    assert is_nested('[') == False


def test_c9_r1():
    # [R1/fronteira] Apenas um colchete de fechamento não forma subsequência válida aninhada e deve retornar False
    assert is_nested(']') == False


def test_c10_r1():
    # [R1/normal] Aninhamento profundo de três níveis em sequência válida deve retornar True
    assert is_nested('[[[]]]') == True
