import pytest
from alvo import reverse_delete


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_abcde_ae():
    assert reverse_delete("abcde", "ae") == ('bcd', False)


def test_r1_exemplo_docstring_abcdef_b():
    assert reverse_delete("abcdef", "b") == ('acdef', False)


def test_r1_exemplo_docstring_abcdedcba_ab():
    assert reverse_delete("abcdedcba", "ab") == ('cdedc', True)


# ---------------------------------------------------------------------------
# R1 - Remoção de caracteres (laço de filtragem / condição `char not in c`)
# ---------------------------------------------------------------------------

def test_r1_remove_todas_ocorrencias_do_caractere():
    # Caractere repetido em s deve ser removido em todas as posições
    assert reverse_delete("aabbaa", "a") == ('bb', True)


def test_r1_caractere_de_c_ausente_em_s_nao_altera_s():
    assert reverse_delete("abc", "z") == ('abc', False)


def test_r1_conjunto_c_com_varios_caracteres_todos_removidos():
    assert reverse_delete("abcdef", "abcdef") == ('', True)


def test_r1_remocao_parcial_preserva_ordem_original():
    assert reverse_delete("hello world", "lo") == ('he wrd', False)


def test_r1_caractere_de_c_comparado_individualmente_nao_como_substring():
    # c = "ab" significa remover 'a' OU 'b'; "ab" como substring não é removida
    assert reverse_delete("xaby", "ab") == ('xy', False)


def test_r1_remocao_considera_sensibilidade_a_maiuscula():
    # 'A' e 'a' são caracteres distintos
    assert reverse_delete("aAaA", "a") == ('AA', True)


# ---------------------------------------------------------------------------
# R1 - Verificação de palíndromo (`s[::-1] == s`)
# ---------------------------------------------------------------------------

def test_r1_palindromo_ímpar_retorna_true():
    assert reverse_delete("abcba", "z") == ('abcba', True)


def test_r1_palindromo_par_retorna_true():
    assert reverse_delete("abba", "z") == ('abba', True)


def test_r1_nao_palindromo_retorna_false():
    assert reverse_delete("abc", "z") == ('abc', False)


def test_r1_resultado_com_um_unico_caractere_e_palindromo():
    assert reverse_delete("aXbbb", "Xb") == ('a', True)


# ---------------------------------------------------------------------------
# R1 - Valores-limite de entrada (strings vazias, c vazio, s vazio)
# ---------------------------------------------------------------------------

def test_r1_limite_s_vazio_e_c_vazio():
    # String vazia é palíndromo
    assert reverse_delete("", "") == ('', True)


def test_r1_limite_s_vazio_c_nao_vazio():
    assert reverse_delete("", "abc") == ('', True)


def test_r1_limite_c_vazio_nao_remove_nada():
    assert reverse_delete("abcde", "") == ('abcde', False)


def test_r1_limite_c_vazio_com_palindromo_em_s():
    assert reverse_delete("racecar", "") == ('racecar', True)


def test_r1_limite_todos_caracteres_removidos_resulta_vazio_palindromo():
    assert reverse_delete("xyz", "xyz") == ('', True)


def test_r1_limite_um_caractere_em_s_nao_removido_e_palindromo():
    assert reverse_delete("a", "b") == ('a', True)


def test_r1_limite_um_caractere_em_s_removido_resulta_vazio():
    assert reverse_delete("a", "a") == ('', True)


def test_r1_limite_dois_caracteres_iguais_palindromo():
    assert reverse_delete("aa", "b") == ('aa', True)


def test_r1_limite_dois_caracteres_diferentes_nao_palindromo():
    assert reverse_delete("ab", "c") == ('ab', False)


# ---------------------------------------------------------------------------
# R1 - Entradas com caracteres especiais e espaços
# ---------------------------------------------------------------------------

def test_r1_espacos_sao_tratados_como_caracteres_comuns():
    assert reverse_delete("a b a", " ") == ('aba', True)


def test_r1_digitos_e_simbolos_removidos_corretamente():
    assert reverse_delete("a1b2c3", "123") == ('abc', False)


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual: a função não valida tipos)
# ---------------------------------------------------------------------------

def test_r1_entrada_invalida_s_none_levanta_type_error():
    with pytest.raises(TypeError):
        reverse_delete(None, "a")


def test_r1_entrada_invalida_c_none_levanta_type_error():
    with pytest.raises(TypeError):
        reverse_delete("abc", None)


def test_r1_entrada_invalida_s_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        reverse_delete(123, "a")


def test_r1_entrada_invalida_c_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        reverse_delete("abc", 1)
