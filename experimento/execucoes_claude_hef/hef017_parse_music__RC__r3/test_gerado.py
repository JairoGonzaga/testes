"""Testes de regressão para parse_music.

Fixam o comportamento atual (em produção). Qualquer alteração que mude
o resultado para estas entradas deve fazer o teste falhar.
"""
import pytest
from typing import List

from alvo import parse_music


# ---------------------------------------------------------------------------
# R1 — Mapeamento de notas: 'o' = 4, 'o|' = 2, '.|' = 1
# ---------------------------------------------------------------------------

def test_r1_whole_note_lasts_four_beats():
    assert parse_music('o') == [4]


def test_r1_half_note_lasts_two_beats():
    assert parse_music('o|') == [2]


def test_r1_quarter_note_lasts_one_beat():
    assert parse_music('.|') == [1]


def test_r1_exemplo_da_docstring():
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_r1_sequencia_apenas_inteiros_de_todos_os_tipos():
    assert parse_music('o o| .|') == [4, 2, 1]


def test_r1_ordem_dos_elementos_preservada():
    assert parse_music('.| o| o') == [1, 2, 4]
    assert parse_music('o .| o|') == [4, 1, 2]


def test_r1_mesma_nota_repetida():
    assert parse_music('o o o o') == [4, 4, 4, 4]
    assert parse_music('o| o| o|') == [2, 2, 2]
    assert parse_music('.| .| .|') == [1, 1, 1]


# ---------------------------------------------------------------------------
# R2 — Separação por espaço simples; tokens vazios são descartados (if x)
# ---------------------------------------------------------------------------

def test_r2_string_vazia_retorna_lista_vazia():
    assert parse_music('') == []


def test_r2_apenas_espacos_retorna_lista_vazia():
    assert parse_music(' ') == []
    assert parse_music('   ') == []


def test_r2_espaco_no_inicio_e_descartado():
    assert parse_music(' o') == [4]


def test_r2_espaco_no_fim_e_descartado():
    assert parse_music('o ') == [4]


def test_r2_espacos_nas_bordas_e_entre_notas_descartados():
    assert parse_music('  o   o|  ') == [4, 2]


def test_r2_espacos_multiplos_entre_notas_nao_geram_itens():
    assert parse_music('o    .|') == [4, 1]


def test_r2_tab_nao_e_separador_e_gera_token_invalido():
    # Só o espaço é separador; '\t' faz parte do token e não está no mapa.
    with pytest.raises(KeyError):
        parse_music('o\to')


def test_r2_newline_nao_e_separador_e_gera_token_invalido():
    with pytest.raises(KeyError):
        parse_music('o\no')


# ---------------------------------------------------------------------------
# R3 — Tokens fora do mapeamento provocam KeyError (sem tratamento)
# ---------------------------------------------------------------------------

def test_r3_token_desconhecido_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('x')


def test_r3_token_desconhecido_no_meio_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('o x o|')


def test_r3_nota_com_maiuscula_nao_e_reconhecida():
    with pytest.raises(KeyError):
        parse_music('O')


def test_r3_nota_com_barra_invertida_nao_e_reconhecida():
    with pytest.raises(KeyError):
        parse_music('o/')


def test_r3_token_so_com_barra_nao_e_reconhecido():
    with pytest.raises(KeyError):
        parse_music('|')


def test_r3_variante_de_ponto_sem_barra_nao_e_reconhecida():
    with pytest.raises(KeyError):
        parse_music('.')


def test_r3_nota_com_barra_dupla_nao_e_reconhecida():
    with pytest.raises(KeyError):
        parse_music('o||')


def test_r3_numero_nao_e_reconhecido():
    with pytest.raises(KeyError):
        parse_music('4')


def test_r3_chave_valida_com_sufixo_extra_nao_e_reconhecida():
    with pytest.raises(KeyError):
        parse_music('o|x')


def test_r3_ponto_com_barra_e_espaco_interno_quebra_token():
    # '. |' é separado em '.' e '|', ambos inválidos.
    with pytest.raises(KeyError):
        parse_music('. |')


def test_r3_token_invalido_isolado_apos_notas_validas_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('o o| z')


# ---------------------------------------------------------------------------
# R4 — Tipo de retorno: List[int]
# ---------------------------------------------------------------------------

def test_r4_retorno_e_lista():
    resultado = parse_music('o o|')
    assert isinstance(resultado, list)


def test_r4_elementos_sao_inteiros():
    resultado = parse_music('o o| .|')
    assert all(isinstance(x, int) for x in resultado)


def test_r4_lista_vazia_e_do_tipo_list():
    resultado = parse_music('')
    assert isinstance(resultado, list)
    assert resultado == []


def test_r4_nova_lista_a_cada_chamada():
    a = parse_music('o')
    b = parse_music('o')
    assert a == b
    assert a is not b
