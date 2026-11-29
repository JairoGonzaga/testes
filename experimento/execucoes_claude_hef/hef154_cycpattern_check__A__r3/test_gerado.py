import pytest
from alvo import cycpattern_check


# R1 — Casos de exemplo da docstring

def test_r1_abcd_abd_false():
    # "abd" e suas rotações ("bda", "dab") não aparecem em "abcd"
    assert cycpattern_check("abcd", "abd") is False


def test_r1_hello_ell_true():
    # "ell" é substring literal de "hello"
    assert cycpattern_check("hello", "ell") is True


def test_r1_whassup_psus_false():
    # "psus" e suas rotações ("susp", "uspS"...) não aparecem em "whassup"
    assert cycpattern_check("whassup", "psus") is False


def test_r1_abab_baa_true():
    # rotação "aba" de "baa" ... "aab"/"aba": "aba" é substring de "abab"
    assert cycpattern_check("abab", "baa") is True


def test_r1_efef_eeff_false():
    # nenhuma rotação de "eeff" ("effe", "ffee", "feef") ocorre em "efef"
    assert cycpattern_check("efef", "eeff") is False


def test_r1_himenss_simen_true():
    # rotação "mens" de "simen"... "mens" é substring de "himenss"
    assert cycpattern_check("himenss", "simen") is True


# R1 — Valores-limite e casos de borda

def test_r1_identical_words_true():
    # a própria palavra é uma rotação (rotação zero) de si mesma
    assert cycpattern_check("abc", "abc") is True


def test_r1_pattern_equals_whole_word_rotation_true():
    # uma rotação da palavra inteira ocorre como substring dela mesma
    assert cycpattern_check("abc", "bca") is True


def test_r1_pattern_longer_than_word_false():
    # padrão mais longo que a palavra não pode ser substring
    assert cycpattern_check("ab", "abcd") is False


def test_r1_single_char_present_true():
    assert cycpattern_check("xyz", "y") is True


def test_r1_single_char_absent_false():
    assert cycpattern_check("xyz", "w") is False


def test_r1_rotation_wraps_around_true():
    # "dab" é rotação de "abd" e ocorre em "xdabx"
    assert cycpattern_check("xdabx", "abd") is True


def test_r1_rotation_not_contiguous_false():
    # as letras de "abd" existem em "adb" mas não há rotação contígua
    assert cycpattern_check("adbx", "abd") is False
