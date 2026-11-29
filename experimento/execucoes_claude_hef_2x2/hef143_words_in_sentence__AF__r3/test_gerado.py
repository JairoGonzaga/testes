```python
import pytest
from alvo import words_in_sentence


# R1 — Retorna as palavras da frase cujo comprimento é primo,
# mantendo a ordem original, separadas por espaço.


def test_r1_exemplo_1_somente_palavras_de_comprimento_primo():
    # "This"(4) não é primo, "is"(2) é primo, "a"(1) não é primo, "test"(4) não é primo
    assert words_in_sentence("This is a test") == "is"


def test_r1_exemplo_2_varias_palavras_mantendo_ordem():
    # "lets"(4) não; "go"(2) sim; "for"(3) sim; "swimming"(8) não
    assert words_in_sentence("lets go for swimming") == "go for"


def test_r1_palavra_unica_de_comprimento_primo():
    # "abc" tem comprimento 3 (primo)
    assert words_in_sentence("abc") == "abc"


def test_r1_palavra_unica_de_comprimento_nao_primo_retorna_vazio():
    # "abcd" tem comprimento 4 (não primo)
    assert words_in_sentence("abcd") == ""


def test_r1_comprimento_1_nao_e_primo():
    # Comprimento 1 não é primo: a palavra "a" deve ser descartada
    assert words_in_sentence("a") == ""


def test_r1_comprimento_2_e_primo_menor_primo():
    # Menor número primo: 2
    assert words_in_sentence("ab") == "ab"


def test_r1_todas_as_palavras_com_comprimento_primo():
    # 2, 3, 5 e 7 são primos
    assert words_in_sentence("ab abc abcde abcdefg") == "ab abc abcde abcdefg"


def test_r1_nenhuma_palavra_com_comprimento_primo_retorna_string_vazia():
    # Comprimentos 1, 4, 6, 8, 9 — nenhum primo
    assert words_in_sentence("a abcd abcdef abcdefgh abcdefghi") == ""


def test_r1_ordem_original_preservada_com_palavras_intercaladas():
    # Comprimentos: 2(primo), 4, 3(primo), 6, 5(primo)
    assert words_in_sentence("ab abcd xyz abcdef hello") == "ab xyz hello"


def test_r1_comprimento_100_limite_superior_de_sentenca():
    # Frase de exatamente 100 caracteres, com palavra única de comprimento 100 (não primo)
    sentence = "a" * 100
    assert len(sentence) == 100
    assert words_in_sentence(sentence) == ""


def test_r1_frase_de_100_caracteres_com_palavra_de_comprimento_primo():
    # Frase de 100 caracteres: "a"*97 (97 é primo) + " " + "bb" (2 é primo)
    # Total: 97 + 1 + 2 = 100
    word_97 = "a" * 97
    sentence = word_97 + " bb"
    assert len(sentence) == 100
    assert words_in_sentence(sentence) == word_97 + " bb"


def test_r1_palavras_so_com_letras_maiusculas_e_minusculas():
    # "Hello"(5) primo, "WORLD"(5) primo, "Py"(2) primo, "tEst"(4) não
    assert words_in_sentence("Hello WORLD Py tEst") == "Hello WORLD Py"
