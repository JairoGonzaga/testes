"""Testes de regressão para parse_music.

Fixam o comportamento atual (código em produção). Qualquer mudança que
altere o resultado para essas entradas deve fazer o teste falhar.
"""
import pytest

from alvo import parse_music


# ---------------------------------------------------------------------------
# R1 — Mapeamento de notas: 'o' = 4, 'o|' = 2, '.|' = 1
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_r1_whole_note_isolada():
    assert parse_music('o') == [4]


def test_r1_half_note_isolada():
    assert parse_music('o|') == [2]


def test_r1_quarter_note_isolada():
    assert parse_music('.|') == [1]


def test_r1_apenas_whole_notes():
    assert parse_music('o o o') == [4, 4, 4]


def test_r1_apenas_half_notes():
    assert parse_music('o| o|') == [2, 2]


def test_r1_apenas_quarter_notes():
    assert parse_music('.| .| .|') == [1, 1, 1]


def test_r1_ordem_preservada():
    assert parse_music('.| o| o') == [1, 2, 4]
    assert parse_music('o .| o|') == [4, 1, 2]


# ---------------------------------------------------------------------------
# R1 (caminhos de entrada vazia / separadores) — laço com filtro "if x"
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_lista_vazia():
    assert parse_music('') == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert parse_music(' ') == []
    assert parse_music('   ') == []


def test_r1_espacos_extras_sao_ignorados():
    # split(' ') gera strings vazias que são descartadas pelo filtro "if x"
    assert parse_music(' o  o| ') == [4, 2]
    assert parse_music('o   .|') == [4, 1]


def test_r1_espaco_inicial_e_final():
    assert parse_music(' o ') == [4]


# ---------------------------------------------------------------------------
# R1 (entradas inválidas) — dicionário note_map levanta KeyError
# ---------------------------------------------------------------------------

def test_r1_token_desconhecido_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('x')


def test_r1_token_parcialmente_valido_levanta_keyerror():
    # 'o||' não é chave do dicionário
    with pytest.raises(KeyError):
        parse_music('o||')


def test_r1_token_com_ordem_invertida_levanta_keyerror():
    # '|o' não é chave; apenas 'o|' é
    with pytest.raises(KeyError):
        parse_music('|o')


def test_r1_token_valido_seguido_de_invalido_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('o o| x .|')


def test_r1_maiusculas_levantam_keyerror():
    with pytest.raises(KeyError):
        parse_music('O')


def test_r1_tabulacao_nao_e_separador_levanta_keyerror():
    # split(' ') não quebra em tab; o token 'o\to|' não é chave
    with pytest.raises(KeyError):
        parse_music('o\to|')


def test_r1_quebra_de_linha_nao_e_separador_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('o\no|')


# ---------------------------------------------------------------------------
# Tipo de retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista_de_inteiros():
    resultado = parse_music('o o| .|')
    assert isinstance(resultado, list)
    assert all(isinstance(v, int) for v in resultado)
