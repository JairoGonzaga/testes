import pytest
from alvo import cycpattern_check


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento principal)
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
# R1 - Caminhos do código: `l = len(b)`, laço externo, laço interno, retorno
# ---------------------------------------------------------------------------

def test_r1_match_sem_rotacao_substring_exata():
    # Caso j = 0 (sem rotação): b é substring literal de a
    assert cycpattern_check("xxabcxx", "abc") is True


def test_r1_match_na_primeira_posicao():
    # i = 0 no laço externo
    assert cycpattern_check("abcdef", "abc") is True


def test_r1_match_na_ultima_posicao_possivel():
    # i = len(a) - l, último índice válido do laço externo
    assert cycpattern_check("xxxxabc", "abc") is True


def test_r1_match_com_rotacao_no_fim_de_b():
    # Caso j = l - 1 (última rotação, pat[j:j+l] termina no fim de pat)
    # b = "abc", rotação "cab" está em a
    assert cycpattern_check("zzcabzz", "abc") is True


def test_r1_match_rotacao_que_comeca_no_meio_de_b():
    # j intermediário: rotação "bca" de "abc"
    assert cycpattern_check("qqbcaqq", "abc") is True


def test_r1_sem_match_quando_nenhuma_rotacao_existe():
    assert cycpattern_check("abcdef", "xyz") is False


def test_r1_sem_match_quando_a_e_menor_que_b():
    # len(a) - l + 1 <= 0: laço externo nem executa -> False
    assert cycpattern_check("ab", "abc") is False


def test_r1_a_igual_b_match():
    # len(a) == l: laço externo executa exatamente uma vez
    assert cycpattern_check("abc", "abc") is True


def test_r1_a_igual_b_sem_match():
    assert cycpattern_check("abd", "abc") is False


def test_r1_a_igual_b_rotacao_match():
    # a é rotação de b
    assert cycpattern_check("bca", "abc") is True


def test_r1_a_maior_que_b_so_com_rotacao_no_limite_direito():
    # Valor-limite: a tem exatamente l+1 caracteres, rotação só aparece no fim
    assert cycpattern_check("xabc", "bca") is True


# ---------------------------------------------------------------------------
# R1 - Entradas vazias e casos-limite de tamanho
# ---------------------------------------------------------------------------

def test_r1_b_vazio_retorna_true():
    # l = 0: a[i:i] == pat[j:j] == "" sempre, laço externo executa len(a)+1 vezes
    assert cycpattern_check("abc", "") is True


def test_r1_a_vazio_b_vazio_retorna_true():
    # range(0 - 0 + 1) = range(1): i=0, j=0, "" == "" -> True
    assert cycpattern_check("", "") is True


def test_r1_a_vazio_b_nao_vazio_retorna_false():
    assert cycpattern_check("", "a") is False


def test_r1_b_de_um_caractere_presente():
    assert cycpattern_check("xyz", "y") is True


def test_r1_b_de_um_caractere_ausente():
    assert cycpattern_check("xyz", "q") is False


# ---------------------------------------------------------------------------
# R1 - Sensibilidade a maiúsculas/minúsculas e caracteres especiais
# ---------------------------------------------------------------------------

def test_r1_comparacao_sensivel_a_caixa():
    assert cycpattern_check("ABC", "abc") is False






# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: TypeError vindo de len/+)
# ---------------------------------------------------------------------------

def test_r1_entrada_invalida_none_em_b_levanta_typeerror():
    with pytest.raises(TypeError):
        cycpattern_check("abc", None)


def test_r1_entrada_invalida_none_em_a_levanta_typeerror():
    with pytest.raises(TypeError):
        cycpattern_check(None, "abc")


def test_r1_entrada_invalida_inteiro_em_b_levanta_typeerror():
    with pytest.raises(TypeError):
        cycpattern_check("abc", 123)


def test_r1_entrada_invalida_inteiro_em_a_levanta_typeerror():
    with pytest.raises(TypeError):
        cycpattern_check(123, "abc")


# ---------------------------------------------------------------------------
# R1 - Tipo de retorno: sempre bool
# ---------------------------------------------------------------------------

def test_r1_retorno_e_bool_quando_true():
    assert type(cycpattern_check("hello", "ell")) is bool


def test_r1_retorno_e_bool_quando_false():
    assert type(cycpattern_check("abcd", "abd")) is bool


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import cycpattern_check


def test_r1_match_apenas_na_ultima_janela_de_a():
    # Só existe correspondência com i = len(a) - l (último índice válido).
    # Com laço externo + 2 o range fica mais longo; o resultado deve continuar True.
    assert cycpattern_check("qqqqxyz", "xyz") is True


def test_r1_nao_match_quando_prefixo_truncado_de_b_esta_no_fim_de_a():
    # O fim de "xxab" contém só "ab" (prefixo truncado de "abc"), não "abc".
    # Uma janela extra que compare fatia curta não pode produzir True.
    assert cycpattern_check("xxab", "abc") is False


def test_r1_nao_match_com_sufixo_de_a_parecido_com_b():
    # a termina com "ca"; b = "abc" não tem rotação "ca" completa de tamanho 3.
    assert cycpattern_check("zzzca", "abc") is False


def test_r1_match_rotacao_no_ultimo_indice_de_a():
    # Rotação "cab" ocupa exatamente as três últimas posições de a.
    assert cycpattern_check("xxxcab", "abc") is True




def test_r1_match_b_de_um_caractere_no_ultimo_indice():
    assert cycpattern_check("abcz", "z") is True


def test_r1_nao_match_b_de_um_caractere_fora_de_a():
    assert cycpattern_check("abc", "z") is False
