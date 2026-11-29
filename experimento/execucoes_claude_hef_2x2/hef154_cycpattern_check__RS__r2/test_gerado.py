import pytest
from alvo import cycpattern_check


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento principal)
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
# R1 - Caminho: laço externo nao executa (len(a) < len(b))
# range(len(a) - l + 1) vazio -> retorna False
# ---------------------------------------------------------------------------

def test_r1_a_menor_que_b_retorna_false():
    assert cycpattern_check("ab", "abcd") is False


def test_r1_a_um_caractere_menor_que_b_retorna_false():
    assert cycpattern_check("abc", "abcd") is False


# ---------------------------------------------------------------------------
# R1 - Valor-limite: len(a) == len(b)
# range(1) -> apenas i=0 ; verifica igualdade exata e rotacoes
# ---------------------------------------------------------------------------

def test_r1_mesmo_tamanho_iguais_true():
    assert cycpattern_check("abc", "abc") is True


def test_r1_mesmo_tamanho_rotacao_true():
    assert cycpattern_check("abc", "bca") is True


def test_r1_mesmo_tamanho_rotacao_outra_true():
    assert cycpattern_check("abc", "cab") is True


def test_r1_mesmo_tamanho_diferentes_false():
    assert cycpattern_check("abc", "abd") is False


def test_r1_mesmo_tamanho_anagrama_nao_rotacao_false():
    assert cycpattern_check("abc", "acb") is False


# ---------------------------------------------------------------------------
# R1 - Valor-limite: b vazio (l = 0)
# range(len(a)+1) ; a[i:i] == "" == pat[j:j] -> True na primeira iteracao
# ---------------------------------------------------------------------------

def test_r1_b_vazio_retorna_true():
    assert cycpattern_check("abc", "") is True


def test_r1_ambos_vazios_retorna_true():
    assert cycpattern_check("", "") is True


def test_r1_a_vazio_b_nao_vazio_retorna_false():
    assert cycpattern_check("", "a") is False


# ---------------------------------------------------------------------------
# R1 - Valor-limite: a e b com um caractere
# ---------------------------------------------------------------------------

def test_r1_um_caractere_iguais_true():
    assert cycpattern_check("a", "a") is True


def test_r1_um_caractere_diferentes_false():
    assert cycpattern_check("a", "b") is False


# ---------------------------------------------------------------------------
# R1 - Caminho: substring encontrada no meio / inicio / fim de a
# ---------------------------------------------------------------------------

def test_r1_match_no_inicio_true():
    assert cycpattern_check("abcxyz", "abc") is True


def test_r1_match_no_meio_true():
    assert cycpattern_check("xxabcxx", "abc") is True


def test_r1_match_no_fim_true():
    assert cycpattern_check("xyzabc", "abc") is True


# ---------------------------------------------------------------------------
# R1 - Caminho: rotacao encontrada em posicoes diferentes de pat (j)
# ---------------------------------------------------------------------------

def test_r1_rotacao_j_zero_original_true():
    assert cycpattern_check("xxbcaxx", "abc") is True


def test_r1_rotacao_j_intermediario_true():
    assert cycpattern_check("xxcabxx", "abc") is True


def test_r1_rotacao_ultima_true():
    assert cycpattern_check("xxbcxx", "bcx") is True


# ---------------------------------------------------------------------------
# R1 - Caracteres repetidos e padroes com sobreposicao
# ---------------------------------------------------------------------------

def test_r1_padrao_repetido_true():
    assert cycpattern_check("aaaa", "aa") is True


def test_r1_padrao_repetido_com_rotacao_true():
    assert cycpattern_check("abab", "aba") is True


def test_r1_nao_encontrado_com_repeticao_false():
    assert cycpattern_check("aaaa", "ab") is False


# ---------------------------------------------------------------------------
# R1 - Sensibilidade a maiusculas/minusculas (comparacao exata)
# ---------------------------------------------------------------------------

def test_r1_case_sensitive_false():
    assert cycpattern_check("ABC", "abc") is False


def test_r1_case_sensitive_mesma_caixa_true():
    assert cycpattern_check("ABC", "BCA") is True


# ---------------------------------------------------------------------------
# R1 - Caracteres nao alfabeticos e unicode
# ---------------------------------------------------------------------------

def test_r1_espacos_tratados_como_caracteres_true():
    assert cycpattern_check("a b c", " ca") is True


def test_r1_digitos_true():
    assert cycpattern_check("12345", "451") is True


def test_r1_unicode_true():
    assert cycpattern_check("açúcar", "úca") is True


def test_r1_unicode_false():
    assert cycpattern_check("açúcar", "xyz") is False


# ---------------------------------------------------------------------------
# R1 - Entradas invalidas: tipos nao-string
# O codigo usa len(), +, slicing e ==; para None/int levanta TypeError.
# ---------------------------------------------------------------------------

def test_r1_b_none_levanta_type_error():
    with pytest.raises(TypeError):
        cycpattern_check("abc", None)


def test_r1_a_none_levanta_type_error():
    with pytest.raises(TypeError):
        cycpattern_check(None, "abc")


def test_r1_a_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        cycpattern_check(123, "abc")


def test_r1_b_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        cycpattern_check("abc", 1)
