"""Testes gerados pela condição B (agente) para hef027_flip_case."""

import math

import pytest

from alvo import flip_case


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: letras maiúsculas e minúsculas são invertidas
    assert flip_case('Hello') == 'hELLO'


def test_c2_r1():
    # [R1/normal] String apenas com letras minúsculas deve virar maiúsculas
    assert flip_case('abc') == 'ABC'


def test_c3_r1():
    # [R1/normal] String apenas com letras maiúsculas deve virar minúsculas
    assert flip_case('XYZ') == 'xyz'


def test_c4_r1():
    # [R1/normal] Alternância de caixa em sequência mista
    assert flip_case('aBcDeF') == 'AbCdEf'


def test_c5_r1():
    # [R1/fronteira] String vazia retorna string vazia
    assert flip_case('') == ''


def test_c6_r1():
    # [R1/fronteira] Caractere único minúsculo é convertido para maiúsculo
    assert flip_case('a') == 'A'


def test_c7_r1():
    # [R1/fronteira] Caractere único maiúsculo é convertido para minúsculo
    assert flip_case('Z') == 'z'


def test_c8_r1():
    # [R1/normal] Caracteres que não são letras (dígitos, espaços, pontuação) permanecem inalterados
    assert flip_case('a1 B2!') == 'A1 b2!'


def test_c9_r1():
    # [R1/normal] String composta somente por caracteres não alfabéticos permanece igual
    assert flip_case('123 !?') == '123 !?'


def test_c10_r1():
    # [R1/normal] Aplicar a função duas vezes restitui a string original
    assert flip_case('HeLLo WoRLd') == 'hEllO wOrlD'
