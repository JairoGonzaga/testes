import pytest
from alvo import words_in_sentence


# R1 — Retorna apenas as palavras cujo comprimento é primo, preservando a ordem.


def test_r1_example_1_this_is_a_test():
    # Exemplo 1 da docstring
    assert words_in_sentence("This is a test") == "is"


def test_r1_example_2_lets_go_for_swimming():
    # Exemplo 2 da docstring
    assert words_in_sentence("lets go for swimming") == "go for"


def test_r1_preserves_original_order():
    # Palavras de comprimento primo mantêm a ordem original
    assert words_in_sentence("ab cd efg") == "ab cd efg"


def test_r1_single_word_prime_length_kept():
    assert words_in_sentence("abc") == "abc"


def test_r1_single_word_non_prime_length_removed():
    assert words_in_sentence("abcd") == ""


# R1 — Caminho: len(word) == 1 (flg = 1 pela condição inicial, palavra descartada)


def test_r1_path_single_letter_word_is_discarded():
    assert words_in_sentence("a") == ""


def test_r1_path_single_letter_mixed_with_prime_words():
    assert words_in_sentence("a bb c") == "bb"


# R1 — Caminho: len(word) == 2 (condição 'or len(word) == 2' força a inclusão)


def test_r1_path_length_two_word_is_kept():
    assert words_in_sentence("ab") == "ab"


def test_r1_path_length_two_word_kept_among_others():
    assert words_in_sentence("hi there") == "hi"


# R1 — Caminho: laço for range(2, len(word)) não executa para len <= 2


def test_r1_path_loop_not_executed_length_two():
    assert words_in_sentence("xy") == "xy"


# R1 — Caminho: divisor encontrado (len(word) % i == 0) marca flg = 1


def test_r1_path_composite_length_four_removed():
    # 4 % 2 == 0 -> não primo -> removido
    assert words_in_sentence("four") == ""


def test_r1_path_composite_length_six_removed():
    # 6 % 2 == 0 -> não primo -> removido
    assert words_in_sentence("sixsix") == ""


def test_r1_path_composite_length_nine_removed():
    # 9 % 3 == 0 -> não primo -> removido
    assert words_in_sentence("ninenine9") == ""


def test_r1_path_composite_length_eight_removed():
    # 8 % 2 == 0 -> não primo -> removido
    assert words_in_sentence("abcdefgh") == ""


# R1 — Caminho: nenhum divisor encontrado (flg permanece 0) -> palavra incluída


def test_r1_path_prime_length_three_kept():
    assert words_in_sentence("abc") == "abc"


def test_r1_path_prime_length_five_kept():
    assert words_in_sentence("abcde") == "abcde"


def test_r1_path_prime_length_seven_kept():
    assert words_in_sentence("abcdefg") == "abcdefg"


# R1 — Valores-limite do laço: primo ao quadrado (divisor só aparece em i == sqrt)


def test_r1_boundary_square_of_prime_nine_removed():
    # 9 = 3*3, divisor i=3 é alcançado pelo laço range(2, 9)
    assert words_in_sentence("aaaaaaaaa") == ""


def test_r1_boundary_square_of_prime_twenty_five_removed():
    # 25 = 5*5
    assert words_in_sentence("a" * 25) == ""


def test_r1_boundary_prime_just_below_composite():
    # 11 é primo: nenhum i em range(2, 11) divide 11
    assert words_in_sentence("a" * 11) == "a" * 11


def test_r1_boundary_prime_thirteen_kept():
    assert words_in_sentence("a" * 13) == "a" * 13


def test_r1_boundary_largest_length_prime_97_kept():
    # Limite superior de 100 caracteres: palavra de comprimento 97 (primo)
    word = "a" * 97
    assert words_in_sentence(word) == word


def test_r1_boundary_length_100_composite_removed():
    # 100 não é primo
    assert words_in_sentence("a" * 100) == ""


# R1 — Entrada: múltiplas palavras com mistura de caminhos


def test_r1_mixed_all_paths_together():
    # 'a' (len 1) removido; 'ab' (len 2) mantido; 'cde' (3) mantido;
    # 'four' (4) removido; 'seven' (5) mantido; 'nine9' (5) mantido
    assert words_in_sentence("a ab cde four seven nine9") == "ab cde seven nine9"


def test_r1_all_words_removed_returns_empty_string():
    assert words_in_sentence("a abcd abcdef") == ""


def test_r1_all_words_kept_returns_joined_string():
    assert words_in_sentence("ab abc abcde") == "ab abc abcde"


# R1 — Entradas inválidas / bordas de formato (comportamento atual)


def test_r1_empty_string_returns_empty_string():
    # Mesmo que a restrição exija len >= 1, o código atual devolve ""
    assert words_in_sentence("") == ""


def test_r1_only_spaces_returns_empty_string():
    # split() sem argumentos ignora espaços
    assert words_in_sentence("   ") == ""


def test_r1_multiple_spaces_between_words_normalized():
    # split() sem argumentos colapsa espaços múltiplos; saída usa espaço simples
    assert words_in_sentence("ab    cde") == "ab cde"


def test_r1_leading_and_trailing_spaces_ignored():
    assert words_in_sentence("   ab cde   ") == "ab cde"


def test_r1_tab_and_newline_act_as_separators():
    # split() sem argumentos trata \t e \n como separadores
    assert words_in_sentence("ab\tcde\nfghi") == "ab cde"
