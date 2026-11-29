import pytest
from alvo import split_words


# R1 — Quando há espaços em branco, divide por espaço.

def test_r1_split_on_whitespace_example():
    assert split_words("Hello world!") == ["Hello", "world!"]


def test_r1_split_on_whitespace_multiple_words():
    assert split_words("one two three") == ["one", "two", "three"]


def test_r1_whitespace_takes_precedence_over_commas():
    # Existe espaço, então a divisão é por espaço e a vírgula permanece.
    assert split_words("Hello,world! again") == ["Hello,world!", "again"]


# R1 — Quando não há espaços, divide por vírgula.

def test_r1_split_on_commas_example():
    assert split_words("Hello,world!") == ["Hello", "world!"]


def test_r1_split_on_commas_multiple():
    assert split_words("a,b,c") == ["a", "b", "c"]


# R1 — Quando não há espaços nem vírgulas, retorna a contagem de letras
# minúsculas de ordem ímpar (ord('a') = 0, ..., ord('z') = 25).

def test_r1_count_odd_lowercase_example():
    # a=0 (par), b=1 (ímpar), c=2, d=3 (ímpar), e=4, f=5 (ímpar) -> 3
    assert split_words("abcdef") == 3


def test_r1_count_odd_lowercase_only_odd_letters():
    # b, d, f, h, j, l, n, p, r, t, v, x, z são ímpares -> 13
    assert split_words("bdfhjlnprtvxz") == 13


def test_r1_count_odd_lowercase_only_even_letters():
    # a, c, e, g, i, k, m, o, q, s, u, w, y são pares -> 0
    assert split_words("acegikmoqsuwy") == 0


def test_r1_count_odd_lowercase_boundary_a_is_even():
    # 'a' tem ordem 0 (par), não deve ser contado.
    assert split_words("a") == 0


def test_r1_count_odd_lowercase_boundary_b_is_odd():
    # 'b' tem ordem 1 (ímpar).
    assert split_words("b") == 1


def test_r1_count_odd_lowercase_boundary_z_is_odd():
    # 'z' tem ordem 25 (ímpar).
    assert split_words("z") == 1


def test_r1_count_odd_lowercase_boundary_y_is_even():
    # 'y' tem ordem 24 (par).
    assert split_words("y") == 0


def test_r1_count_odd_lowercase_counts_repetitions():
    # 'bbb' -> três ocorrências de letra de ordem ímpar.
    assert split_words("bbb") == 3


def test_r1_count_odd_lowercase_ignores_uppercase():
    # Apenas letras minúsculas são contadas. 'B' e 'D' não contam.
    assert split_words("ABCD") == 0


def test_r1_count_odd_lowercase_mixed_case_only_lowercase_counted():
    # 'b' (ímpar) conta; 'B' (maiúscula) não conta.
    assert split_words("bB") == 1
