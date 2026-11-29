import pytest
from alvo import cycpattern_check


# ---------------------------------------------------------------------------
# R1 — Retorna True se b ou alguma rotação de b for substring de a.
# Exemplos oficiais da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_abcd_abd_false():
    assert cycpattern_check("abcd", "abd") is False


def test_r1_exemplo_docstring_hello_ell_true():
    assert cycpattern_check("hello", "ell") is True


def test_r1_exemplo_docstring_whassup_psus_false():
    assert cycpattern_check("whassup", "psus") is False


def test_r1_exemplo_docstring_abab_baa_true():
    assert cycpattern_check("abab", "baa") is True


def test_r1_exemplo_docstring_efef_eeff_false():
    assert cycpattern_check("efef", "eeff") is False


def test_r1_exemplo_docstring_himenss_simen_true():
    assert cycpattern_check("himenss", "simen") is True


# ---------------------------------------------------------------------------
# R1 — Caminho de retorno True via correspondência direta (rotação 0, j = 0)
# ---------------------------------------------------------------------------

def test_r1_b_e_substring_direta_de_a_retorna_true():
    assert cycpattern_check("hello", "ell") is True


def test_r1_b_igual_a_a_retorna_true():
    assert cycpattern_check("abc", "abc") is True


def test_r1_b_no_inicio_de_a_retorna_true():
    assert cycpattern_check("abcdef", "abc") is True


def test_r1_b_no_fim_de_a_retorna_true():
    assert cycpattern_check("xyzabc", "abc") is True


# ---------------------------------------------------------------------------
# R1 — Caminho de retorno True via rotação (j > 0)
# ---------------------------------------------------------------------------

def test_r1_rotacao_encontrada_em_a_retorna_true():
    # "bca" é rotação de "abc" e aparece em "xbcay"
    assert cycpattern_check("xbcay", "abc") is True


def test_r1_ultima_rotacao_encontrada_retorna_true():
    # "cab" é a última rotação de "abc" (j = len(b)) e aparece em "xcaby"
    assert cycpattern_check("xcaby", "abc") is True


def test_r1_rotacao_no_inicio_de_a_retorna_true():
    assert cycpattern_check("bcadef", "abc") is True


def test_r1_rotacao_no_fim_de_a_retorna_true():
    assert cycpattern_check("defbca", "abc") is True


# ---------------------------------------------------------------------------
# R1 — Caminho de retorno False (nenhuma rotação encontrada)
# ---------------------------------------------------------------------------

def test_r1_nenhuma_rotacao_presente_retorna_false():
    assert cycpattern_check("abcd", "xyz") is False


def test_r1_b_com_caracteres_fora_de_a_retorna_false():
    assert cycpattern_check("aaaa", "b") is False


def test_r1_rotacao_parcial_nao_basta_retorna_false():
    # "ab" aparece em "abcd" mas "abd" não é substring nem rotação
    assert cycpattern_check("abcd", "abd") is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite de tamanho (len(a) vs len(b))
# ---------------------------------------------------------------------------

def test_r1_a_igual_a_b_mesmo_conteudo_true():
    assert cycpattern_check("ab", "ab") is True


def test_r1_a_igual_a_b_rotacao_true():
    # "ba" é rotação de "ab" e len(a) == len(b)
    assert cycpattern_check("ab", "ba") is True


def test_r1_a_igual_a_b_diferente_false():
    assert cycpattern_check("ab", "ac") is False


def test_r1_b_maior_que_a_retorna_false():
    # range(len(a) - l + 1) é range(<=0) -> laço não executa
    assert cycpattern_check("ab", "abc") is False


def test_r1_b_muito_maior_que_a_retorna_false():
    assert cycpattern_check("a", "abcdef") is False


def test_r1_b_um_caractere_em_a_de_um_caractere_true():
    assert cycpattern_check("a", "a") is True


def test_r1_b_um_caractere_nao_presente_false():
    assert cycpattern_check("a", "b") is False


def test_r1_b_um_caractere_presente_em_a_maior_true():
    assert cycpattern_check("xyzq", "q") is True


# ---------------------------------------------------------------------------
# R1 — Valores-limite de vazio
# ---------------------------------------------------------------------------

def test_r1_b_vazio_retorna_true():
    # l = 0: a[i:i] == "" == pat[j:j] para todo i, j -> True se len(a)+1 >= 1
    assert cycpattern_check("abc", "") is True


def test_r1_a_vazio_b_vazio_retorna_true():
    assert cycpattern_check("", "") is True


def test_r1_a_vazio_b_nao_vazio_retorna_false():
    assert cycpattern_check("", "a") is False


# ---------------------------------------------------------------------------
# R1 — Sensibilidade a maiúsculas/minúsculas (comparação exata de caracteres)
# ---------------------------------------------------------------------------

def test_r1_comparacao_sensivel_a_caixa_false():
    assert cycpattern_check("Hello", "ell") is True
    assert cycpattern_check("HELLO", "ell") is False


def test_r1_comparacao_sensivel_a_caixa_em_b_false():
    assert cycpattern_check("hello", "ELL") is False


# ---------------------------------------------------------------------------
# R1 — Caracteres repetidos e padrões periódicos
# ---------------------------------------------------------------------------

def test_r1_todos_iguais_rotacao_trivial_true():
    assert cycpattern_check("aaaa", "aa") is True


def test_r1_padrao_periodico_true():
    assert cycpattern_check("abababab", "baa") is True


def test_r1_padrao_periodico_sem_rotacao_false():
    assert cycpattern_check("efef", "eeff") is False


# ---------------------------------------------------------------------------
# R1 — Entradas com caracteres especiais e espaços
# ---------------------------------------------------------------------------

def test_r1_espacos_tratados_como_caracteres_true():
    assert cycpattern_check("a b c", "b c") is True






def test_r1_digitos_false():
    assert cycpattern_check("123456", "1357") is False


def test_r1_unicode_true():
    assert cycpattern_check("ação", "çãoa") is True


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_a_none_levanta_typeerror():
    with pytest.raises(TypeError):
        cycpattern_check(None, "abc")


def test_r1_b_none_levanta_typeerror():
    with pytest.raises(TypeError):
        cycpattern_check("abc", None)


def test_r1_a_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        cycpattern_check(123, "abc")


def test_r1_b_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        cycpattern_check("abc", 123)


def test_r1_a_lista_com_b_string_levanta_typeerror():
    # len() funciona com lista, mas b + b concatena str + str; a[i:i+l] é lista
    # e pat[j:j+l] é str -> comparação retorna False sem erro
    assert cycpattern_check(["a", "b", "c"], "ab") is False


def test_r1_a_tupla_retorna_false_sem_erro():
    assert cycpattern_check(("a", "b"), "ab") is False
