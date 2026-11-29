"""Testes gerados pela condição B (agente) para hef134_check_if_last_char_is_a_letter."""

import math

import pytest

from alvo import check_if_last_char_is_a_letter


def test_c1_r1():
    # [R1/normal] Última caractere é letra isolada (separada por espaço da palavra anterior): deve retornar True
    assert check_if_last_char_is_a_letter('apple pi e') == True


def test_c2_r1():
    # [R1/normal] Última caractere faz parte de uma palavra (sem espaço antes): deve retornar False
    assert check_if_last_char_is_a_letter('apple pie') == False


def test_c3_r1():
    # [R1/fronteira] Espaço no final após letra isolada: o último caractere não é letra, deve retornar False
    assert check_if_last_char_is_a_letter('apple pi e ') == False


def test_c4_r1():
    # [R1/fronteira] String vazia: não há último caractere, deve retornar False
    assert check_if_last_char_is_a_letter('') == False


def test_c5_r1():
    # [R1/fronteira] Única letra na string (sem palavra anterior, separada por espaço por definição de início): deve retornar True
    assert check_if_last_char_is_a_letter('a') == True


def test_c6_r1():
    # [R1/fronteira] Letra isolada no início precedida de espaço: deve retornar True
    assert check_if_last_char_is_a_letter(' a') == True


def test_c7_r1():
    # [R1/fronteira] Último caractere é dígito, não letra alfabética: deve retornar False
    assert check_if_last_char_is_a_letter('apple pi 3') == False


def test_c8_r1():
    # [R1/fronteira] Último caractere é símbolo de pontuação: deve retornar False
    assert check_if_last_char_is_a_letter('apple pi e!') == False


def test_c9_r1():
    # [R1/fronteira] Apenas espaço: último caractere não é letra, deve retornar False
    assert check_if_last_char_is_a_letter(' ') == False


def test_c10_r1():
    # [R1/fronteira] Letra maiúscula isolada ao final: deve retornar True
    assert check_if_last_char_is_a_letter('apple pi E') == True
