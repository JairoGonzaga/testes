"""Testes de regressão para correct_bracketing (HumanEval/61).

Fixam o comportamento atual da função. Qualquer mudança que altere
o resultado para estas entradas deve fazer o teste falhar.
"""
import pytest

from alvo import correct_bracketing


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_abre_sem_fechar():
    assert correct_bracketing("(") is False


def test_r1_exemplo_docstring_par_simples():
    assert correct_bracketing("()") is True


def test_r1_exemplo_docstring_aninhado_balanceado():
    assert correct_bracketing("(()())") is True


def test_r1_exemplo_docstring_fecha_antes_de_abrir():
    assert correct_bracketing(")(()") is False


# ---------------------------------------------------------------------------
# R1 — Caminho: laço não executa (entrada vazia) -> depth == 0 -> True
# ---------------------------------------------------------------------------

def test_r1_entrada_vazia_retorna_true():
    assert correct_bracketing("") is True


# ---------------------------------------------------------------------------
# R1 — Caminho do if (b == "("): incremento de depth
# ---------------------------------------------------------------------------

def test_r1_unica_abertura_retorna_false():
    # depth sobe para 1 e nunca volta a 0
    assert correct_bracketing("(") is False


def test_r1_duas_aberturas_sem_fechamento_retorna_false():
    assert correct_bracketing("((") is False


def test_r1_tres_aberturas_sem_fechamento_retorna_false():
    assert correct_bracketing("(((") is False


# ---------------------------------------------------------------------------
# R1 — Caminho do else (b != "("): decremento de depth
# ---------------------------------------------------------------------------

def test_r1_unico_fechamento_retorna_false():
    # depth desce para -1 imediatamente -> retorno antecipado False
    assert correct_bracketing(")") is False


def test_r1_dois_fechamentos_sem_abertura_retorna_false():
    assert correct_bracketing("))") is False


# ---------------------------------------------------------------------------
# R1 — Caminho do if (depth < 0): retorno antecipado False
# Limite: depth == 0 NÃO dispara; depth == -1 dispara
# ---------------------------------------------------------------------------

def test_r1_depth_exatamente_zero_nao_dispara_retorno_antecipado():
    # depth chega a 0 e volta a 0; nunca cai abaixo de zero
    assert correct_bracketing("()") is True


def test_r1_depth_cai_para_menos_um_dispara_retorno_antecipado():
    # Primeiro fechamento leva depth a -1 -> False antes do fim do laço
    assert correct_bracketing(")(") is False


def test_r1_depth_negativo_no_meio_com_saldo_final_zero():
    # Saldo final seria 0, mas depth ficou negativo no meio -> False
    assert correct_bracketing(")()(") is False


def test_r1_depth_negativo_apos_par_valido():
    # "()" é válido, mas o ")" extra leva depth a -1
    assert correct_bracketing("())") is False


# ---------------------------------------------------------------------------
# R1 — Caminho do retorno final: depth == 0
# Limite: depth == 0 -> True; depth > 0 -> False; depth < 0 já tratado acima
# ---------------------------------------------------------------------------

def test_r1_retorno_final_depth_zero_true():
    assert correct_bracketing("(())") is True


def test_r1_retorno_final_depth_positivo_false():
    # Sem retorno antecipado, depth final = 1 -> False
    assert correct_bracketing("(()") is False


def test_r1_retorno_final_depth_positivo_maior_que_um_false():
    assert correct_bracketing("((()") is False


# ---------------------------------------------------------------------------
# R1 — Padrões balanceados e não balanceados variados
# ---------------------------------------------------------------------------

def test_r1_pares_consecutivos_true():
    assert correct_bracketing("()()()") is True


def test_r1_aninhamento_profundo_true():
    assert correct_bracketing("((((()))))") is True


def test_r1_aninhamento_profundo_faltando_um_fechamento_false():
    assert correct_bracketing("((((())))") is False


def test_r1_aninhamento_profundo_sobrando_um_fechamento_false():
    assert correct_bracketing("((((()))))))") is False


def test_r1_mistura_balanceada_complexa_true():
    assert correct_bracketing("(()())(())()") is True


def test_r1_mistura_com_fechamento_precoce_false():
    assert correct_bracketing("(()))(()") is False


# ---------------------------------------------------------------------------
# R1 — Entradas fora do alfabeto ("(" e ")")
# O código trata qualquer caractere que não seja "(" como fechamento.
# Estes testes fixam esse comportamento atual.
# ---------------------------------------------------------------------------

def test_r1_caractere_nao_parentese_conta_como_fechamento_false():
    # "a" é tratado como ")" -> depth -1 -> False
    assert correct_bracketing("a") is False


def test_r1_espaco_conta_como_fechamento_false():
    assert correct_bracketing(" ") is False


def test_r1_par_com_caractere_intermediario_tratado_como_fechamento():
    # "(x)" -> "(" +1, "x" -1 -> 0, ")" -1 -> -1 -> False
    assert correct_bracketing("(x)") is False


def test_r1_abre_seguido_de_caractere_nao_parentese_true():
    # "(" +1, "x" -1 -> 0 -> True
    assert correct_bracketing("(x") is True


# ---------------------------------------------------------------------------
# R1 — Tipos de entrada inválidos
# Não há validação explícita; a função itera sobre a entrada.
# ---------------------------------------------------------------------------

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        correct_bracketing(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        correct_bracketing(123)


def test_r1_lista_de_strings_de_um_caractere_segue_regra_do_laco():
    # Iterar uma lista de "(" e ")" funciona como a string equivalente
    assert correct_bracketing(["(", ")"]) is True


def test_r1_lista_com_fechamento_inicial_false():
    assert correct_bracketing([")", "("]) is False
