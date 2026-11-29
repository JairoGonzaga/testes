import pytest
from alvo import encrypt


# R1 — Rotação do alfabeto: cada letra é deslocada 4 posições (2 * 2) para frente.
# Exemplos da docstring:
#   encrypt('hi') -> 'lm'
#   encrypt('asdfghjkl') -> 'ewhjklnop'
#   encrypt('gf') -> 'kj'
#   encrypt('et') -> 'ix'

def test_r1_exemplo_hi_retorna_lm():
    assert encrypt('hi') == 'lm'


def test_r1_exemplo_asdfghjkl_retorna_ewhjklnop():
    assert encrypt('asdfghjkl') == 'ewhjklnop'


def test_r1_exemplo_gf_retorna_kj():
    assert encrypt('gf') == 'kj'


def test_r1_exemplo_et_retorna_ix():
    assert encrypt('et') == 'ix'


def test_r1_deslocamento_de_quatro_posicoes_uma_letra():
    # 'a' (posição 0) desloca 4 posições -> 'e'
    assert encrypt('a') == 'e'


def test_r1_letra_inicial_do_alfabeto_mapeia_para_quinta():
    # 'a'->'e', 'b'->'f', 'c'->'g', 'd'->'h'
    assert encrypt('abcd') == 'efgh'


def test_r1_rotacao_ultrapassa_fim_do_alfabeto_com_wraparound():
    # 'v'->'z', 'w'->'a', 'x'->'b', 'y'->'c', 'z'->'d'
    assert encrypt('vwxyz') == 'zabcd'


def test_r1_ultima_letra_z_mapeia_para_d():
    assert encrypt('z') == 'd'


def test_r1_string_vazia_retorna_string_vazia():
    assert encrypt('') == ''


def test_r1_resultado_mantem_tamanho_da_entrada():
    entrada = 'abcdefghijklmnopqrstuvwxyz'
    assert len(encrypt(entrada)) == len(entrada)


def test_r1_alfabeto_completo_rotacionado_em_quatro():
    entrada = 'abcdefghijklmnopqrstuvwxyz'
    esperado = 'efghijklmnopqrstuvwxyzabcd'
    assert encrypt(entrada) == esperado
