"""Testes de regressão para strlen.

Fixam o comportamento atual da função: retorna o comprimento da string.
"""

import pytest

from alvo import strlen


# R1 — Comportamento descrito na docstring


def test_r1_string_vazia_retorna_zero():
    assert strlen('') == 0


def test_r1_string_abc_retorna_tres():
    assert strlen('abc') == 3


def test_r1_string_de_um_caractere_retorna_um():
    assert strlen('a') == 1


def test_r1_retorna_tipo_int():
    assert isinstance(strlen('abc'), int)


def test_r1_retorno_igual_a_len_para_entrada_comum():
    texto = 'hello world'
    assert strlen(texto) == len(texto) == 11


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ('', 0),
        ('a', 1),
        ('ab', 2),
        ('abc', 3),
        ('abcd', 4),
        ('a' * 100, 100),
        ('a' * 1000, 1000),
    ],
)
def test_r1_valores_parametrizados(entrada, esperado):
    assert strlen(entrada) == esperado


# R1 — Valores-limite e casos especiais de caracteres


def test_r1_espacos_contam_como_caracteres():
    assert strlen(' ') == 1
    assert strlen('   ') == 3


def test_r1_quebra_de_linha_e_tab_contam():
    assert strlen('\n') == 1
    assert strlen('\t') == 1
    assert strlen('a\nb') == 3


def test_r1_caracteres_unicode_multibyte_contam_como_um():
    assert strlen('é') == 1
    assert strlen('ção') == 3
    assert strlen('日本語') == 3


def test_r1_emoji_contam_como_um_codepoint():
    assert strlen('😀') == 1


def test_r1_string_com_zero_a_esquerda_e_numeros():
    assert strlen('0') == 1
    assert strlen('007') == 3


def test_r1_string_com_caractere_nulo_conta():
    assert strlen('\x00') == 1
    assert strlen('a\x00b') == 3


# R1 — Entradas inválidas (comportamento atual: len() levanta TypeError)


