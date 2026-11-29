import pytest
from alvo import words_string


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_example_commas_and_spaces():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]


def test_r1_docstring_example_six_words_with_commas():
    assert words_string("One, two, three, four, five, six") == [
        "One", "two", "three", "four", "five", "six"
    ]


# ---------------------------------------------------------------------------
# R1 — Caminho `if not s:` (entrada vazia / falsy) -> retorno []
# ---------------------------------------------------------------------------

def test_r1_empty_string_returns_empty_list():
    assert words_string("") == []


def test_r1_none_input_returns_empty_list():
    # `not None` é True, então o código retorna []
    assert words_string(None) == []


# ---------------------------------------------------------------------------
# R1 — Caminho `else` do laço: caracteres comuns são preservados
# ---------------------------------------------------------------------------

def test_r1_single_word_no_separators():
    assert words_string("Hello") == ["Hello"]


def test_r1_single_character_word():
    assert words_string("a") == ["a"]


def test_r1_words_separated_only_by_spaces():
    assert words_string("alpha beta gamma") == ["alpha", "beta", "gamma"]


def test_r1_words_separated_only_by_commas():
    assert words_string("alpha,beta,gamma") == ["alpha", "beta", "gamma"]


def test_r1_words_separated_by_comma_space():
    assert words_string("alpha, beta, gamma") == ["alpha", "beta", "gamma"]


# ---------------------------------------------------------------------------
# R1 — Caminho `if letter == ','`: vírgula vira espaço
# ---------------------------------------------------------------------------

def test_r1_single_comma_becomes_separator():
    assert words_string("a,b") == ["a", "b"]


def test_r1_only_comma_returns_empty_list():
    # vírgula -> espaço -> split() descarta
    assert words_string(",") == []


def test_r1_only_commas_returns_empty_list():
    assert words_string(",,,") == []


def test_r1_comma_at_start_is_ignored():
    assert words_string(",a b") == ["a", "b"]


def test_r1_comma_at_end_is_ignored():
    assert words_string("a b,") == ["a", "b"]


def test_r1_consecutive_commas_produce_no_empty_words():
    assert words_string("a,,b") == ["a", "b"]


# ---------------------------------------------------------------------------
# R1 — Espaços: `str.split()` sem argumento colapsa e ignora espaços
# ---------------------------------------------------------------------------

def test_r1_only_spaces_returns_empty_list():
    assert words_string("     ") == []


def test_r1_single_space_returns_empty_list():
    assert words_string(" ") == []


def test_r1_leading_and_trailing_spaces_are_ignored():
    assert words_string("   a b   ") == ["a", "b"]


def test_r1_multiple_spaces_between_words_collapse():
    assert words_string("a     b") == ["a", "b"]


def test_r1_mixed_comma_and_multiple_spaces():
    assert words_string("a ,  b ,   c") == ["a", "b", "c"]


# ---------------------------------------------------------------------------
# R1 — Outros caracteres de espaço em branco são separadores do split()
# ---------------------------------------------------------------------------

def test_r1_tab_is_whitespace_separator():
    assert words_string("a\tb") == ["a", "b"]


def test_r1_newline_is_whitespace_separator():
    assert words_string("a\nb") == ["a", "b"]


def test_r1_carriage_return_is_whitespace_separator():
    assert words_string("a\rb") == ["a", "b"]


def test_r1_mixed_whitespace_characters():
    assert words_string(" a\t,\nb \r c ") == ["a", "b", "c"]


# ---------------------------------------------------------------------------
# R1 — Caracteres que não são vírgula nem espaço são preservados
# ---------------------------------------------------------------------------

def test_r1_punctuation_other_than_comma_is_kept():
    assert words_string("Hi! Bye.") == ["Hi!", "Bye."]


def test_r1_semicolon_is_not_a_separator():
    assert words_string("a;b") == ["a;b"]


def test_r1_hyphen_is_not_a_separator():
    assert words_string("well-known test") == ["well-known", "test"]


def test_r1_digits_are_preserved():
    assert words_string("abc 123, 456") == ["abc", "123", "456"]


def test_r1_accented_characters_are_preserved():
    assert words_string("café, ação") == ["café", "ação"]


def test_r1_unicode_characters_are_preserved():
    assert words_string("α, β, γ") == ["α", "β", "γ"]


# ---------------------------------------------------------------------------
# R1 — Caso-limite: maiúsculas/minúsculas e ordem preservadas
# ---------------------------------------------------------------------------

def test_r1_case_is_preserved():
    assert words_string("HeLLo, WoRLD") == ["HeLLo", "WoRLD"]


def test_r1_order_of_words_is_preserved():
    assert words_string("z, y, x, a") == ["z", "y", "x", "a"]


# ---------------------------------------------------------------------------
# R1 — Entradas não-string: o código itera sobre a entrada (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_non_empty_list_input_raises_type_error():
    # "".join() exige strings; a lista de inteiros falha ao juntar
    with pytest.raises(TypeError):
        words_string([1, 2, 3])


def test_r1_integer_input_raises_type_error():
    # `not 5` é False; iterar sobre int lança TypeError
    with pytest.raises(TypeError):
        words_string(5)


def test_r1_zero_integer_returns_empty_list():
    # `not 0` é True: cai no caminho de entrada vazia
    assert words_string(0) == []


def test_r1_empty_list_returns_empty_list():
    # `not []` é True: cai no caminho de entrada vazia
    assert words_string([]) == []


def test_r1_list_of_strings_is_joined_by_iteration():
    # Lista de strings de um caractere é iterada e juntada; vírgulas viram espaço
    assert words_string(["a", ",", "b"]) == ["a", "b"]
