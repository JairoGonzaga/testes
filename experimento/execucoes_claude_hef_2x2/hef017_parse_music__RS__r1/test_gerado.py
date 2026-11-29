"""Testes de regressão para parse_music.

Fixam o comportamento atual do código em produção. Qualquer mudança que
altere essas saídas deve fazer os testes falharem.
"""
import pytest

from alvo import parse_music


# ---------------------------------------------------------------------------
# R1 — Mapeamento de notas (caminhos da note_map e exemplo da docstring)
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_r1_somente_nota_inteira_o():
    assert parse_music('o') == [4]


def test_r1_somente_meia_nota_o_barra():
    assert parse_music('o|') == [2]


def test_r1_somente_semicolcheia_ponto_barra_quarto_de_nota():
    assert parse_music('.|') == [1]


def test_r1_sequencia_apenas_inteiras():
    assert parse_music('o o o') == [4, 4, 4]


def test_r1_sequencia_apenas_meias():
    assert parse_music('o| o|') == [2, 2]


def test_r1_sequencia_apenas_quartos():
    assert parse_music('.| .| .|') == [1, 1, 1]


def test_r1_ordem_preservada():
    assert parse_music('.| o o|') == [1, 4, 2]
    assert parse_music('o| .| o') == [2, 1, 4]


def test_r1_nota_repetida_mantem_multiplicidade():
    assert parse_music('o o o o') == [4, 4, 4, 4]


def test_r1_o_e_o_barra_sao_distintos_na_mesma_string():
    # 'o' e 'o|' são tokens diferentes: 'o|' não deve ser lido como 'o' + '|'
    assert parse_music('o o|') == [4, 2]


# ---------------------------------------------------------------------------
# R2 — Separação por espaço e tratamento de tokens vazios (filtro `if x`)
# ---------------------------------------------------------------------------

def test_r2_string_vazia_retorna_lista_vazia():
    assert parse_music('') == []


def test_r2_apenas_espacos_retorna_lista_vazia():
    assert parse_music('   ') == []


def test_r2_espaco_unico_retorna_lista_vazia():
    assert parse_music(' ') == []


def test_r2_espacos_extras_entre_tokens_sao_ignorados():
    assert parse_music('o  o|') == [4, 2]


def test_r2_espacos_no_inicio_e_fim_sao_ignorados():
    assert parse_music('  o o|  ') == [4, 2]


def test_r2_espacos_multiplos_e_nas_bordas_combinados():
    assert parse_music('   o    .|     o|   ') == [4, 1, 2]


def test_r2_token_unico_sem_espacos_extras():
    assert parse_music('.|') == [1]


# ---------------------------------------------------------------------------
# R3 — Entradas inválidas (KeyError vindo do dicionário note_map)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "entrada",
    [
        'x',          # token desconhecido
        'O',          # maiúscula não mapeada
        'o||',        # variação não mapeada
        '|',          # barra isolada
        '.',          # ponto isolado
        '|.',         # ordem invertida
        'o.|',        # combinação não mapeada
        '1',          # dígito
    ],
)
def test_r3_token_invalido_levanta_keyerror(entrada):
    with pytest.raises(KeyError):
        parse_music(entrada)


def test_r3_token_invalido_no_meio_da_sequencia_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('o x o|')


def test_r3_token_invalido_apos_token_valido_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('o| .| inválido')


def test_r3_separador_tab_nao_e_delimitador_e_gera_keyerror():
    # Só o espaço é separador; tab faz 'o\to|' virar um único token inválido.
    with pytest.raises(KeyError):
        parse_music('o\to|')


def test_r3_separador_virgula_nao_e_delimitador_e_gera_keyerror():
    with pytest.raises(KeyError):
        parse_music('o,o|')


def test_r3_entrada_none_levanta_attributeerror():
    # music_string.split falha antes de qualquer acesso ao dicionário
    with pytest.raises(AttributeError):
        parse_music(None)


def test_r3_entrada_nao_string_levanta_attributeerror():
    with pytest.raises(AttributeError):
        parse_music(123)


# ---------------------------------------------------------------------------
# Tipo de retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista_de_inteiros():
    resultado = parse_music('o o| .|')
    assert isinstance(resultado, list)
    assert all(isinstance(v, int) for v in resultado)
