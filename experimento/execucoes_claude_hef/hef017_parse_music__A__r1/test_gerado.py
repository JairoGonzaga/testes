import pytest
from alvo import parse_music


# R1 — Exemplo da docstring
def test_r1_exemplo_da_docstring():
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


# R1 — Cada símbolo individualmente
def test_r1_whole_note_lasts_four_beats():
    assert parse_music('o') == [4]


def test_r1_half_note_lasts_two_beats():
    assert parse_music('o|') == [2]


def test_r1_quarter_note_lasts_one_beat():
    assert parse_music('.|') == [1]


# R1 — Sequências e ordem preservada
def test_r1_sequence_of_whole_notes():
    assert parse_music('o o o') == [4, 4, 4]


def test_r1_sequence_of_half_notes():
    assert parse_music('o| o|') == [2, 2]


def test_r1_sequence_of_quarter_notes():
    assert parse_music('.| .| .|') == [1, 1, 1]


def test_r1_mixed_sequence_preserves_order():
    assert parse_music('.| o| o') == [1, 2, 4]


# R1 — Valores-limite: string vazia
def test_r1_empty_string_returns_empty_list():
    assert parse_music('') == []


# R1 — Valores-limite: uma única nota de cada tipo na posição final
def test_r1_single_note_at_end_of_sequence():
    assert parse_music('.| o| o') == [1, 2, 4]


# R1 — Retorno é uma lista de inteiros
def test_r1_returns_list_of_ints():
    result = parse_music('o o| .|')
    assert isinstance(result, list)
    assert all(isinstance(x, int) for x in result)
