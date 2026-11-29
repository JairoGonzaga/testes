"""Testes de regressão para same_chars.

Fixam o comportamento atual: dois textos são considerados equivalentes
quando possuem exatamente o mesmo conjunto de caracteres (ignorando
frequência e ordem).
"""
import pytest

from alvo import same_chars


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_1_true_com_repeticoes_e_ordem_diferente():
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') is True


def test_r1_docstring_exemplo_2_true_s1_contem_s0_com_repeticoes():
    assert same_chars('abcd', 'dddddddabc') is True


def test_r1_docstring_exemplo_3_true_simetrico():
    assert same_chars('dddddddabc', 'abcd') is True


def test_r1_docstring_exemplo_4_false_s0_tem_caractere_extra():
    assert same_chars('eabcd', 'dddddddabc') is False


def test_r1_docstring_exemplo_5_false_s1_tem_caractere_extra():
    assert same_chars('abcd', 'dddddddabce') is False


def test_r1_docstring_exemplo_6_false_mesmos_caracteres_mas_com_extra_em_s0():
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddddabc') is False


# ---------------------------------------------------------------------------
# R1 - Caminhos e valores-limite de conjunto (set equality)
# ---------------------------------------------------------------------------

def test_r1_strings_identicas_retorna_true():
    assert same_chars('abc', 'abc') is True


def test_r1_ambas_vazias_retorna_true():
    # set() == set() -> True
    assert same_chars('', '') is True


def test_r1_s0_vazia_s1_nao_vazia_retorna_false():
    assert same_chars('', 'a') is False


def test_r1_s1_vazia_s0_nao_vazia_retorna_false():
    assert same_chars('a', '') is False


def test_r1_um_caractere_igual_retorna_true():
    assert same_chars('a', 'a') is True


def test_r1_um_caractere_diferente_retorna_false():
    assert same_chars('a', 'b') is False


def test_r1_mesmo_conjunto_com_frequencias_diferentes_retorna_true():
    assert same_chars('aaaabbb', 'ab') is True


def test_r1_ordem_diferente_mesmo_conjunto_retorna_true():
    assert same_chars('abc', 'cba') is True


def test_r1_caractere_faltando_em_s1_retorna_false():
    assert same_chars('abc', 'ab') is False


def test_r1_caractere_faltando_em_s0_retorna_false():
    assert same_chars('ab', 'abc') is False


def test_r1_diferenca_de_caixa_retorna_false():
    # comparação é sensível a maiúsculas/minúsculas
    assert same_chars('abc', 'ABC') is False
    assert same_chars('aBc', 'abc') is False


def test_r1_espacos_sao_caracteres_significativos():
    assert same_chars('a b', 'ab') is False
    assert same_chars('a b', 'a  b') is True


def test_r1_caracteres_unicode_acentuados_sao_distintos():
    assert same_chars('ação', 'acao') is False
    assert same_chars('ação', 'çãoa') is True


def test_r1_caracteres_repetidos_em_ambos_lados_retorna_true():
    assert same_chars('zzzzzz', 'zzz') is True


def test_r1_caractere_repetido_vs_outro_caractere_retorna_false():
    assert same_chars('zzzz', 'zzy') is False


def test_r1_retorno_e_booleano_estrito():
    assert type(same_chars('ab', 'ba')) is bool
    assert type(same_chars('ab', 'cd')) is bool


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual: não tratadas explicitamente)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        same_chars(None, 'abc')
    with pytest.raises(TypeError):
        same_chars('abc', None)


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        same_chars(123, 'abc')
    with pytest.raises(TypeError):
        same_chars('abc', 456)
