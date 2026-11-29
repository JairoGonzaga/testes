"""Testes gerados pela condição B (agente) para hef014_all_prefixes."""

import math

import pytest

from alvo import all_prefixes


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: prefixos de 'abc' do menor para o maior
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_c2_r1():
    # [R1/fronteira] String vazia não possui prefixos não vazios, retorna lista vazia
    assert all_prefixes('') == []


def test_c3_r1():
    # [R1/fronteira] String de um único caractere retorna somente ele mesmo
    assert all_prefixes('x') == ['x']


def test_c4_r1():
    # [R1/normal] String com dois caracteres retorna os dois prefixos em ordem crescente de tamanho
    assert all_prefixes('ab') == ['a', 'ab']


def test_c5_r1():
    # [R1/normal] Ordenação do menor para o maior é mantida com string mais longa
    assert all_prefixes('hello') == ['h', 'he', 'hel', 'hell', 'hello']


def test_c6_r1():
    # [R1/normal] Caracteres repetidos geram prefixos distintos por tamanho, sem deduplicação indevida
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_c7_r1():
    # [R1/normal] Espaços e caracteres não alfabéticos são tratados como caracteres comuns
    assert all_prefixes('a b') == ['a', 'a ', 'a b']


def test_c8_r1():
    # [R1/normal] Caracteres Unicode são tratados como caracteres individuais
    assert all_prefixes('áé') == ['á', 'áé']
