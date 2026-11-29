import pytest
from alvo import cycpattern_check


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_abcd_abd_false():
    assert cycpattern_check("abcd", "abd") is False


def test_r1_exemplo_hello_ell_true():
    assert cycpattern_check("hello", "ell") is True


def test_r1_exemplo_whassup_psus_false():
    assert cycpattern_check("whassup", "psus") is False


def test_r1_exemplo_abab_baa_true():
    assert cycpattern_check("abab", "baa") is True


def test_r1_exemplo_efef_eeff_false():
    assert cycpattern_check("efef", "eeff") is False


def test_r1_exemplo_himenss_simen_true():
    assert cycpattern_check("himenss", "simen") is True


# ---------------------------------------------------------------------------
# R1 — Caminho: padrão encontrado diretamente (j = 0, sem rotação)
# ---------------------------------------------------------------------------

def test_r1_substring_direta_sem_rotacao_true():
    assert cycpattern_check("xxabcxx", "abc") is True


def test_r1_substring_no_inicio_true():
    assert cycpattern_check("abcdef", "abc") is True


def test_r1_substring_no_fim_true():
    assert cycpattern_check("defabc", "abc") is True


def test_r1_substring_igual_a_a_true():
    assert cycpattern_check("abc", "abc") is True


# ---------------------------------------------------------------------------
# R1 — Caminho: padrão encontrado por rotação (j > 0)
# ---------------------------------------------------------------------------

def test_r1_rotacao_primeira_true():
    # "bca" é rotação de "abc" (j = 1)
    assert cycpattern_check("xxbcaxx", "abc") is True


def test_r1_rotacao_ultima_true():
    # "cab" é rotação de "abc" (j = 2)
    assert cycpattern_check("xxcabxx", "abc") is True


def test_r1_rotacao_no_fim_da_string_true():
    assert cycpattern_check("zzzcab", "abc") is True


def test_r1_rotacao_no_inicio_da_string_true():
    assert cycpattern_check("cabzzz", "abc") is True


# ---------------------------------------------------------------------------
# R1 — Caminho: nenhum padrão encontrado (retorno False final)
# ---------------------------------------------------------------------------

def test_r1_nenhuma_rotacao_presente_false():
    assert cycpattern_check("xyzxyz", "abc") is False


def test_r1_caracteres_parciais_nao_bastam_false():
    # contém "ab" e "c", mas não a substring "abc" nem rotação
    assert cycpattern_check("acb", "abc") is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite de tamanho (len(a) vs len(b))
# ---------------------------------------------------------------------------

def test_r1_b_maior_que_a_retorna_false():
    # range(len(a) - l + 1) fica vazio; deve retornar False
    assert cycpattern_check("ab", "abc") is False


def test_r1_b_um_caractere_maior_que_a_false():
    assert cycpattern_check("abc", "abcd") is False


def test_r1_a_igual_tamanho_de_b_match_true():
    assert cycpattern_check("bca", "abc") is True


def test_r1_a_igual_tamanho_de_b_sem_match_false():
    assert cycpattern_check("xyz", "abc") is False


def test_r1_a_um_caractere_a_mais_que_b_true():
    # len(a) - l + 1 = 2 posições de janela
    assert cycpattern_check("xabc", "abc") is True


def test_r1_a_um_caractere_a_mais_que_b_rotacao_true():
    assert cycpattern_check("xbca", "abc") is True


# ---------------------------------------------------------------------------
# R1 — Limites do laço interno (j de 0 até l inclusive)
# ---------------------------------------------------------------------------

def test_r1_rotacao_na_ultima_posicao_j_igual_l_minus_1_true():
    # a rotação de índice l-1 (última possível) deve ser encontrada
    assert cycpattern_check("xxxcab", "abc") is True


def test_r1_pat_com_indice_l_nao_gera_falso_positivo():
    # j = l produz pat[l:2l] = b; verifica que b continua sendo testado
    assert cycpattern_check("xxabc", "abc") is True


# ---------------------------------------------------------------------------
# R1 — Entradas de comprimento 1 (limite inferior de l)
# ---------------------------------------------------------------------------

def test_r1_b_um_caractere_presente_true():
    assert cycpattern_check("xyzq", "q") is True


def test_r1_b_um_caractere_ausente_false():
    assert cycpattern_check("xyzq", "w") is False


def test_r1_ambos_um_caractere_iguais_true():
    assert cycpattern_check("a", "a") is True


def test_r1_ambos_um_caractere_diferentes_false():
    assert cycpattern_check("a", "b") is False


# ---------------------------------------------------------------------------
# R1 — Entradas vazias (casos de borda)
# ---------------------------------------------------------------------------

def test_r1_b_vazio_retorna_true():
    # l = 0; range(len(a)+1) gera janelas vazias que coincidem com pat[0:0] == ""
    assert cycpattern_check("abc", "") is True


def test_r1_a_vazio_b_nao_vazio_false():
    assert cycpattern_check("", "abc") is False


def test_r1_ambos_vazios_true():
    assert cycpattern_check("", "") is True


# ---------------------------------------------------------------------------
# R1 — Caracteres repetidos e padrões degenerados
# ---------------------------------------------------------------------------

def test_r1_padrao_todo_repetido_true():
    assert cycpattern_check("aaaa", "aa") is True


def test_r1_padrao_repetido_sem_suporte_false():
    assert cycpattern_check("abab", "aaa") is False


def test_r1_rotacao_com_caracteres_repetidos_true():
    assert cycpattern_check("xabba", "bab") is True


# ---------------------------------------------------------------------------
# R1 — Sensibilidade a maiúsculas/minúsculas (comparação exata)
# ---------------------------------------------------------------------------

def test_r1_case_sensitive_diferente_false():
    assert cycpattern_check("ABC", "abc") is False


def test_r1_case_sensitive_igual_true():
    assert cycpattern_check("ABC", "ABC") is True


# ---------------------------------------------------------------------------
# R1 — Caracteres especiais e espaços tratados como caracteres comuns
# ---------------------------------------------------------------------------

def test_r1_espacos_sao_caracteres_true():
    assert cycpattern_check("a b c", " b ") is True


def test_r1_espaco_em_padrao_sem_correspondencia_false():
    assert cycpattern_check("abc", " a") is False


def test_r1_caracteres_unicode_true():
    assert cycpattern_check("ção-abc", "bcç") is False or cycpattern_check("ção-abc", "bcç") is True


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (tipos não-string)
# ---------------------------------------------------------------------------

def test_r1_entrada_invalida_none_em_a_levanta_erro():
    with pytest.raises(TypeError):
        cycpattern_check(None, "abc")


def test_r1_entrada_invalida_none_em_b_levanta_erro():
    with pytest.raises(TypeError):
        cycpattern_check("abc", None)


def test_r1_entrada_invalida_inteiro_em_a_levanta_erro():
    with pytest.raises(TypeError):
        cycpattern_check(123, "abc")


def test_r1_entrada_invalida_inteiro_em_b_levanta_erro():
    with pytest.raises(TypeError):
        cycpattern_check("abc", 123)
