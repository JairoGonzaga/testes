import pytest
from alvo import words_string


# R1 — Separar uma string de palavras separadas por vírgulas ou espaços,
# retornando uma lista com as palavras.

def test_r1_exemplo_docstring_com_virgulas_e_espacos():
    # Caso da docstring: vírgulas seguidas de espaço
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]


def test_r1_exemplo_docstring_seis_palavras_separadas_por_virgula_espaco():
    assert words_string("One, two, three, four, five, six") == [
        "One", "two", "three", "four", "five", "six"
    ]


def test_r1_separador_somente_espaco():
    assert words_string("Hi my name") == ["Hi", "my", "name"]


def test_r1_separador_somente_virgula():
    assert words_string("alpha,beta,gamma") == ["alpha", "beta", "gamma"]


def test_r1_palavra_unica_sem_separador():
    assert words_string("hello") == ["hello"]


def test_r1_retorna_lista():
    resultado = words_string("a b c")
    assert isinstance(resultado, list)


def test_r1_palavras_preservam_ordem_original():
    assert words_string("zeta, alfa, meio") == ["zeta", "alfa", "meio"]


def test_r1_palavras_preservam_capitalizacao():
    assert words_string("Python, JAVA, rust") == ["Python", "JAVA", "rust"]
