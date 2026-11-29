import pytest
from alvo import encrypt


# R1 — Rotação do alfabeto: cada letra avança 4 posições (2 * 2),
# com "wrap-around" ao final do alfabeto.

def test_r1_exemplo_hi_retorna_lm():
    # Regra R1: 'h' -> 'l', 'i' -> 'm'
    assert encrypt('hi') == 'lm'


def test_r1_exemplo_asdfghjkl_retorna_ewhjklnop():
    # Regra R1: deslocamento de 4 posições para cada letra
    assert encrypt('asdfghjkl') == 'ewhjklnop'


def test_r1_exemplo_gf_retorna_kj():
    # Regra R1: 'g' -> 'k', 'f' -> 'j'
    assert encrypt('gf') == 'kj'


def test_r1_exemplo_et_retorna_ix():
    # Regra R1: 'e' -> 'i', 't' -> 'x'
    assert encrypt('et') == 'ix'


def test_r1_wrap_around_no_fim_do_alfabeto():
    # Regra R1: deslocamento circular — 'w' -> 'a', 'x' -> 'b', 'y' -> 'c', 'z' -> 'd'
    assert encrypt('wxyz') == 'abcd'


def test_r1_letra_z_avanca_para_d():
    # Regra R1: fronteira superior do alfabeto
    assert encrypt('z') == 'd'


def test_r1_letra_a_avanca_para_e():
    # Regra R1: fronteira inferior do alfabeto
    assert encrypt('a') == 'e'


def test_r1_alfabeto_completo_deslocado_em_quatro():
    # Regra R1: aplicação a todas as letras do alfabeto
    alfabeto = 'abcdefghijklmnopqrstuvwxyz'
    esperado = 'efghijklmnopqrstuvwxyzabcd'
    assert encrypt(alfabeto) == esperado


def test_r1_string_vazia_retorna_string_vazia():
    # Regra R1: entrada-limite — sem letras, nada a rotacionar
    assert encrypt('') == ''


def test_r1_mantem_tamanho_da_string():
    # Regra R1: a rotação substitui letra por letra, preservando o comprimento
    entrada = 'asdfghjkl'
    assert len(encrypt(entrada)) == len(entrada)
