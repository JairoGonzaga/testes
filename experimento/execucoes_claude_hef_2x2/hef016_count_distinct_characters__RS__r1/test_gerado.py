"""Testes de regressão para count_distinct_characters.

Fixam o comportamento atual: contagem de caracteres distintos, ignorando caixa.
"""
import pytest

from alvo import count_distinct_characters


# R1 — exemplos da docstring

def test_r1_docstring_exemplo_xyzXYZ():
    assert count_distinct_characters('xyzXYZ') == 3


def test_r1_docstring_exemplo_jerry():
    assert count_distinct_characters('Jerry') == 4


# R1 — ignora caixa (caminho de string.lower())

def test_r1_ignora_caixa_mesmo_caractere_maiusculo_e_minusculo():
    assert count_distinct_characters('aA') == 1


def test_r1_ignora_caixa_todas_maiusculas_igual_minusculas():
    assert count_distinct_characters('ABC') == count_distinct_characters('abc') == 3


def test_r1_ignora_caixa_mista():
    assert count_distinct_characters('aBcAbC') == 3


# R1 — valores-limite de tamanho

def test_r1_string_vazia_retorna_zero():
    assert count_distinct_characters('') == 0


def test_r1_um_unico_caractere_retorna_um():
    assert count_distinct_characters('a') == 1


def test_r1_dois_caracteres_iguais_retorna_um():
    assert count_distinct_characters('aa') == 1


def test_r1_dois_caracteres_diferentes_retorna_dois():
    assert count_distinct_characters('ab') == 2


# R1 — repetição e ordem não alteram o resultado

def test_r1_repeticoes_contam_uma_vez():
    assert count_distinct_characters('aaaaabbbbbccccc') == 3


def test_r1_ordem_nao_altera_resultado():
    assert count_distinct_characters('abc') == count_distinct_characters('cba') == 3


# R1 — caracteres não alfabéticos são tratados como caracteres comuns

def test_r1_espacos_contam_como_caractere_distinto():
    assert count_distinct_characters('a b') == 3


def test_r1_digitos_e_letras_sao_distintos():
    assert count_distinct_characters('a1a1') == 2


def test_r1_pontuacao_conta_como_caractere():
    assert count_distinct_characters('a,a.a!') == 3


# R1 — caracteres Unicode

def test_r1_unicode_acentuado_distinto_de_base():
    assert count_distinct_characters('éeE') == 2


def test_r1_unicode_caixa_com_acento():
    assert count_distinct_characters('ÉéÉ') == 1


# R1 — string somente com espaços

def test_r1_somente_espacos_conta_um():
    assert count_distinct_characters('   ') == 1


# R1 — entradas inválidas (o código não as trata explicitamente:
# string.lower() levanta AttributeError para não-strings)

@pytest.mark.parametrize('entrada', [None, 123, 1.5, ['a', 'b'], ('a',)])
def test_r1_entrada_nao_string_levanta_attribute_error(entrada):
    with pytest.raises(AttributeError):
        count_distinct_characters(entrada)
