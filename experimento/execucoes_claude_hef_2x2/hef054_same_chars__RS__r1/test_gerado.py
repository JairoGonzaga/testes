import pytest

from alvo import same_chars


# R1 — Duas palavras têm os mesmos caracteres (comparação por conjunto de caracteres distintos).

# --- Exemplos da docstring (R1) ---

def test_r1_docstring_exemplo_1_true_com_repeticoes_e_caracteres_extras_em_comum():
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') is True


def test_r1_docstring_exemplo_2_true_s1_contem_mais_repeticoes():
    assert same_chars('abcd', 'dddddddabc') is True


def test_r1_docstring_exemplo_3_true_ordem_invertida_dos_argumentos():
    assert same_chars('dddddddabc', 'abcd') is True


def test_r1_docstring_exemplo_4_false_s0_tem_caractere_exclusivo_e():
    assert same_chars('eabcd', 'dddddddabc') is False


def test_r1_docstring_exemplo_5_false_s1_tem_caractere_exclusivo_e():
    assert same_chars('abcd', 'dddddddabce') is False


def test_r1_docstring_exemplo_6_false_s1_nao_tem_e_mas_tem_mais_d():
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddddabc') is False


# --- Caminhos e valores-limite (R1) ---

def test_r1_strings_identicas_retorna_true():
    assert same_chars('abc', 'abc') is True


def test_r1_ambas_vazias_retorna_true():
    # set() == set(): conjuntos vazios são iguais
    assert same_chars('', '') is True


def test_r1_s0_vazia_s1_nao_vazia_retorna_false():
    assert same_chars('', 'a') is False


def test_r1_s1_vazia_s0_nao_vazia_retorna_false():
    assert same_chars('a', '') is False


def test_r1_um_caractere_iguais_retorna_true():
    assert same_chars('a', 'a') is True


def test_r1_um_caractere_diferentes_retorna_false():
    assert same_chars('a', 'b') is False


def test_r1_mesmo_conjunto_com_multiplicidades_diferentes_retorna_true():
    # Comparação é por conjunto, não por contagem de ocorrências
    assert same_chars('aab', 'abbb') is True


def test_r1_mesmo_conjunto_com_contagens_muito_diferentes_retorna_true():
    assert same_chars('a', 'aaaaaaaaaa') is True


def test_r1_subconjunto_proprio_s0_menor_retorna_false():
    assert same_chars('ab', 'abc') is False


def test_r1_subconjunto_proprio_s1_menor_retorna_false():
    assert same_chars('abc', 'ab') is False


def test_r1_caracteres_completamente_disjuntos_retorna_false():
    assert same_chars('abc', 'xyz') is False


def test_r1_diferenca_de_caixa_retorna_false():
    # Comparação é sensível a maiúsculas/minúsculas
    assert same_chars('abc', 'ABC') is False


def test_r1_diferenca_de_caixa_parcial_retorna_false():
    assert same_chars('aBc', 'abc') is False


def test_r1_caracteres_unicode_iguais_retorna_true():
    assert same_chars('çãé', 'éçã') is True


def test_r1_caracteres_unicode_diferentes_retorna_false():
    assert same_chars('çã', 'çá') is False


def test_r1_espacos_sao_caracteres_considerados():
    assert same_chars('a b', 'ab') is False
    assert same_chars('a b', 'b a') is True


def test_r1_digitos_e_simbolos_sao_considerados():
    assert same_chars('a1!', '1!a') is True
    assert same_chars('a1!', '1a') is False


def test_r1_string_com_um_caractere_extra_no_fim_retorna_false():
    assert same_chars('abcd', 'dddddddabce') is False


def test_r1_comparacao_simetrica_com_argumentos_trocados():
    assert same_chars('eabcd', 'dddddddabc') is same_chars('dddddddabc', 'eabcd') is False
    assert same_chars('abcd', 'dddddddabc') is same_chars('dddddddabc', 'abcd') is True
