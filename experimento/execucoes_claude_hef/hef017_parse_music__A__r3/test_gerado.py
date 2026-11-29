import pytest
from alvo import parse_music


# R1 — Mapeamento básico dos três símbolos:
#   'o'  -> 4 batidas (semibreve / whole note)
#   'o|' -> 2 batidas (mínima / half note)
#   '.|' -> 1 batida  (semínima / quarter note)

def test_r1_whole_note_alone():
    assert parse_music('o') == [4]


def test_r1_half_note_alone():
    assert parse_music('o|') == [2]


def test_r1_quarter_note_alone():
    assert parse_music('.|') == [1]


def test_r1_exemplo_da_docstring():
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_r1_sequencia_de_todas_as_figuras_na_ordem():
    assert parse_music('o o| .|') == [4, 2, 1]


def test_r1_repeticao_do_mesmo_simbolo():
    assert parse_music('.| .| .|') == [1, 1, 1]
    assert parse_music('o| o|') == [2, 2]
    assert parse_music('o o') == [4, 4]


def test_r1_ordem_da_saida_segue_ordem_da_entrada():
    assert parse_music('.| o o|') == [1, 4, 2]


# Valores-limite / entradas vazias ou degeneradas

def test_r1_string_vazia_retorna_lista_vazia():
    assert parse_music('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert parse_music('   ') == []


def test_r1_espacos_extras_entre_notas_sao_ignorados():
    assert parse_music('o   o|  .|') == [4, 2, 1]


def test_r1_espacos_no_inicio_e_no_fim_sao_ignorados():
    assert parse_music('  o o|  ') == [4, 2]


def test_r1_nota_unica_com_espacos_ao_redor():
    assert parse_music(' .| ') == [1]
