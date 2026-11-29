import pytest
from alvo import split_words


# R1 — Se houver espaços em branco, divide por espaço em branco.

def test_r1_split_on_whitespace_with_punctuation():
    assert split_words("Hello world!") == ["Hello", "world!"]


def test_r1_split_on_whitespace_multiple_words():
    assert split_words("one two three") == ["one", "two", "three"]


def test_r1_whitespace_takes_precedence_over_commas():
    # Há espaço e também vírgula: a regra de espaço prevalece.
    assert split_words("Hello, world") == ["Hello,", "world"]


# R1 — Se não houver espaços, divide por vírgulas.

def test_r1_split_on_commas_when_no_whitespace():
    assert split_words("Hello,world!") == ["Hello", "world!"]


def test_r1_split_on_commas_multiple_commas():
    assert split_words("a,b,c") == ["a", "b", "c"]


# R1 — Se não houver espaços nem vírgulas, retorna a contagem de letras
# minúsculas de ordem ímpar no alfabeto (ord('a') = 0, ..., ord('z') = 25).
# Letras de ordem ímpar: b(1), d(3), f(5), h(7), j(9), l(11), n(13), p(15), r(17), t(19), v(21), x(23), z(25).

def test_r1_count_odd_order_lowercase_letters_example():
    # a(0) b(1) c d(3) e f(5) → b, d, f = 3
    assert split_words("abcdef") == 3


def test_r1_count_odd_order_all_odd_letters():
    # b, d, f, h, j, l, n, p, r, t, v, x, z = 13 letras ímpares
    assert split_words("bdfhjlnprtvxz") == 13


def test_r1_count_odd_order_no_odd_letters():
    # a, c, e, g, i, k, m, o, q, s, u, w, y = todas de ordem par
    assert split_words("acegikmoqsuwy") == 0


def test_r1_count_odd_order_boundary_a_and_z():
    # 'a' tem ordem 0 (par), 'z' tem ordem 25 (ímpar)
    assert split_words("a") == 0
    assert split_words("z") == 1


def test_r1_count_odd_order_ignores_uppercase():
    # Apenas letras minúsculas são contadas.
    assert split_words("ABCDEF") == 0


def test_r1_count_odd_order_mixed_case_only_lowercase_counted():
    # 'b' e 'd' minúsculas contam; 'B' e 'D' maiúsculas não.
    assert split_words("bBdD") == 2


def test_r1_count_odd_order_empty_string_returns_zero():
    # Sem espaços e sem vírgulas, nenhuma letra minúscula de ordem ímpar.
    assert split_words("") == 0
