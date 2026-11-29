import pytest
from alvo import is_nested


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento documentado)
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_nested_simples_retorna_true():
    assert is_nested('[[]]') is True


def test_r1_docstring_exemplo_muitos_fechamentos_retorna_false():
    assert is_nested('[]]]]]]][[[[[]') is False


def test_r1_docstring_exemplo_pares_sequenciais_retorna_false():
    assert is_nested('[][]') is False


def test_r1_docstring_exemplo_par_unico_retorna_false():
    assert is_nested('[]') is False


def test_r1_docstring_exemplo_nested_com_irmao_retorna_true():
    assert is_nested('[[][]]') is True


def test_r1_docstring_exemplo_nested_seguido_de_abertura_retorna_true():
    assert is_nested('[[]][[') is True


# ---------------------------------------------------------------------------
# R1 - Caminhos de retorno: cnt >= 2 (valores-limite de cnt)
# ---------------------------------------------------------------------------

def test_r1_cnt_zero_string_vazia_retorna_false():
    assert is_nested('') is False


def test_r1_cnt_zero_so_fechamentos_retorna_false():
    assert is_nested(']]]') is False


def test_r1_cnt_zero_so_aberturas_retorna_false():
    assert is_nested('[[[') is False


def test_r1_cnt_um_uma_abertura_com_fechamento_retorna_false():
    assert is_nested('[]') is False


def test_r1_cnt_dois_limite_inferior_retorna_true():
    assert is_nested('[[]]') is True


def test_r1_cnt_tres_acima_do_limite_retorna_true():
    assert is_nested('[[[]]]') is True


# ---------------------------------------------------------------------------
# R1 - Comparação `i < l` (i no limite de closing_bracket_index)
# ---------------------------------------------------------------------------

def test_r1_i_menor_que_l_pareia_fechamento_disponivel():
    assert is_nested('[[]]') is True


def test_r1_i_igual_a_l_sem_fechamentos_restantes_retorna_false():
    # Só um fechamento: após consumi-lo, i == l e as aberturas seguintes não pareiam
    assert is_nested('[[') is False


def test_r1_i_igual_a_l_fechamento_esgotado_antes_das_aberturas():
    assert is_nested('[]][[') is False


# ---------------------------------------------------------------------------
# R1 - Comparação `idx < closing_bracket_index[i]` (posição relativa)
# ---------------------------------------------------------------------------

def test_r1_idx_menor_que_fechamento_pareia():
    assert is_nested('[[]]') is True


def test_r1_idx_igual_ao_fechamento_nao_pareia():
    # Não há posição em que idx == closing; cobre o lado "não menor"
    assert is_nested(']['  ) is False


def test_r1_idx_maior_que_fechamento_nao_pareia():
    assert is_nested('][[') is False


def test_r1_fechamento_antes_da_abertura_nao_conta_como_par():
    assert is_nested('][][') is False


# ---------------------------------------------------------------------------
# R1 - Ramo `if string[i] == '['` e ramo `else` (qualquer outro caractere
# é tratado como fechamento)
# ---------------------------------------------------------------------------

def test_r1_caractere_abertura_e_contado_como_abertura():
    assert is_nested('[[]]') is True


def test_r1_caractere_nao_abertura_e_tratado_como_fechamento():
    # 'x' cai no else e é contado como fechamento
    assert is_nested('[[x]') is True


def test_r1_espaco_tratado_como_fechamento():
    assert is_nested('[[ ]') is True


def test_r1_parenteses_tratados_como_fechamento():
    assert is_nested('[[)]') is True


def test_r1_apenas_caracteres_nao_abertura_retorna_false():
    assert is_nested('abc') is False


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / fora do domínio (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_string_lista_levanta_erro():
    with pytest.raises(TypeError):
        is_nested(None)


def test_r1_entrada_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        is_nested(123)


def test_r1_string_com_espacos_ao_redor_dos_colchetes():
    assert is_nested(' [[]] ') is True


def test_r1_string_longa_nested_no_fim_retorna_true():
    assert is_nested('[]' * 50 + '[[]]') is True


def test_r1_string_longa_sem_nested_retorna_false():
    assert is_nested('[]' * 50) is False
