import pytest
from alvo import filter_by_substring


# R1 — Filtra a lista mantendo apenas as strings que contêm a substring.

def test_r1_empty_list_returns_empty_list():
    assert filter_by_substring([], 'a') == []


def test_r1_docstring_example_filters_by_substring():
    assert filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a') == ['abc', 'bacd', 'array']


def test_r1_preserves_original_order():
    assert filter_by_substring(['zeta', 'alpha', 'beta', 'gamma'], 'a') == ['zeta', 'alpha', 'beta', 'gamma']


def test_r1_preserves_duplicates():
    assert filter_by_substring(['a', 'a', 'b', 'a'], 'a') == ['a', 'a', 'a']


def test_r1_no_match_returns_empty_list():
    assert filter_by_substring(['abc', 'def'], 'z') == []


def test_r1_all_match_returns_full_copy():
    data = ['xa', 'ax', 'xax']
    result = filter_by_substring(data, 'a')
    assert result == ['xa', 'ax', 'xax']
    assert result is not data


def test_r1_does_not_mutate_input_list():
    data = ['abc', 'def', 'cab']
    snapshot = list(data)
    filter_by_substring(data, 'a')
    assert data == snapshot


def test_r1_returns_new_list_object():
    data = ['abc']
    result = filter_by_substring(data, 'a')
    assert isinstance(result, list)
    assert result is not data


def test_r1_substring_matches_anywhere_prefix_middle_suffix():
    data = ['abc', 'cab', 'bac', 'xyz']
    assert filter_by_substring(data, 'a') == ['abc', 'cab', 'bac']


def test_r1_multi_character_substring():
    data = ['hello world', 'help', 'world', 'hell']
    assert filter_by_substring(data, 'hel') == ['hello world', 'help', 'hell']


def test_r1_substring_equal_to_whole_string_matches():
    assert filter_by_substring(['abc', 'abd'], 'abc') == ['abc']


def test_r1_substring_longer_than_string_does_not_match():
    assert filter_by_substring(['ab', 'abc'], 'abcd') == []


def test_r1_empty_string_substring_matches_all_strings():
    # 'substring in x' com substring vazia é sempre True
    data = ['abc', '', 'xyz']
    assert filter_by_substring(data, '') == ['abc', '', 'xyz']


def test_r1_empty_string_substring_on_empty_list():
    assert filter_by_substring([], '') == []


def test_r1_empty_string_element_only_matches_empty_substring():
    assert filter_by_substring([''], 'a') == []
    assert filter_by_substring([''], '') == ['']


def test_r1_match_is_case_sensitive():
    assert filter_by_substring(['ABC', 'abc'], 'a') == ['abc']
    assert filter_by_substring(['ABC', 'abc'], 'A') == ['ABC']


def test_r1_match_is_exact_no_whitespace_normalization():
    assert filter_by_substring(['a b', 'ab'], 'a b') == ['a b']
    assert filter_by_substring(['ab'], 'a b') == []


def test_r1_unicode_substring_matching():
    data = ['café', 'cafe', 'naïve', 'naive']
    assert filter_by_substring(data, 'é') == ['café']
    assert filter_by_substring(data, 'ï') == ['naïve']


def test_r1_list_with_single_element_match():
    assert filter_by_substring(['banana'], 'nan') == ['banana']


def test_r1_list_with_single_element_no_match():
    assert filter_by_substring(['banana'], 'xyz') == []


def test_r1_mixed_matches_and_non_matches_keep_order():
    data = ['b', 'a', 'c', 'ab', 'd', 'ba']
    assert filter_by_substring(data, 'a') == ['a', 'ab', 'ba']


def test_r1_special_regex_characters_treated_literally():
    data = ['a.b', 'axb', 'a*b', 'a+b']
    assert filter_by_substring(data, '.') == ['a.b']
    assert filter_by_substring(data, '*') == ['a*b']
    assert filter_by_substring(data, '+') == ['a+b']


def test_r1_whitespace_only_substring():
    data = ['a b', 'ab', '   ']
    assert filter_by_substring(data, ' ') == ['a b', '   ']


@pytest.mark.parametrize("bad_strings", [None, 'abc', 123])
def test_r1_invalid_strings_argument_raises_type_error(bad_strings):
    # Entradas inválidas: iterar sobre None/int levanta TypeError;
    # str é iterável, então produz caracteres e não levanta erro.
    if isinstance(bad_strings, str):
        pytest.skip("str é iterável; comportamento coberto em teste específico")
    with pytest.raises(TypeError):
        filter_by_substring(bad_strings, 'a')


def test_r1_string_argument_iterates_characters():
    # Comportamento atual: cada caractere é testado contra a substring.
    assert filter_by_substring('abc', 'a') == ['a']


def test_r1_none_substring_raises_type_error_when_list_nonempty():
    with pytest.raises(TypeError):
        filter_by_substring(['abc'], None)


def test_r1_none_substring_on_empty_list_does_not_raise():
    # Sem elementos, 'in' nunca é avaliado, então nenhum erro ocorre.
    assert filter_by_substring([], None) == []


def test_r1_non_string_element_raises_type_error():
    with pytest.raises(TypeError):
        filter_by_substring(['abc', 123], 'a')


def test_r1_non_string_element_with_non_string_substring_raises_type_error():
    with pytest.raises(TypeError):
        filter_by_substring([123], 'a')


def test_r1_none_element_raises_type_error():
    with pytest.raises(TypeError):
        filter_by_substring([None], 'a')
