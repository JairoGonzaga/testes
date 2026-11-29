"""Testes gerados pela condição B (agente) para hef027_flip_case."""

import math

import pytest

from alvo import flip_case


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: letras maiúsculas viram minúsculas e minúsculas viram maiúsculas
    assert flip_case('Hello') == 'hELLO'


def test_c2_r1():
    # [R1/normal] String somente com minúsculas deve ser convertida para maiúsculas
    assert flip_case('abc') == 'ABC'


def test_c3_r1():
    # [R1/normal] String somente com maiúsculas deve ser convertida para minúsculas
    assert flip_case('XYZ') == 'xyz'


def test_c4_r1():
    # [R1/normal] Aplicar flip_case duas vezes deve devolver a string original para letras ASCII
    assert flip_case('MiXeD') == 'mIxEd'


def test_c5_r1():
    # [R1/fronteira] String vazia deve devolver string vazia
    assert flip_case('') == ''


def test_c6_r1():
    # [R1/fronteira] Um único caractere minúsculo deve ser convertido para maiúsculo
    assert flip_case('a') == 'A'


def test_c7_r1():
    # [R1/fronteira] Um único caractere maiúsculo deve ser convertido para minúsculo
    assert flip_case('Z') == 'z'


def test_c8_r1():
    # [R1/normal] Caracteres não alfabéticos (dígitos, espaços, pontuação) devem permanecer inalterados
    assert flip_case('a1 B-2!') == 'A1 b-2!'


def test_c9_r1():
    # [R1/normal] Somente caracteres não alfabéticos devem ser devolvidos sem alteração
    assert flip_case('123 !?') == '123 !?'
