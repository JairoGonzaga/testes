import pytest

from alvo import same_chars


# R1 — Duas palavras têm os mesmos caracteres (comparação por conjunto de caracteres distintos).

# --- Exemplos da docstring (R1) ---

def test_r1_docstring_exemplo_1_verdadeiro_com_repeticoes_diferentes():
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') is True


def test_r1_docstring_exemplo_2_verdadeiro_com_repeticoes_na_segunda():
    assert same_chars('abcd', 'dddddddabc') is True


def test_r1_docstring_exemplo_3_verdadeiro_com_repeticoes_na_primeira():
    assert same_chars('dddddddabc', 'abcd') is True


def test_r1_docstring_exemplo_4_falso_quando_primeira_tem_caractere_extra():
    assert same_chars('eabcd', 'dddddddabc') is False


def test_r1_docstring_exemplo_5_falso_quando_segunda_tem_caractere_extra():
    assert same_chars('abcd', 'dddddddabce') is False


def test_r1_docstring_exemplo_6_falso_com_repeticoes_e_caractere_extra():
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddddabc') is False


# --- Caminhos e valores-limite (R1) ---

def test_r1_ambas_vazias_retorna_true():
    assert same_chars('', '') is True


def test_r1_primeira_vazia_segunda_nao_vazia_retorna_false():
    assert same_chars('', 'a') is False


def test_r1_primeira_nao_vazia_segunda_vazia_retorna_false():
    assert same_chars('a', '') is False


def test_r1_um_caractere_igual_retorna_true():
    assert same_chars('a', 'a') is True


def test_r1_um_caractere_diferente_retorna_false():
    assert same_chars('a', 'b') is False


def test_r1_mesmo_caractere_repetido_em_ambas_retorna_true():
    assert same_chars('aaaa', 'a') is True


def test_r1_mesmo_conjunto_em_ordem_diferente_retorna_true():
    assert same_chars('abc', 'cba') is True


def test_r1_identicas_retorna_true():
    assert same_chars('abcd', 'abcd') is True


def test_r1_subconjunto_proprio_na_primeira_retorna_false():
    assert same_chars('ab', 'abc') is False


def test_r1_subconjunto_proprio_na_segunda_retorna_false():
    assert same_chars('abc', 'ab') is False


def test_r1_sensivel_a_maiusculas_retorna_false():
    assert same_chars('abc', 'ABC') is False


def test_r1_sensivel_a_maiusculas_com_mistura_retorna_false():
    assert same_chars('aB', 'Ab') is False


def test_r1_caractere_unicode_igual_retorna_true():
    assert same_chars('çãé', 'éçã') is True


def test_r1_caractere_unicode_diferente_retorna_false():
    assert same_chars('çã', 'ça') is False


def test_r1_espaco_conta_como_caractere_retorna_false():
    assert same_chars('a b', 'ab') is False


def test_r1_espaco_igual_em_ambas_retorna_true():
    assert same_chars('a b', 'b a') is True


def test_r1_digitos_e_letras_iguais_retorna_true():
    assert same_chars('a1b2', '2b1a') is True


def test_r1_digito_diferente_de_letra_retorna_false():
    assert same_chars('a1', 'ab') is False


def test_r1_retorno_e_booleano_verdadeiro():
    resultado = same_chars('abc', 'abc')
    assert isinstance(resultado, bool)
    assert resultado is True


def test_r1_retorno_e_booleano_falso():
    resultado = same_chars('abc', 'abd')
    assert isinstance(resultado, bool)
    assert resultado is False
