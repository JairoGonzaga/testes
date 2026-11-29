"""Testes gerados pela condição B (agente) para hef134_check_if_last_char_is_a_letter."""

import math

import pytest

from alvo import check_if_last_char_is_a_letter


def test_c1_r1():
    # [R1/normal] Última caractere é letra isolada (separada por espaço) — deve retornar True
    assert check_if_last_char_is_a_letter('apple pi e') == True


def test_c2_r1():
    # [R1/normal] Última caractere faz parte de uma palavra (sem espaço antes) — deve retornar False
    assert check_if_last_char_is_a_letter('apple pie') == False


def test_c3_r1():
    # [R1/fronteira] Última caractere é espaço, mesmo após letra isolada — deve retornar False
    assert check_if_last_char_is_a_letter('apple pi e ') == False


def test_c4_r1():
    # [R1/fronteira] String vazia — deve retornar False
    assert check_if_last_char_is_a_letter('') == False


def test_c5_r1():
    # [R1/fronteira] String de um único caractere alfabético (não há espaço antes, logo faz parte de 'palavra') — deve retornar True conforme definição de palavra como grupo separado por espaço
    assert check_if_last_char_is_a_letter('a') == True


def test_c6_r1():
    # [R1/normal] Letra isolada no início da string seguida de espaço e letra final isolada — deve retornar True
    assert check_if_last_char_is_a_letter('a b') == True


def test_c7_r1():
    # [R1/normal] Última caractere é dígito, não letra — deve retornar False
    assert check_if_last_char_is_a_letter('apple pi 3') == False


def test_c8_r1():
    # [R1/normal] Última caractere é símbolo de pontuação isolado — deve retornar False
    assert check_if_last_char_is_a_letter('apple pi !') == False


def test_c9_r1():
    # [R1/fronteira] Apenas um espaço — última caractere é espaço, deve retornar False
    assert check_if_last_char_is_a_letter(' ') == False
