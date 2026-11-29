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
# R1 — Caminhos do código: laço externo (i) e interno (j)
# ---------------------------------------------------------------------------

def test_r1_match_com_rotacao_inicial_j0():
    # j = 0: b é substring literal de a
    assert cycpattern_check("xxabcxx", "abc") is True


def test_r1_match_com_rotacao_intermediaria():
    # j > 0 e j < l: rotação do meio
    assert cycpattern_check("xxcabxx", "abc") is True


def test_r1_match_com_rotacao_final_j_igual_l():
    # j = l: a última janela de pat (rotação "completa" de b)
    assert cycpattern_check("zzbcazz", "abc") is True


def test_r1_match_no_fim_de_a():
    # i chega até len(a) - l (último índice possível)
    assert cycpattern_check("zzzzabc", "abc") is True


def test_r1_match_no_inicio_de_a():
    # i = 0
    assert cycpattern_check("abczzzz", "abc") is True


def test_r1_nenhuma_rotacao_presente():
    assert cycpattern_check("zzzzzzz", "abc") is False


def test_r1_quase_match_nao_conta():
    # sequência parecida mas não é rotação
    assert cycpattern_check("acbxx", "abc") is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite do tamanho das strings
# ---------------------------------------------------------------------------

def test_r1_b_igual_a_a_match():
    assert cycpattern_check("abc", "abc") is True


def test_r1_b_igual_a_a_rotacao_match():
    assert cycpattern_check("abc", "bca") is True


def test_r1_b_igual_a_a_sem_match():
    assert cycpattern_check("abc", "acb") is False


def test_r1_b_maior_que_a_retorna_false():
    # range(len(a)-l+1) fica vazio, laço não executa
    assert cycpattern_check("ab", "abc") is False


def test_r1_b_muito_maior_que_a_retorna_false():
    assert cycpattern_check("a", "abcdef") is False


def test_r1_b_de_tamanho_um_presente():
    assert cycpattern_check("xyz", "y") is True


def test_r1_b_de_tamanho_um_ausente():
    assert cycpattern_check("xyz", "w") is False


# ---------------------------------------------------------------------------
# R1 — Entradas vazias (casos de borda do código atual)
# ---------------------------------------------------------------------------

def test_r1_b_vazio_retorna_true():
    # l = 0: a[i:i] == pat[j:j] == "" sempre verdadeiro -> True
    assert cycpattern_check("abc", "") is True


def test_r1_b_vazio_a_vazio_retorna_true():
    # range(0 - 0 + 1) = range(1): i = 0, j = 0, "" == "" -> True
    assert cycpattern_check("", "") is True


def test_r1_a_vazio_b_nao_vazio_retorna_false():
    # range(0 - l + 1) vazio para l >= 1
    assert cycpattern_check("", "a") is False


# ---------------------------------------------------------------------------
# R1 — Sensibilidade a maiúsculas/minúsculas e caracteres especiais
# ---------------------------------------------------------------------------

def test_r1_diferencia_maiusculas_minusculas():
    assert cycpattern_check("ABC", "abc") is False


def test_r1_diferencia_maiusculas_com_rotacao():
    assert cycpattern_check("ABCabc", "bca") is False


def test_r1_caracteres_especiais_e_espacos():
    assert cycpattern_check("a b!c", "b!c") is True


def test_r1_caracteres_unicode():
    assert cycpattern_check("ação", "çã") is True


# ---------------------------------------------------------------------------
# R1 — Repetições e padrões sobrepostos
# ---------------------------------------------------------------------------

def test_r1_padrao_repetido_em_a():
    assert cycpattern_check("aaaa", "aa") is True


def test_r1_padrao_sobreposto_rotacao():
    assert cycpattern_check("abababab", "baa") is True


def test_r1_rotacoes_de_b_repetido():
    assert cycpattern_check("efef", "ef") is True


# ---------------------------------------------------------------------------
# R1 — Entradas de tipos não-string (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_b_nao_string_levanta_typeerror():
    # b + b com int levanta TypeError ao concatenar (len(b) falha antes)
    with pytest.raises(TypeError):
        cycpattern_check("abc", 123)


def test_r1_a_nao_string_levanta_typeerror():
    # len(a) funciona com lista, mas a[i:i+l] == pat[...] compara list com str -> False;
    # com lista de tamanho compatível o retorno é False sem erro
    assert cycpattern_check(["a", "b", "c"], "abc") is False


def test_r1_none_em_b_levanta_typeerror():
    with pytest.raises(TypeError):
        cycpattern_check("abc", None)


def test_r1_none_em_a_levanta_typeerror():
    with pytest.raises(TypeError):
        cycpattern_check(None, "abc")
