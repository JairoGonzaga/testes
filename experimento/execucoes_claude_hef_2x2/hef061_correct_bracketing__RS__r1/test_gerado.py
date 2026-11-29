import pytest

from alvo import correct_bracketing


# R1 — Exemplos da docstring


def test_r1_unico_parentese_aberto_retorna_false():
    assert correct_bracketing("(") is False


def test_r1_par_simples_retorna_true():
    assert correct_bracketing("()") is True


def test_r1_pares_aninhados_retornam_true():
    assert correct_bracketing("(()())") is True


def test_r1_fechamento_antes_de_abertura_retorna_false():
    assert correct_bracketing(")(()") is False


# R1 — Caminho: laço não executa (string vazia), depth == 0 -> True


def test_r1_string_vazia_retorna_true():
    assert correct_bracketing("") is True


# R1 — Caminho: depth < 0 disparado no primeiro caractere (ramo else, depth -1)


def test_r1_apenas_fechamento_retorna_false():
    assert correct_bracketing(")") is False


def test_r1_fechamento_no_inicio_com_pares_validos_depois_retorna_false():
    assert correct_bracketing(")()") is False


# R1 — Caminho: depth < 0 disparado no meio da string, após depth ter subido


def test_r1_fechamento_extra_no_meio_retorna_false():
    assert correct_bracketing("())(") is False


def test_r1_fechamento_extra_apos_par_completo_retorna_false():
    assert correct_bracketing("()))") is False


# R1 — Caminho: depth == 0 é o limite exato do teste final (ramo False do depth == 0)


def test_r1_abertura_sem_fechamento_retorna_false():
    assert correct_bracketing("(((") is False


def test_r1_abertura_faltando_um_fechamento_retorna_false():
    assert correct_bracketing("(()") is False


def test_r1_depth_zero_apos_multiplos_pares_retorna_true():
    assert correct_bracketing("()()()") is True


# R1 — Limites: depth atinge exatamente 0 e não fica negativo (comparação depth < 0)


def test_r1_depth_zero_exato_no_meio_com_retorno_final_true():
    assert correct_bracketing("()()") is True


def test_r1_depth_um_no_ultimo_caractere_retorna_false():
    assert correct_bracketing("()(") is False


def test_r1_depth_menos_um_e_um_antes_de_positivo_retorna_false():
    # depth vai a -1 antes de qualquer retorno final
    assert correct_bracketing(")(") is False


# R1 — Aninhamento profundo


def test_r1_aninhamento_profundo_balanceado_retorna_true():
    assert correct_bracketing("(((((((((())))))))))") is True


def test_r1_aninhamento_profundo_desbalanceado_retorna_false():
    assert correct_bracketing("((((((((((()))))))))))") is False


# R1 — Entradas com caracteres que não são parênteses (ramo else trata qualquer
# caractere diferente de "(" como fechamento)


def test_r1_caractere_nao_parentese_conta_como_fechamento_retorna_false():
    assert correct_bracketing("a") is False


def test_r1_caractere_nao_parentese_apos_abertura_decrementa_depth():
    # "(a" -> depth 1 e depois 0 -> True, pois qualquer não "(" fecha
    assert correct_bracketing("(a") is True


def test_r1_espacos_contam_como_fechamento():
    assert correct_bracketing("( )") is True


def test_r1_string_com_apenas_caracteres_nao_parentese_retorna_false():
    assert correct_bracketing("abc") is False


# R1 — Tipo de retorno: sempre bool (True/False), nunca None


def test_r1_retorno_e_bool_para_entrada_valida():
    assert isinstance(correct_bracketing("()"), bool)


def test_r1_retorno_e_bool_para_entrada_invalida_de_fechamento():
    assert isinstance(correct_bracketing(")"), bool)


# R1 — Entrada não-string: o código não valida tipo; iterar um int levanta TypeError


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        correct_bracketing(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        correct_bracketing(10)


def test_r1_entrada_lista_de_strings_aceita_iteracao():
    # Lista é iterável: cada item "(" ou ")" é tratado como um caractere
    assert correct_bracketing(["(", ")"]) is True
