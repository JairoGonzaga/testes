import pytest
from typing import List

from alvo import parse_music


# ---------------------------------------------------------------------------
# R1 — Mapeamento de notas (docstring / exemplo oficial)
# 'o' -> 4 batidas, 'o|' -> 2 batidas, '.|' -> 1 batida
# ---------------------------------------------------------------------------

def test_r1_exemplo_oficial_da_docstring():
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_r1_nota_inteira_isolada():
    assert parse_music('o') == [4]


def test_r1_meia_nota_isolada():
    assert parse_music('o|') == [2]


def test_r1_nota_de_quarto_isolada():
    assert parse_music('.|') == [1]


def test_r1_sequencia_somente_inteiras():
    assert parse_music('o o o') == [4, 4, 4]


def test_r1_sequencia_somente_meias():
    assert parse_music('o| o| o|') == [2, 2, 2]


def test_r1_sequencia_somente_quartos():
    assert parse_music('.| .| .| .|') == [1, 1, 1, 1]


def test_r1_ordem_das_notas_e_preservada():
    assert parse_music('.| o| o .|') == [1, 2, 4, 1]


def test_r1_mistura_de_todas_as_notas_em_ordem_invertida():
    assert parse_music('.| o| o') == [1, 2, 4]


# ---------------------------------------------------------------------------
# R2 — Retorno é do tipo lista de inteiros
# ---------------------------------------------------------------------------

def test_r2_retorno_e_lista():
    resultado = parse_music('o o|')
    assert isinstance(resultado, list)


def test_r2_elementos_sao_inteiros():
    resultado = parse_music('o o| .|')
    assert all(isinstance(x, int) for x in resultado)


def test_r2_tamanho_da_lista_igual_ao_numero_de_tokens():
    resultado = parse_music('o o| .| o| o')
    assert len(resultado) == 5


# ---------------------------------------------------------------------------
# R3 — Separação por espaço e tratamento de tokens vazios (`if x`)
# ---------------------------------------------------------------------------

def test_r3_string_vazia_retorna_lista_vazia():
    assert parse_music('') == []


def test_r3_apenas_espacos_retorna_lista_vazia():
    assert parse_music('   ') == []


def test_r3_espacos_extras_entre_notas_sao_ignorados():
    assert parse_music('o   o|    .|') == [4, 2, 1]


def test_r3_espaco_no_inicio_e_ignorado():
    assert parse_music(' o o|') == [4, 2]


def test_r3_espaco_no_fim_e_ignorado():
    assert parse_music('o o| ') == [4, 2]


def test_r3_espacos_no_inicio_e_fim_simultaneos():
    assert parse_music('   o .|   ') == [4, 1]


def test_r3_uma_unica_nota_com_espacos_ao_redor():
    assert parse_music('  o|  ') == [2]


def test_r3_string_com_espacos_multiplos_entre_todos_tokens():
    assert parse_music('o    o|    .|    o') == [4, 2, 1, 4]


# ---------------------------------------------------------------------------
# R4 — Entradas inválidas: token desconhecido gera KeyError
# (comportamento atual do código: note_map[x] sem tratamento)
# ---------------------------------------------------------------------------

def test_r4_token_desconhecido_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('x')


def test_r4_token_desconhecido_no_meio_da_sequencia_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('o x o|')


def test_r4_token_com_letra_maiuscula_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('O')


def test_r4_nota_sem_barra_de_meia_levanta_keyerror():
    # '.' sozinho não existe no mapa (só '.|')
    with pytest.raises(KeyError):
        parse_music('.')


def test_r4_barra_isolada_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('|')


def test_r4_nota_com_barra_invertida_levanta_keyerror():
    # '|o' não é um token válido
    with pytest.raises(KeyError):
        parse_music('|o')


def test_r4_token_concatenado_sem_espaco_levanta_keyerror():
    # 'oo' não é separado em duas notas
    with pytest.raises(KeyError):
        parse_music('oo')


def test_r4_tab_nao_e_separador_levanta_keyerror():
    # só ' ' é separador; '\t' faz o token ficar 'o\to' -> inválido
    with pytest.raises(KeyError):
        parse_music('o\to')


def test_r4_quebra_de_linha_nao_e_separador_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('o\no')


def test_r4_digito_como_token_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('4')


def test_r4_none_levanta_erro_de_atributo():
    # music_string.split falha em None
    with pytest.raises(AttributeError):
        parse_music(None)


# ---------------------------------------------------------------------------
# R5 — Limites de tamanho e repetição (laço de compreensão)
# ---------------------------------------------------------------------------

def test_r5_entrada_com_um_token_limite_inferior():
    assert parse_music('.|') == [1]


def test_r5_entrada_com_muitos_tokens():
    entrada = ' '.join(['o|'] * 1000)
    resultado = parse_music(entrada)
    assert len(resultado) == 1000
    assert resultado == [2] * 1000


def test_r5_entrada_longa_mista_preserva_contagem():
    entrada = 'o o| .| ' * 100
    resultado = parse_music(entrada.strip())
    assert len(resultado) == 300
    assert resultado[:3] == [4, 2, 1]
    assert resultado[-3:] == [4, 2, 1]


def test_r5_soma_das_batidas_em_sequencia_conhecida():
    resultado = parse_music('o o| .| o| o| .| .| .| .| o o')
    assert sum(resultado) == 4 + 2 + 1 + 2 + 2 + 1 + 1 + 1 + 1 + 4 + 4


# ---------------------------------------------------------------------------
# R6 — Idempotência / determinismo (mesma entrada, mesma saída)
# ---------------------------------------------------------------------------

def test_r6_chamadas_repetidas_retornam_mesmo_resultado():
    entrada = 'o o| .|'
    assert parse_music(entrada) == parse_music(entrada)


def test_r6_nao_altera_a_string_de_entrada():
    entrada = 'o o| .|'
    copia = str(entrada)
    parse_music(entrada)
    assert entrada == copia


def test_r6_retornos_independentes_entre_chamadas():
    primeiro = parse_music('o')
    segundo = parse_music('o|')
    assert primeiro == [4]
    assert segundo == [2]
