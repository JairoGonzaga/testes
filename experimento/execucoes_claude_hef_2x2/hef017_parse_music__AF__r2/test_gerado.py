import pytest
from alvo import parse_music


# R1 — Exemplo da docstring
def test_r1_exemplo_da_docstring():
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


# R1 — Cada símbolo isoladamente
def test_r1_whole_note_o_dura_quatro_batidas():
    assert parse_music('o') == [4]


def test_r1_half_note_o_pipe_dura_duas_batidas():
    assert parse_music('o|') == [2]


def test_r1_quarter_note_ponto_pipe_dura_uma_batida():
    assert parse_music('.|') == [1]


# R1 — Sequências de um mesmo tipo de nota
def test_r1_somente_notas_inteiras():
    assert parse_music('o o o') == [4, 4, 4]


def test_r1_somente_meias_notas():
    assert parse_music('o| o| o|') == [2, 2, 2]


def test_r1_somente_quartos_de_nota():
    assert parse_music('.| .| .| .|') == [1, 1, 1, 1]


# R1 — Ordem preservada na lista de saída
def test_r1_preserva_ordem_das_notas():
    assert parse_music('.| o| o') == [1, 2, 4]
    assert parse_music('o o| .|') == [4, 2, 1]


# R1 — Entrada vazia (fronteira: nenhuma nota)
def test_r1_string_vazia_retorna_lista_vazia():
    assert parse_music('') == []


# R1 — Notas consecutivas sem espaço não são o formato definido; apenas os
# símbolos da legenda, separados por espaço, são considerados.
# Verifica-se a separação simples por espaços conforme o exemplo.
def test_r1_notas_separadas_por_espacos_simples():
    assert parse_music('o  o|') == [4, 2]
