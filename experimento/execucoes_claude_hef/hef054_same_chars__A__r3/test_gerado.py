import pytest
from alvo import same_chars


# R1 — Comportamento descrito na docstring: duas palavras têm os mesmos
# caracteres (conjunto de caracteres distintos igual) => True; caso contrário => False.


@pytest.mark.parametrize(
    "s0, s1",
    [
        ("eabcdzzzz", "dddzzzzzzzddeddabc"),
        ("abcd", "dddddddabc"),
        ("dddddddabc", "abcd"),
    ],
)
def test_r1_palavras_com_mesmos_caracteres_retornam_true(s0, s1):
    assert same_chars(s0, s1) is True


@pytest.mark.parametrize(
    "s0, s1",
    [
        ("eabcd", "dddddddabc"),
        ("abcd", "dddddddabce"),
        ("eabcdzzzz", "dddzzzzzzzddddabc"),
    ],
)
def test_r1_palavras_com_caracteres_diferentes_retornam_false(s0, s1):
    assert same_chars(s0, s1) is False


def test_r1_palavras_identicas_retornam_true():
    assert same_chars("abc", "abc") is True


def test_r1_ordem_dos_caracteres_nao_importa():
    assert same_chars("abc", "cba") is True


def test_r1_contagem_de_repeticoes_nao_importa():
    # Apenas o conjunto de caracteres distintos é comparado.
    assert same_chars("abc", "aaabbbccc") is True


def test_r1_caractere_extra_em_uma_das_palavras_retorna_false():
    assert same_chars("abc", "abcd") is False
    assert same_chars("abcd", "abc") is False


def test_r1_palavras_vazias_sao_iguais():
    assert same_chars("", "") is True


def test_r1_vazia_contra_nao_vazia_retorna_false():
    assert same_chars("", "a") is False
    assert same_chars("a", "") is False
