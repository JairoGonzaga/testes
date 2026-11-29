import pytest
from alvo import cycpattern_check


# R1 — Retorna True se a segunda palavra ou qualquer uma de suas rotações
# for substring da primeira palavra; caso contrário, False.

# --- Exemplos da docstring ---

def test_r1_exemplo_abcd_abd_retorna_false():
    assert cycpattern_check("abcd", "abd") is False


def test_r1_exemplo_hello_ell_retorna_true():
    assert cycpattern_check("hello", "ell") is True


def test_r1_exemplo_whassup_psus_retorna_false():
    assert cycpattern_check("whassup", "psus") is False


def test_r1_exemplo_abab_baa_retorna_true():
    assert cycpattern_check("abab", "baa") is True


def test_r1_exemplo_efef_eeff_retorna_false():
    assert cycpattern_check("efef", "eeff") is False


def test_r1_exemplo_himenss_simen_retorna_true():
    assert cycpattern_check("himenss", "simen") is True


# --- Casos derivados da regra: substring direta (sem rotação) ---

def test_r1_segunda_palavra_e_substring_direta_retorna_true():
    assert cycpattern_check("abcdef", "cde") is True


def test_r1_segunda_palavra_igual_a_primeira_retorna_true():
    assert cycpattern_check("abc", "abc") is True


# --- Casos derivados da regra: rotação da segunda palavra ---

def test_r1_primeira_rotacao_da_segunda_e_substring_retorna_true():
    # rotações de "bca": "bca", "cab", "abc"; "abc" está em "xxabcxx"
    assert cycpattern_check("xxabcxx", "bca") is True


def test_r1_ultima_rotacao_da_segunda_e_substring_retorna_true():
    # rotações de "bca": "bca", "cab", "abc"; "cab" está em "zzcabzz"
    assert cycpattern_check("zzcabzz", "bca") is True


# --- Valores-limite ---

def test_r1_segunda_palavra_vazia_retorna_true():
    # string vazia é substring de qualquer string
    assert cycpattern_check("abc", "") is True


def test_r1_ambas_vazias_retorna_true():
    assert cycpattern_check("", "") is True


def test_r1_primeira_vazia_segunda_nao_vazia_retorna_false():
    assert cycpattern_check("", "a") is False


def test_r1_segunda_maior_que_primeira_retorna_false():
    assert cycpattern_check("ab", "abcd") is False


def test_r1_segunda_palavra_com_um_caractere_presente_retorna_true():
    assert cycpattern_check("abc", "b") is True


def test_r1_segunda_palavra_com_um_caractere_ausente_retorna_false():
    assert cycpattern_check("abc", "z") is False


# --- Caso negativo: nenhuma rotação presente ---

def test_r1_nenhuma_rotacao_presente_retorna_false():
    # rotações de "ab": "ab", "ba"; nenhuma está em "acbd"
    assert cycpattern_check("acbd", "ab") is False
