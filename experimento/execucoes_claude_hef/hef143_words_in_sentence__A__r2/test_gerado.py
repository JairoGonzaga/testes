import pytest
from alvo import words_in_sentence


# R1 — Retorna as palavras cujo comprimento é primo, na ordem original,
#      separadas por espaço.


def test_r1_example_1_returns_is():
    # "This"(4), "is"(2), "a"(1), "test"(4) -> só "is" tem comprimento primo
    assert words_in_sentence("This is a test") == "is"


def test_r1_example_2_returns_go_for():
    # "lets"(4), "go"(2), "for"(3), "swimming"(8) -> "go" e "for"
    assert words_in_sentence("lets go for swimming") == "go for"


def test_r1_preserves_original_order():
    # Palavras com comprimento primo devem aparecer na mesma ordem da frase original
    assert words_in_sentence("cat dog bird fish") == "cat dog"


def test_r1_single_word_with_prime_length_is_returned():
    # "abc" tem comprimento 3 (primo)
    assert words_in_sentence("abc") == "abc"


def test_r1_single_word_with_non_prime_length_returns_empty_string():
    # "abcd" tem comprimento 4 (não primo) -> nenhuma palavra selecionada
    assert words_in_sentence("abcd") == ""


def test_r1_all_words_prime_length_returns_full_sentence():
    # Comprimentos 2, 3, 5 -> todas são primas
    assert words_in_sentence("go cat apple") == "go cat apple"


def test_r1_no_word_prime_length_returns_empty_string():
    # Comprimentos 1, 4, 6 -> nenhuma é prima
    assert words_in_sentence("a dogs sheep") == ""


def test_r1_length_one_is_not_prime():
    # 1 não é primo; a palavra "a" deve ser descartada
    assert words_in_sentence("a") == ""


def test_r1_length_two_is_prime_boundary():
    # 2 é o menor primo: a palavra "ab" deve ser mantida
    assert words_in_sentence("ab") == "ab"


def test_r1_word_longer_than_hundred_chars_is_not_required_but_length_boundary_handled():
    # Limite superior de 100 caracteres: frase com 100 letras em uma palavra
    # 100 não é primo -> resultado vazio
    sentence = "a" * 100
    assert words_in_sentence(sentence) == ""


def test_r1_sentence_at_max_length_with_prime_word_length():
    # Frase de 100 caracteres: palavra de 97 letras (primo) + espaço + palavra de 2 letras (primo)
    # 97 + 1 + 2 = 100 caracteres
    sentence = "a" * 97 + " " + "bc"
    assert len(sentence) == 100
    assert words_in_sentence(sentence) == sentence


def test_r1_mixed_prime_and_non_prime_lengths_keeps_only_prime():
    # "one"(3) prime, "two"(3) prime, "four"(4) não, "five"(4) não, "seven"(5) prime
    assert words_in_sentence("one two four five seven") == "one two seven"


def test_r1_prime_length_seven_and_eleven_kept():
    # 7 e 11 são primos; 9 não
    assert words_in_sentence("sevenxx elevenxxxx nineeeeee") == "sevenxx elevenxxxx"
