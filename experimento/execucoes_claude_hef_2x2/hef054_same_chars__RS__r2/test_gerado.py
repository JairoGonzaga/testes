"""Testes de regressão para same_chars.

Fixam o comportamento atual: retorna True se e somente se os conjuntos de
caracteres de s0 e s1 são iguais (multiplicidade e ordem são ignoradas).
"""
import pytest

from alvo import same_chars


# R1 — Exemplos da docstring


def test_r1_docstring_exemplo_1_true():
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') is True


def test_r1_docstring_exemplo_2_true():
    assert same_chars('abcd', 'dddddddabc') is True


def test_r1_docstring_exemplo_3_true_ordem_invertida():
    assert same_chars('dddddddabc', 'abcd') is True


def test_r1_docstring_exemplo_4_false_caractere_extra_em_s0():
    assert same_chars('eabcd', 'dddddddabc') is False


def test_r1_docstring_exemplo_5_false_caractere_extra_em_s1():
    assert same_chars('abcd', 'dddddddabce') is False


def test_r1_docstring_exemplo_6_false_conjuntos_diferentes():
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddddabc') is False


# R1 — Caminhos e valores-limite (retorno da comparação de conjuntos)


def test_r1_ambas_strings_vazias_retornam_true():
    assert same_chars('', '') is True


def test_r1_uma_vazia_e_outra_nao_retorna_false():
    assert same_chars('', 'a') is False


def test_r1_nao_vazia_e_vazia_retorna_false():
    assert same_chars('a', '') is False


def test_r1_mesmo_caractere_unico_retorna_true():
    assert same_chars('a', 'a') is True


def test_r1_caracteres_unicos_diferentes_retornam_false():
    assert same_chars('a', 'b') is False


def test_r1_mesma_string_retorna_true():
    assert same_chars('abcdef', 'abcdef') is True


def test_r1_multiplicidade_ignorada_true():
    assert same_chars('aaaa', 'a') is True


def test_r1_multiplicidade_ignorada_inversa_true():
    assert same_chars('a', 'aaaaa') is True


def test_r1_ordem_ignorada_true():
    assert same_chars('abc', 'cba') is True


def test_r1_diferenca_de_um_caractere_em_s1_retorna_false():
    assert same_chars('abc', 'abcd') is False


def test_r1_diferenca_de_um_caractere_em_s0_retorna_false():
    assert same_chars('abcd', 'abc') is False


def test_r1_sensivel_a_maiusculas_retorna_false():
    assert same_chars('abc', 'ABC') is False


def test_r1_sensivel_a_maiusculas_parcial_retorna_false():
    assert same_chars('abc', 'Abc') is False


def test_r1_caracteres_especiais_e_espacos_true():
    assert same_chars('a b!', '!ba ') is True


def test_r1_caractere_espaco_diferente_de_vazio_retorna_false():
    assert same_chars(' ', '') is False


def test_r1_caracteres_unicode_true():
    assert same_chars('çãé', 'éçã') is True


def test_r1_caracteres_unicode_diferentes_retorna_false():
    assert same_chars('çã', 'çê') is False


def test_r1_digitos_true():
    assert same_chars('0123', '3210') is True


def test_r1_digitos_e_letras_diferentes_retorna_false():
    assert same_chars('123', '12a') is False


def test_r1_string_longa_com_mesmos_caracteres_true():
    s0 = 'abcdefghij' * 100
    s1 = 'jihgfedcba' * 37
    assert same_chars(s0, s1) is True


def test_r1_string_longa_com_caractere_extra_retorna_false():
    s0 = 'abcdefghij' * 100
    s1 = 'jihgfedcbak' * 37
    assert same_chars(s0, s1) is False


# R1 — Entradas inválidas (o código não as trata explicitamente)


@pytest.mark.parametrize("s0, s1", [(None, 'abc'), ('abc', None), (None, None)])
def test_r1_none_levanta_type_error(s0, s1):
    with pytest.raises(TypeError):
        same_chars(s0, s1)


@pytest.mark.parametrize("s0, s1", [(123, 'abc'), ('abc', 123), (['a'], 'a')])
def test_r1_tipos_nao_iteraveis_de_caracteres_levantam_type_error(s0, s1):
    with pytest.raises(TypeError):
        same_chars(s0, s1)


def test_r1_lista_de_strings_compara_elementos_nao_caracteres():
    # set(['ab', 'c']) != set(['a', 'b', 'c']); comportamento atual preservado
    assert same_chars(['ab', 'c'], ['a', 'b', 'c']) is False


def test_r1_tuplas_de_caracteres_comparadas_como_conjuntos():
    assert same_chars(('a', 'b'), ('b', 'a')) is True
