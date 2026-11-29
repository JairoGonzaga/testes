"""Testes de regressão para parse_music.

Fixam o comportamento atual (em produção) da função parse_music.
Qualquer mudança futura que altere esse comportamento deve fazer os testes falharem.
"""
import pytest

from alvo import parse_music


# ---------------------------------------------------------------------------
# R1 — Mapeamento dos símbolos para duração em batidas
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    """Exemplo canônico da docstring deve produzir a lista documentada."""
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_r1_nota_inteira_o_vale_4():
    assert parse_music('o') == [4]


def test_r1_meia_nota_o_pipe_vale_2():
    assert parse_music('o|') == [2]


def test_r1_nota_de_quarto_ponto_pipe_vale_1():
    assert parse_music('.|') == [1]


def test_r1_cada_simbolo_isolado_mapeia_corretamente():
    assert parse_music('o') == [4]
    assert parse_music('o|') == [2]
    assert parse_music('.|') == [1]


def test_r1_sequencia_de_todos_os_simbolos_na_ordem():
    assert parse_music('o o| .|') == [4, 2, 1]


def test_r1_sequencia_repetida_do_mesmo_simbolo():
    assert parse_music('.| .| .| .|') == [1, 1, 1, 1]
    assert parse_music('o o o') == [4, 4, 4]
    assert parse_music('o| o|') == [2, 2]


def test_r1_ordem_dos_elementos_e_preservada():
    assert parse_music('.| o o|') == [1, 4, 2]
    assert parse_music('o| .| o') == [2, 1, 4]


# ---------------------------------------------------------------------------
# R2 — Separação por espaço simples e tratamento de tokens vazios
# ---------------------------------------------------------------------------

def test_r2_string_vazia_retorna_lista_vazia():
    assert parse_music('') == []


def test_r2_apenas_um_espaco_retorna_lista_vazia():
    assert parse_music(' ') == []


def test_r2_apenas_varios_espacos_retorna_lista_vazia():
    assert parse_music('     ') == []


def test_r2_espaco_no_inicio_e_ignorado():
    assert parse_music(' o') == [4]


def test_r2_espaco_no_fim_e_ignorado():
    assert parse_music('o ') == [4]


def test_r2_espacos_no_inicio_e_fim_sao_ignorados():
    assert parse_music('   o o|   ') == [4, 2]


def test_r2_espacos_duplos_entre_tokens_sao_ignorados():
    assert parse_music('o  o|') == [4, 2]


def test_r2_multiplos_espacos_entre_tokens_sao_ignorados():
    assert parse_music('o     .|     o|') == [4, 1, 2]


def test_r2_espacos_mistos_com_tokens_vazios_intermediarios():
    assert parse_music('o   o|  .|') == [4, 2, 1]


# ---------------------------------------------------------------------------
# R2 (continuação) — Tratamento de caracteres de espaçamento que NÃO são ' '
# (split(' ') só separa por espaço literal; tabs/quebras ficam colados aos tokens)
# ---------------------------------------------------------------------------

def test_r2_tab_nao_separa_tokens_e_gera_chave_invalida():
    with pytest.raises(KeyError):
        parse_music('o\to|')


def test_r2_quebra_de_linha_nao_separa_tokens_e_gera_chave_invalida():
    with pytest.raises(KeyError):
        parse_music('o\no|')


# ---------------------------------------------------------------------------
# R3 — Símbolos inválidos / desconhecidos levantam KeyError
# ---------------------------------------------------------------------------

def test_r3_simbolo_desconhecido_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('x')


def test_r3_simbolo_desconhecido_no_meio_da_sequencia_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('o x o|')


def test_r3_token_quase_valido_levanta_keyerror():
    # 'O' maiúsculo, 'o||', '|o' e '.' sozinho não são chaves do mapa
    for entrada in ['O', 'o||', '|o', '.', '|', 'oo']:
        with pytest.raises(KeyError):
            parse_music(entrada)


def test_r3_token_valido_com_sufixo_extra_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('o|.')


def test_r3_digito_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('4')


def test_r3_pontuacao_isolada_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music(',')


def test_r3_erro_ocorre_mesmo_com_tokens_validos_antes_e_depois():
    with pytest.raises(KeyError):
        parse_music('o .| ? o|')


# ---------------------------------------------------------------------------
# R4 — Tipo de retorno: lista de inteiros (um por token não vazio)
# ---------------------------------------------------------------------------

def test_r4_retorno_e_do_tipo_list():
    resultado = parse_music('o o|')
    assert isinstance(resultado, list)


def test_r4_todos_os_elementos_sao_int():
    resultado = parse_music('o o| .|')
    assert all(isinstance(x, int) for x in resultado)


def test_r4_tamanho_do_retorno_igual_ao_numero_de_tokens_nao_vazios():
    assert len(parse_music('o o| .| o| o| .| .| .| .| o o')) == 11
    assert len(parse_music('   o   ')) == 1
    assert len(parse_music('')) == 0


def test_r4_retorno_para_entrada_vazia_e_lista_nova_e_vazia():
    resultado = parse_music('')
    assert resultado == []
    assert isinstance(resultado, list)


def test_r4_chamadas_independentes_nao_compartilham_estado():
    primeiro = parse_music('o')
    segundo = parse_music('.|')
    assert primeiro == [4]
    assert segundo == [1]
    primeiro.append(99)
    assert parse_music('o') == [4]


# ---------------------------------------------------------------------------
# R5 — Sensibilidade a maiúsculas/minúsculas e a entradas não-string
# ---------------------------------------------------------------------------

def test_r5_simbolos_sao_sensiveis_a_caixa():
    with pytest.raises(KeyError):
        parse_music('O')


def test_r5_entrada_nao_string_levanta_attributeerror():
    with pytest.raises(AttributeError):
        parse_music(None)


def test_r5_entrada_lista_levanta_attributeerror():
    with pytest.raises(AttributeError):
        parse_music(['o', 'o|'])


def test_r5_entrada_inteira_levanta_attributeerror():
    with pytest.raises(AttributeError):
        parse_music(4)
