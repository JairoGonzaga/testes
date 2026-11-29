import pytest
from alvo import reverse_delete


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_abcde_ae():
    assert reverse_delete("abcde", "ae") == ("bcd", False)


def test_r1_exemplo_docstring_abcdef_b():
    assert reverse_delete("abcdef", "b") == ("acdef", False)


def test_r1_exemplo_docstring_abcdedcba_ab():
    assert reverse_delete("abcdedcba", "ab") == ("cdedc", True)


# ---------------------------------------------------------------------------
# R1 - Remoção de caracteres (comparação "char not in c")
# ---------------------------------------------------------------------------

def test_r1_remove_todos_os_caracteres_da_lista_c():
    assert reverse_delete("abcabc", "abc") == ("", True)


def test_r1_remove_apenas_caracteres_presentes_em_c():
    assert reverse_delete("hello", "l") == ("heo", False)


def test_r1_remocao_preserva_ordem_original():
    assert reverse_delete("xaybzc", "abc") == ("xyz", False)


def test_r1_remocao_de_todas_as_ocorrencias_do_caractere():
    assert reverse_delete("aaaaa", "a") == ("", True)


def test_r1_caractere_repetido_em_c_nao_altera_resultado():
    assert reverse_delete("abcde", "aaee") == ("bcd", False)


def test_r1_nenhum_caractere_de_s_em_c_mantem_string_intacta():
    assert reverse_delete("abcde", "xyz") == ("abcde", False)


def test_r1_c_vazio_nao_remove_nada():
    assert reverse_delete("abcde", "") == ("abcde", False)


def test_r1_s_vazio_retorna_string_vazia_e_palindromo():
    assert reverse_delete("", "abc") == ("", True)


def test_r1_s_e_c_vazios():
    assert reverse_delete("", "") == ("", True)


def test_r1_comparacao_e_sensivel_a_maiusculas():
    assert reverse_delete("aAbB", "a") == ("AbB", False)


def test_r1_remove_espacos_quando_espaco_esta_em_c():
    assert reverse_delete("a b c", " ") == ("abc", False)


def test_r1_remove_caracteres_especiais_e_digitos():
    assert reverse_delete("a1b2!c", "12!") == ("abc", False)


def test_r1_c_com_caractere_unicode():
    assert reverse_delete("açaí", "ç") == ("aaí", False)


# ---------------------------------------------------------------------------
# R1 - Verificação de palindromo (comparação s[::-1] == s)
# ---------------------------------------------------------------------------

def test_r1_palindromo_resultante_retorna_true():
    assert reverse_delete("abcdedcba", "ab") == ("cdedc", True)


def test_r1_resultado_palindromo_de_um_caractere():
    assert reverse_delete("ab", "b") == ("a", True)


def test_r1_resultado_palindromo_par():
    assert reverse_delete("abba", "x") == ("abba", True)


def test_r1_resultado_nao_palindromo_par():
    assert reverse_delete("abcd", "x") == ("abcd", False)


def test_r1_resultado_nao_palindromo_impar():
    assert reverse_delete("abc", "x") == ("abc", False)


def test_r1_resultado_palindromo_impar():
    assert reverse_delete("aba", "x") == ("aba", True)


def test_r1_resultado_palindromo_apos_remocao_de_ponta():
    assert reverse_delete("xracecar", "x") == ("racecar", True)


def test_r1_palindromo_de_dois_caracteres_iguais():
    assert reverse_delete("aa", "b") == ("aa", True)


def test_r1_dois_caracteres_diferentes_nao_palindromo():
    assert reverse_delete("ab", "x") == ("ab", False)


# ---------------------------------------------------------------------------
# R1 - Valores-limite de tamanho
# ---------------------------------------------------------------------------

def test_r1_limite_string_de_tamanho_zero():
    assert reverse_delete("", "") == ("", True)


def test_r1_limite_string_de_tamanho_um():
    assert reverse_delete("a", "") == ("a", True)


def test_r1_limite_string_de_tamanho_um_removida():
    assert reverse_delete("a", "a") == ("", True)


def test_r1_limite_string_de_tamanho_dois_nao_removida():
    assert reverse_delete("ab", "") == ("ab", False)


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual do código)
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


def test_r1_entrada_invalida_s_lista_levanta_type_error():
    with pytest.raises(TypeError):
        reverse_delete(["a", "b"], "a")


def test_r1_c_como_lista_de_caracteres_funciona():
    assert reverse_delete("abcde", ["a", "e"]) == ("bcd", False)


def test_r1_c_como_lista_vazia_nao_remove_nada():
    assert reverse_delete("abcde", []) == ("abcde", False)


def test_r1_c_como_tupla_funciona():
    assert reverse_delete("abcdedcba", ("a", "b")) == ("cdedc", True)
