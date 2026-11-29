"""Testes de regressão para same_chars.

Fixam o comportamento atual: retorna True se os conjuntos de caracteres
de s0 e s1 forem iguais (ignorando repetições e ordem).
"""
import pytest

from alvo import same_chars


# R1 — exemplos da docstring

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


def test_r1_docstring_exemplo_6_false_contagem_diferente_nao_importa_so_conjunto():
    # 'e' aparece em s0 e não em s1 -> conjuntos diferentes
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddddabc') is False


# R1 — caminhos e valores-limite

def test_r1_ambas_strings_vazias_retorna_true():
    # set() == set() -> valor-limite: conjuntos vazios são iguais
    assert same_chars('', '') is True


def test_r1_s0_vazia_s1_nao_vazia_retorna_false():
    assert same_chars('', 'a') is False


def test_r1_s0_nao_vazia_s1_vazia_retorna_false():
    assert same_chars('a', '') is False


def test_r1_um_caractere_iguais_retorna_true():
    assert same_chars('a', 'a') is True


def test_r1_um_caractere_diferentes_retorna_false():
    assert same_chars('a', 'b') is False


def test_r1_mesma_string_retorna_true():
    assert same_chars('abc', 'abc') is True


def test_r1_repeticoes_nao_alteram_resultado_true():
    # Conjunto ignora multiplicidade
    assert same_chars('aaaabbbb', 'ab') is True


def test_r1_repeticoes_com_conjuntos_diferentes_false():
    assert same_chars('aaaabbbb', 'abc') is False


def test_r1_ordem_dos_caracteres_nao_importa():
    assert same_chars('abc', 'cba') is True


def test_r1_diferenca_de_maiusculas_minusculas_false():
    # Comparação é case-sensitive
    assert same_chars('abc', 'ABC') is False


def test_r1_caso_misto_maiusculas_minusculas_false():
    assert same_chars('aBc', 'abc') is False


def test_r1_caractere_unicode_igual_true():
    assert same_chars('áéí', 'íéá') is True


def test_r1_caractere_unicode_diferente_false():
    assert same_chars('áé', 'ae') is False


def test_r1_espacos_sao_caracteres_relevantes_false():
    assert same_chars('a b', 'ab') is False


def test_r1_espacos_iguais_true():
    assert same_chars('a b', 'b a') is True


def test_r1_digitos_e_letras_true():
    assert same_chars('a1b2', '2b1a') is True


def test_r1_digitos_diferentes_false():
    assert same_chars('a1', 'a2') is False


def test_r1_caractere_repetido_em_s1_fora_de_s0_false():
    assert same_chars('ab', 'abb') is True
    assert same_chars('ab', 'abc') is False


# R1 — entradas inválidas (comportamento atual: não há validação explícita)

@pytest.mark.parametrize("s0, s1", [(None, 'abc'), ('abc', None), (None, None)])
def test_r1_none_levanta_type_error(s0, s1):
    # set(None) lança TypeError; o código atual não trata None
    with pytest.raises(TypeError):
        same_chars(s0, s1)


def test_r1_entrada_nao_string_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        same_chars(123, 'abc')


def test_r1_entrada_nao_string_lista_aceita_iteraveis():
    # set() aceita qualquer iterável: listas de strings comparam elementos
    assert same_chars(['a', 'b'], ['b', 'a']) is True
    assert same_chars(['a', 'b'], ['a']) is False
