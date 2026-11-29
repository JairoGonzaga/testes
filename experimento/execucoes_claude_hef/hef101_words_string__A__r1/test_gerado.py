import pytest
from alvo import words_string


# R1 — Separa palavras por vírgulas ou espaços e retorna a lista de palavras.

def test_r1_exemplo_docstring_com_virgula_e_espaco():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]


def test_r1_exemplo_docstring_seis_palavras_separadas_por_virgula():
    assert words_string("One, two, three, four, five, six") == [
        "One", "two", "three", "four", "five", "six"
    ]


def test_r1_separa_apenas_por_espacos():
    assert words_string("alpha beta gamma") == ["alpha", "beta", "gamma"]


def test_r1_separa_apenas_por_virgulas():
    assert words_string("alpha,beta,gamma") == ["alpha", "beta", "gamma"]


def test_r1_palavra_unica_sem_separador():
    assert words_string("hello") == ["hello"]


def test_r1_preserva_ordem_das_palavras():
    assert words_string("third, first, second") == ["third", "first", "second"]


def test_r1_preserva_maiusculas_e_minusculas():
    assert words_string("Hi, HELLO, mIxEd") == ["Hi", "HELLO", "mIxEd"]


def test_r1_retorna_lista_de_strings():
    resultado = words_string("a, b, c")
    assert isinstance(resultado, list)
    assert all(isinstance(p, str) for p in resultado)


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ("a,b", ["a", "b"]),
        ("a b", ["a", "b"]),
        ("a, b", ["a", "b"]),
        ("a , b", ["a", "b"]),
    ],
)
def test_r1_combinacoes_de_separadores(entrada, esperado):
    assert words_string(entrada) == esperado
