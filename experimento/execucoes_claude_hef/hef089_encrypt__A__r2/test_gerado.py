import pytest
from alvo import encrypt


# R1: rotação do alfabeto deslocando cada letra 4 posições (2 * 2) para frente,
# com wrap-around, preservando maiúsculas/minúsculas.

def test_r1_exemplo_hi_retorna_lm():
    # Exemplo explícito da docstring
    assert encrypt('hi') == 'lm'


def test_r1_exemplo_asdfghjkl_retorna_ewhjklnop():
    # Exemplo explícito da docstring
    assert encrypt('asdfghjkl') == 'ewhjklnop'


def test_r1_exemplo_gf_retorna_kj():
    # Exemplo explícito da docstring
    assert encrypt('gf') == 'kj'


def test_r1_exemplo_et_retorna_ix():
    # Exemplo explícito da docstring
    assert encrypt('et') == 'ix'


def test_r1_letra_a_desloca_para_e():
    # Deslocamento de 4 posições: a -> e
    assert encrypt('a') == 'e'


def test_r1_wrap_around_no_fim_do_alfabeto():
    # Deslocamento circular: v -> z, w -> a, x -> b, y -> c, z -> d
    assert encrypt('vwxyz') == 'zabcd'


def test_r1_string_vazia_retorna_vazia():
    # Caso-limite: entrada vazia
    assert encrypt('') == ''


def test_r1_preserva_maiusculas():
    # A rotação deve manter o caso original das letras
    assert encrypt('Hi') == 'Lm'


def test_r1_maiusculas_com_wrap_around():
    assert encrypt('VWXYZ') == 'ZABCD'


def test_r1_caracteres_nao_alfabeticos_nao_sao_alterados():
    # Espaços e pontuação não pertencem ao alfabeto e devem permanecer iguais
    assert encrypt('a b!') == 'e f!'
