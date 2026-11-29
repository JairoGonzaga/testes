import pytest
from alvo import words_in_sentence


# R1 — Retorna as palavras cujo comprimento é primo, na ordem original,
#      separadas por espaço.


def test_r1_example_1_returns_only_prime_length_words():
    # "This"(4) "is"(2) "a"(1) "test"(4) -> apenas "is" tem comprimento primo
    assert words_in_sentence("This is a test") == "is"


def test_r1_example_2_preserves_original_order():
    # "lets"(4) "go"(2) "for"(3) "swimming"(8) -> "go" e "for" são primos
    assert words_in_sentence("lets go for swimming") == "go for"


def test_r1_single_word_with_prime_length_is_returned():
    # "abc" tem comprimento 3 (primo)
    assert words_in_sentence("abc") == "abc"


def test_r1_single_word_with_non_prime_length_returns_empty_string():
    # "abcd" tem comprimento 4 (não primo) e é a única palavra
    assert words_in_sentence("abcd") == ""


def test_r1_all_words_prime_length_returns_all_words_in_order():
    # comprimentos 2, 3, 5, 7 -> todos primos
    assert words_in_sentence("ab abc abcde abcdefg") == "ab abc abcde abcdefg"


def test_r1_no_prime_length_words_returns_empty_string():
    # comprimentos 1, 4, 6, 8, 9 -> nenhum primo
    assert words_in_sentence("a abcd abcdef abcdefgh abcdefghi") == ""


def test_r1_order_is_kept_when_prime_words_are_not_adjacent():
    # "ab"(2) "abcd"(4) "xyz"(3) "wxyzq"(5)
    assert words_in_sentence("ab abcd xyz wxyzq") == "ab xyz wxyzq"


def test_r1_length_one_is_not_prime():
    # comprimento 1 não é primo
    assert words_in_sentence("a b c") == ""


def test_r1_length_two_is_prime_boundary():
    # menor comprimento primo (2)
    assert words_in_sentence("ab") == "ab"


def test_r1_length_nine_is_not_prime():
    # 9 = 3 * 3, não é primo
    assert words_in_sentence("abcdefghi") == ""


def test_r1_length_eleven_is_prime():
    # 11 é primo
    assert words_in_sentence("abcdefghijk") == "abcdefghijk"


def test_r1_sentence_at_maximum_length_100_is_handled():
    # Limite superior de len(sentence): 100 caracteres.
    # Uma única palavra de 100 letras (100 não é primo) -> vazio.
    sentence = "a" * 100
    assert len(sentence) == 100
    assert words_in_sentence(sentence) == ""


def test_r1_sentence_at_maximum_length_with_prime_word():
    # Frase de 100 caracteres: "ab" + espaço + 97 letras (97 é primo)
    # Comprimento total: 2 + 1 + 97 = 100
    sentence = "ab " + "a" * 97
    assert len(sentence) == 100
    assert words_in_sentence(sentence) == "ab " + "a" * 97


def test_r1_sentence_at_minimum_length_1_single_letter():
    # Limite inferior de len(sentence): 1 caractere (comprimento 1, não primo)
    assert words_in_sentence("a") == ""
