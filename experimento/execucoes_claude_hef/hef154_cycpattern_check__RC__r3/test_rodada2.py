import pytest
from alvo import cycpattern_check


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_docstring_abcd_abd_false():
    assert cycpattern_check("abcd", "abd") is False


def test_r1_docstring_hello_ell_true():
    assert cycpattern_check("hello", "ell") is True


def test_r1_docstring_whassup_psus_false():
    assert cycpattern_check("whassup", "psus") is False


def test_r1_docstring_abab_baa_true():
    assert cycpattern_check("abab", "baa") is True


def test_r1_docstring_efef_eeff_false():
    assert cycpattern_check("efef", "eeff") is False


def test_r1_docstring_himenss_simen_true():
    assert cycpattern_check("himenss", "simen") is True


# ---------------------------------------------------------------------------
# R1 — Caminhos do código: substring direta (rotação 0, j = 0)
# ---------------------------------------------------------------------------

def test_r1_direct_substring_match_at_start():
    # b aparece exatamente no início de a (i = 0, j = 0)
    assert cycpattern_check("abcdef", "abc") is True


def test_r1_direct_substring_match_at_end():
    # b aparece exatamente no final de a
    assert cycpattern_check("xxxabc", "abc") is True


def test_r1_direct_substring_match_in_middle():
    assert cycpattern_check("xxabcxx", "abc") is True


def test_r1_identical_strings_true():
    assert cycpattern_check("abc", "abc") is True


# ---------------------------------------------------------------------------
# R1 — Caminhos do código: rotações de b (j > 0)
# ---------------------------------------------------------------------------

def test_r1_rotation_j1_match():
    # rotação "bca" de "abc" aparece em "xbcay"
    assert cycpattern_check("xbcay", "abc") is True


def test_r1_rotation_j2_match():
    # rotação "cab" de "abc" aparece em "xcabx"
    assert cycpattern_check("xcabx", "abc") is True


def test_r1_rotation_last_index_match():
    # última rotação possível (j = len(b)) equivale a b novamente
    assert cycpattern_check("cab" + "zz", "abc") is True


def test_r1_rotation_only_at_end_of_a():
    assert cycpattern_check("zzbca", "abc") is True


# ---------------------------------------------------------------------------
# R1 — Caminhos do código: nenhuma correspondência (retorno False final)
# ---------------------------------------------------------------------------

def test_r1_no_match_returns_false():
    assert cycpattern_check("xyz", "abc") is False


def test_r1_no_match_similar_letters_only():
    assert cycpattern_check("aaaa", "abc") is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite de tamanho (len(a) - l + 1 no range)
# ---------------------------------------------------------------------------

def test_r1_len_a_equals_len_b_match():
    # range(len(a) - l + 1) = range(1): só i = 0 é testado
    assert cycpattern_check("bca", "abc") is True


def test_r1_len_a_equals_len_b_no_match():
    assert cycpattern_check("xyz", "abc") is False


def test_r1_len_a_one_less_than_len_b_returns_false():
    # len(a) - l + 1 <= 0: laço externo não executa
    assert cycpattern_check("ab", "abc") is False


def test_r1_len_a_one_more_than_len_b_match_at_limit():
    # range(2): i = 0 e i = 1 são testados; match só em i = 1
    assert cycpattern_check("xbca", "abc") is True


def test_r1_match_only_at_last_possible_window():
    # janela válida mais à direita é a[len(a)-l:]
    assert cycpattern_check("zzzbca", "abc") is True


# ---------------------------------------------------------------------------
# R1 — Valores-limite de b (len(b) == 1 e l + 1 no range interno)
# ---------------------------------------------------------------------------

def test_r1_single_char_b_present():
    assert cycpattern_check("hello", "h") is True


def test_r1_single_char_b_absent():
    assert cycpattern_check("hello", "z") is False


def test_r1_single_char_b_rotation_equals_itself():
    # com l = 1, todas as rotações são iguais; j ∈ {0, 1} é testado
    assert cycpattern_check("aaa", "a") is True


# ---------------------------------------------------------------------------
# R1 — Entradas vazias (casos-limite de tamanho zero)
# ---------------------------------------------------------------------------

def test_r1_empty_b_returns_true():
    # l = 0: range(len(a) + 1) executa; a[i:i] == pat[j:j] == "" sempre
    assert cycpattern_check("abc", "") is True


def test_r1_empty_a_nonempty_b_returns_false():
    # len(a) - l + 1 <= 0: laço externo não executa
    assert cycpattern_check("", "abc") is False


def test_r1_both_empty_returns_true():
    assert cycpattern_check("", "") is True


def test_r1_empty_b_with_nonempty_a_returns_true():
    assert cycpattern_check("x", "") is True


# ---------------------------------------------------------------------------
# R1 — Sensibilidade a maiúsculas/minúsculas e caracteres especiais
# ---------------------------------------------------------------------------

def test_r1_case_sensitive_no_match():
    assert cycpattern_check("ABC", "abc") is False


def test_r1_case_sensitive_match():
    assert cycpattern_check("aBc", "aBc") is True


def test_r1_special_characters_match():
    assert cycpattern_check("a!b@c#", "!b@") is True


def test_r1_whitespace_is_significant():
    assert cycpattern_check("a b c", "bca") is False
    assert cycpattern_check("a b c", " b ") is True


# ---------------------------------------------------------------------------
# R1 — Entradas não-string (comportamento atual: erro de tipo)
# ---------------------------------------------------------------------------

def test_r1_none_a_raises_type_error():
    with pytest.raises(TypeError):
        cycpattern_check(None, "abc")


def test_r1_none_b_raises_type_error():
    with pytest.raises(TypeError):
        cycpattern_check("abc", None)


def test_r1_int_input_raises_type_error():
    with pytest.raises(TypeError):
        cycpattern_check(123, "abc")


# ---- testes adicionais (rodada 1) ----
# Nenhum teste adicional: as mutações nas linhas 15 e 16 são equivalentes
# ao código original em termos de valor de retorno, portanto não podem ser
# detectadas por testes de comportamento.


# ---- testes adicionais (rodada 2) ----
# Nenhum teste novo: as mutações das linhas 15 e 16 são equivalentes ao original.
