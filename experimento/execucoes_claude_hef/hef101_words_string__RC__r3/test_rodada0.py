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
# R1 — Caminho `if not s:` (entrada vazia / falsy) -> []
# ---------------------------------------------------------------------------

def test_r1_empty_string_returns_empty_list():
    assert words_string("") == []


def test_r1_none_returns_empty_list():
    # `not None` é True, portanto cai no ramo de retorno antecipado
    assert words_string(None) == []


# ---------------------------------------------------------------------------
# R1 — Ramo `if letter == ','` (vírgula vira espaço) vs. `else` (mantém letra)
# ---------------------------------------------------------------------------

def test_r1_single_comma_is_treated_as_separator():
    assert words_string("a,b") == ["a", "b"]


def test_r1_only_commas_returns_empty_list():
    # Vírgulas viram espaços; split() descarta espaços -> []
    assert words_string(",,,") == []


def test_r1_only_spaces_returns_empty_list():
    assert words_string("   ") == []


def test_r1_single_word_no_separators():
    assert words_string("word") == ["word"]


def test_r1_single_character_word():
    assert words_string("x") == ["x"]


def test_r1_single_comma_returns_empty_list():
    assert words_string(",") == []


def test_r1_single_space_returns_empty_list():
    assert words_string(" ") == []


def test_r1_comma_without_space_splits_words():
    assert words_string("alpha,beta,gamma") == ["alpha", "beta", "gamma"]


def test_r1_comma_followed_by_space_collapses_to_single_split():
    # ", " vira "  " (dois espaços), split() trata como um único separador
    assert words_string("a, b") == ["a", "b"]


def test_r1_multiple_consecutive_spaces_are_collapsed():
    assert words_string("a     b") == ["a", "b"]


def test_r1_multiple_consecutive_commas_are_collapsed():
    assert words_string("a,,,b") == ["a", "b"]


def test_r1_mixed_commas_and_spaces_collapsed():
    assert words_string("a , , b") == ["a", "b"]


def test_r1_leading_and_trailing_commas_are_ignored():
    assert words_string(",a,b,") == ["a", "b"]


def test_r1_leading_and_trailing_spaces_are_ignored():
    assert words_string("  a b  ") == ["a", "b"]


def test_r1_leading_and_trailing_mixed_separators_are_ignored():
    assert words_string(" ,a, b,  ") == ["a", "b"]


def test_r1_tab_and_newline_are_whitespace_separators():
    # split() sem argumentos trata \t e \n como separadores
    assert words_string("a\tb\nc") == ["a", "b", "c"]


def test_r1_non_comma_punctuation_is_kept_in_word():
    # Só vírgula é convertida; ponto e ponto-e-vírgula permanecem
    assert words_string("hello.world;foo") == ["hello.world;foo"]


def test_r1_period_at_end_of_sentence_is_kept():
    assert words_string("Hi, my name is John.") == ["Hi", "my", "name", "is", "John."]


def test_r1_unicode_letters_are_preserved():
    assert words_string("ação, coração, mão") == ["ação", "coração", "mão"]


def test_r1_unicode_whitespace_non_breaking_is_separator():
    # \u00a0 (NBSP) é tratado como espaço por str.split()
    assert words_string("a\u00a0b") == ["a", "b"]


def test_r1_preserves_word_case():
    assert words_string("Alpha, BETA, gamma") == ["Alpha", "BETA", "gamma"]


def test_r1_numeric_tokens_are_kept_as_strings():
    assert words_string("1, 22, 333") == ["1", "22", "333"]


def test_r1_result_is_list_type():
    result = words_string("a, b")
    assert isinstance(result, list)
    assert all(isinstance(w, str) for w in result)


def test_r1_long_input_preserves_order():
    words = [f"w{i}" for i in range(100)]
    s = ", ".join(words)
    assert words_string(s) == words


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (tipo não-string)
# ---------------------------------------------------------------------------

def test_r1_integer_input_raises_type_error():
    # `for letter in 123` levanta TypeError
    with pytest.raises(TypeError):
        words_string(123)


def test_r1_list_input_is_iterated_and_fails_on_join():
    # Lista de strings: cada item é "letra"; "".join funciona e split também,
    # mas itens não-str fazem join falhar
    with pytest.raises(TypeError):
        words_string(["a", 1])


def test_r1_list_of_strings_is_joined_char_by_char():
    # Comportamento atual: cada elemento é tratado como um "caractere"
    assert words_string(["ab", "cd"]) == ["abcd"]
