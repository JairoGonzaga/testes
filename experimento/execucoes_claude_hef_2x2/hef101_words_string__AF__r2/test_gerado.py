import pytest
from alvo import words_string


# R1 — Separar uma string de palavras separadas por vírgulas ou espaços e retornar a lista de palavras.

def test_r1_exemplo_docstring_virgulas_e_espacos():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]


def test_r1_exemplo_docstring_seis_palavras():
    assert words_string("One, two, three, four, five, six") == [
        "One", "two", "three", "four", "five", "six"
    ]


def test_r1_apenas_espacos_como_separador():
    assert words_string("alpha beta gamma") == ["alpha", "beta", "gamma"]


def test_r1_apenas_virgulas_como_separador():
    assert words_string("alpha,beta,gamma") == ["alpha", "beta", "gamma"]


def test_r1_mistura_de_virgulas_e_espacos_sem_espaco_apos_virgula():
    assert words_string("a,b c,d") == ["a", "b", "c", "d"]


def test_r1_palavra_unica_sem_separadores():
    assert words_string("palavra") == ["palavra"]


def test_r1_retorna_lista():
    resultado = words_string("x, y")
    assert isinstance(resultado, list)


def test_r1_preserva_ordem_das_palavras():
    assert words_string("tres, dois, um") == ["tres", "dois", "um"]
