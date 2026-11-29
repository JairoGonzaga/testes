import pytest
from alvo import is_nested


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento documentado)
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_nested_simples():
    assert is_nested('[[]]') is True


def test_r1_docstring_exemplo_muitos_fechamentos_sequencia_longa():
    assert is_nested('[]]]]]]][[[[[]') is False


def test_r1_docstring_exemplo_pares_sequenciais():
    assert is_nested('[][]') is False


def test_r1_docstring_exemplo_par_unico():
    assert is_nested('[]') is False


def test_r1_docstring_exemplo_nested_com_irmao():
    assert is_nested('[[][]]') is True


def test_r1_docstring_exemplo_nested_seguido_de_abertura():
    assert is_nested('[[]][[') is True


# ---------------------------------------------------------------------------
# R1 — Caminhos do código: laço de coleta (if/else)
# ---------------------------------------------------------------------------

def test_r1_caminho_string_vazia_nenhum_bracket():
    # Nenhum caractere: ambas as listas vazias, laço principal não executa.
    assert is_nested('') is False


def test_r1_caminho_somente_aberturas():
    # Só entra no ramo '[' ; lista de fechamentos vazia -> i < l sempre falso.
    assert is_nested('[[[[') is False


def test_r1_caminho_somente_fechamentos():
    # Só entra no ramo else ; nenhuma abertura -> laço externo não executa.
    assert is_nested(']]]]') is False


def test_r1_caminho_caractere_nao_colchete_tratado_como_fechamento():
    # Qualquer caractere diferente de '[' cai no else (comportamento atual).
    assert is_nested('[a]') is False


def test_r1_caminho_caractere_nao_colchete_nested_tratado_como_fechamento():
    # Caracteres não-colchete são contados como fechamentos: '[[a]]' -> True.
    assert is_nested('[[a]]') is True


def test_r1_caminho_espaco_tratado_como_fechamento():
    assert is_nested('[ [ ] ]') is True


# ---------------------------------------------------------------------------
# R1 — Caminhos do código: laço de casamento (if i < l and idx < closing[i])
# ---------------------------------------------------------------------------

def test_r1_limite_i_igual_l_nenhum_fechamento_restante():
    # Após consumir todos os fechamentos, 'i < l' torna-se falso.
    # '[[]' : 2 aberturas, 1 fechamento -> apenas 1 casamento -> False.
    assert is_nested('[[]') is False


def test_r1_limite_idx_menor_que_fechamento_casa():
    # '[]' : idx 0 < fechamento 1 -> casa; cnt = 1 -> False.
    assert is_nested('[]') is False


def test_r1_limite_idx_igual_fechamento_nao_casa():
    # Abertura e fechamento nunca compartilham índice; garantimos que a
    # comparação estrita impede casamento quando idx == closing[i].
    # Caso de fronteira: '][' -> fechamento antes da abertura, nada casa.
    assert is_nested('][') is False


def test_r1_limite_abertura_depois_do_fechamento_nao_casa():
    # Fechamento em índice menor que a abertura: não casa.
    assert is_nested('][[') is False


def test_r1_limite_exatamente_dois_casamentos_retorna_true():
    # cnt == 2 -> limite inferior da condição 'cnt >= 2'.
    assert is_nested('[[]]') is True


def test_r1_limite_exatamente_um_casamento_retorna_false():
    # cnt == 1 -> limite logo abaixo de 'cnt >= 2'.
    assert is_nested('[]') is False


def test_r1_limite_zero_casamentos_retorna_false():
    # cnt == 0 -> limite inferior absoluto.
    assert is_nested('][') is False




def test_r1_muitos_casamentos_aninhados_true():
    assert is_nested('[[[[]]]]') is True


def test_r1_nested_com_fechamentos_extras_no_fim():
    assert is_nested('[[]]]]') is True


def test_r1_fechamentos_extras_no_inicio_nao_impedem_nested():
    assert is_nested(']][[]]') is True


def test_r1_abertura_extra_nao_impede_par_nested():
    assert is_nested('[[[]]') is True


def test_r1_saldo_desbalanceado_com_dois_casamentos_true():
    # Duas aberturas casam com dois fechamentos em ordem, mesmo com sobras.
    assert is_nested('[[]]]') is True
