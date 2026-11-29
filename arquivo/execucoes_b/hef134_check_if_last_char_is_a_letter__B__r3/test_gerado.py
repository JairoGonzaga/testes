"""Testes gerados pela condição B (agente) para hef134_check_if_last_char_is_a_letter."""

import math

import pytest

from alvo import check_if_last_char_is_a_letter


def test_c1_r1():
    # [R1/normal] Última caractere é letra isolada (não faz parte de palavra) — deve retornar True
    assert check_if_last_char_is_a_letter('apple pi e') == True


def test_c2_r1():
    # [R1/normal] Última caractere é letra que faz parte de uma palavra ('pie') — deve retornar False
    assert check_if_last_char_is_a_letter('apple pie') == False


def test_c3_r1():
    # [R1/fronteira] Último caractere é espaço após letra isolada — deve retornar False
    assert check_if_last_char_is_a_letter('apple pi e ') == False


def test_c4_r1():
    # [R1/fronteira] String vazia — deve retornar False
    assert check_if_last_char_is_a_letter('') == False


def test_c5_r1():
    # [R1/fronteira] String com um único caractere letra (sem espaço, portanto faz parte de palavra de tamanho 1 — considerada isolada) — deve retornar True
    assert check_if_last_char_is_a_letter('a') == True


def test_c6_r1():
    # [R1/fronteira] Último caractere é dígito, não letra alfabética — deve retornar False
    assert check_if_last_char_is_a_letter('apple pi 1') == False


def test_c7_r1():
    # [R1/fronteira] Último caractere é pontuação, não letra alfabética — deve retornar False
    assert check_if_last_char_is_a_letter('apple pi e.') == False


def test_c8_r1():
    # [R1/fronteira] Apenas um espaço — último caractere não é letra — deve retornar False
    assert check_if_last_char_is_a_letter(' ') == False
