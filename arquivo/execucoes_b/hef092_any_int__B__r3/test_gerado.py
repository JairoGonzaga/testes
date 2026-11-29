"""Testes gerados pela condição B (agente) para hef092_any_int."""

import math

import pytest

from alvo import any_int


def test_c1_r1():
    # [R1/normal] Um dos números é igual à soma dos outros dois (z = x + y), todos inteiros; deve retornar True
    assert any_int(5, 2, 7) == True


def test_c2_r1():
    # [R1/normal] Um dos números é igual à soma dos outros dois com um negativo (x = y + z); deve retornar True
    assert any_int(3, -2, 1) == True


def test_c3_r1():
    # [R1/normal] Nenhum número é igual à soma dos outros dois, todos inteiros; deve retornar False
    assert any_int(3, 2, 2) == False


def test_c4_r1():
    # [R1/invalida] Um número não inteiro (float 3.6) impede o retorno True mesmo havendo soma válida em inteiros; deve retornar False
    assert any_int(3.6, -2.2, 2) == False


def test_c5_r1():
    # [R1/fronteira] Soma igual a zero com inteiros (x = y + z com y = z = 0 ou similar): 0, 0, 0 satisfaz z = x + y
    assert any_int(0, 0, 0) == True


def test_c6_r1():
    # [R1/fronteira] Números inteiros grandes que satisfazem a igualdade (x + y = z) deve retornar True
    assert any_int(10, 20, 30) == True


def test_c7_r1():
    # [R1/fronteira] Um número inteiro e outro float iguais à soma (2 + 3.0 = 5 não basta, pois 3.0 não é inteiro); deve retornar False
    assert any_int(2, 3.0, 5) == False


def test_c8_r1():
    # [R1/invalida] Números inteiros com a soma satisfeita mas um deles é float com parte fracionária nula em posição de soma; deve retornar False
    assert any_int(1, 2.5, 3.5) == False


def test_c9_r1():
    # [R1/invalida] Entrada do tipo string em vez de número não satisfaz a condição de inteiros; deve retornar False
    assert any_int('5', 2, 7) == False


def test_c10_r1():
    # [R1/normal] Todos os valores negativos inteiros, com um igual à soma dos outros dois (-5 = -2 + -3); deve retornar True
    assert any_int(-5, -2, -3) == True
