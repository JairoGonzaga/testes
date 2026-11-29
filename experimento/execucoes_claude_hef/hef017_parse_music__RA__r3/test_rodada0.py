import pytest
from alvo import parse_music


# ---------------------------------------------------------------------------
# R1 - Mapeamento de notas: 'o' = 4 batidas, 'o|' = 2, '.|' = 1
# ---------------------------------------------------------------------------

def test_r1_whole_note_lasts_four_beats():
    assert parse_music('o') == [4]


def test_r1_half_note_lasts_two_beats():
    assert parse_music('o|') == [2]


def test_r1_quarter_note_lasts_one_beat():
    assert parse_music('.|') == [1]


def test_r1_docstring_example_returns_expected_list():
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_r1_all_whole_notes():
    assert parse_music('o o o') == [4, 4, 4]


def test_r1_all_half_notes():
    assert parse_music('o| o| o|') == [2, 2, 2]


def test_r1_all_quarter_notes():
    assert parse_music('.| .| .|') == [1, 1, 1]


def test_r1_mixed_order_preserved():
    assert parse_music('.| o o| o') == [1, 4, 2, 4]


# ---------------------------------------------------------------------------
# R1 (caminho de entrada vazia / separadores) - split(' ') + filtro "if x"
# ---------------------------------------------------------------------------

def test_r1_empty_string_returns_empty_list():
    assert parse_music('') == []


def test_r1_only_spaces_returns_empty_list():
    assert parse_music('   ') == []


def test_r1_single_space_returns_empty_list():
    assert parse_music(' ') == []


def test_r1_leading_space_ignored():
    assert parse_music(' o') == [4]


def test_r1_trailing_space_ignored():
    assert parse_music('o ') == [4]


def test_r1_leading_and_trailing_spaces_ignored():
    assert parse_music('  o o|  ') == [4, 2]


def test_r1_multiple_consecutive_spaces_ignored():
    assert parse_music('o    o|   .|') == [4, 2, 1]


def test_r1_tab_is_not_a_separator_and_causes_key_error():
    # O código só separa por ' ', então '\t' não é separador.
    with pytest.raises(KeyError):
        parse_music('o\to')


def test_r1_newline_is_not_a_separator_and_causes_key_error():
    with pytest.raises(KeyError):
        parse_music('o\no')


# ---------------------------------------------------------------------------
# R1 (entradas inválidas) - chave ausente no dicionário gera KeyError
# ---------------------------------------------------------------------------

def test_r1_unknown_token_raises_key_error():
    with pytest.raises(KeyError):
        parse_music('x')


def test_r1_unknown_token_among_valid_raises_key_error():
    with pytest.raises(KeyError):
        parse_music('o x o|')


def test_r1_lowercase_variant_of_quarter_note_raises_key_error():
    # '.|' é o único símbolo de semínima; '|.' não é reconhecido.
    with pytest.raises(KeyError):
        parse_music('|.')


def test_r1_whole_note_with_bar_but_not_half_note_raises_key_error():
    # 'o|' é meia nota; 'o||' não existe no mapeamento.
    with pytest.raises(KeyError):
        parse_music('o||')


def test_r1_uppercase_whole_note_raises_key_error():
    with pytest.raises(KeyError):
        parse_music('O')


def test_r1_digit_token_raises_key_error():
    with pytest.raises(KeyError):
        parse_music('4')


def test_r1_token_glued_without_space_raises_key_error():
    # 'oo' não é separado em duas notas; não existe no mapeamento.
    with pytest.raises(KeyError):
        parse_music('oo')


def test_r1_none_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        parse_music(None)


def test_r1_non_string_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        parse_music(123)


# ---------------------------------------------------------------------------
# R1 (tipo de retorno) - sempre lista de inteiros
# ---------------------------------------------------------------------------

def test_r1_returns_list_type():
    assert isinstance(parse_music('o'), list)


def test_r1_returns_list_of_int_elements():
    result = parse_music('o o| .|')
    assert all(isinstance(v, int) for v in result)


def test_r1_empty_input_returns_list_type():
    assert isinstance(parse_music(''), list)
