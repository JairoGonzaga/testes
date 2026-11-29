"""Testes de regressão para correct_bracketing.

Fixam o comportamento atual do código em produção. Qualquer mudança que
altere os resultados abaixo deve fazer o teste falhar.
"""
import pytest

from alvo import correct_bracketing


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_unico_abre_retorna_false():
    assert correct_bracketing("(") is False


def test_r1_exemplo_par_simples_retorna_true():
    assert correct_bracketing("()") is True


def test_r1_exemplo_aninhado_balanceado_retorna_true():
    assert correct_bracketing("(()())") is True


def test_r1_exemplo_fecha_antes_de_abrir_retorna_false():
    assert correct_bracketing(")(()") is False


# ---------------------------------------------------------------------------
# R1 — Caminho: laço não executa (string vazia) -> depth == 0 -> True
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_true():
    assert correct_bracketing("") is True


# ---------------------------------------------------------------------------
# R1 — Caminho: if b == "(" verdadeiro (incrementa depth)
# ---------------------------------------------------------------------------

def test_r1_unico_abre_incrementa_depth_e_retorna_false():
    assert correct_bracketing("(") is False


def test_r1_so_aberturas_retornam_false():
    assert correct_bracketing("((((") is False


# ---------------------------------------------------------------------------
# R1 — Caminho: else (qualquer outro caractere decrementa depth)
# ---------------------------------------------------------------------------

def test_r1_unico_fecha_retorna_false_por_depth_negativo():
    # depth vai para -1 -> if depth < 0 dispara
    assert correct_bracketing(")") is False


def test_r1_so_fechamentos_retornam_false():
    assert correct_bracketing(")))") is False


# ---------------------------------------------------------------------------
# R1 — Caminho: if depth < 0 verdadeiro (retorno antecipado False)
# ---------------------------------------------------------------------------

def test_r1_depth_negativo_no_meio_retorna_false_antecipado():
    # fecha antes de abrir, mesmo que depois balanceie
    assert correct_bracketing(")(") is False


def test_r1_depth_negativo_apos_par_valido_retorna_false():
    assert correct_bracketing("())(") is False


def test_r1_depth_negativo_com_saldo_final_zero_ainda_retorna_false():
    # saldo final seria 0 se ignorado o negativo intermediário
    assert correct_bracketing(")()(") is False


# ---------------------------------------------------------------------------
# R1 — Caminho: if depth < 0 falso (depth == 0 exatamente, continua)
# ---------------------------------------------------------------------------

def test_r1_depth_toca_zero_no_meio_e_continua_retorna_true():
    # depth vai a 0 em "()" e depois sobe e desce de novo
    assert correct_bracketing("()()") is True


def test_r1_depth_zero_no_limite_nao_dispara_retorno_antecipado():
    # limite: depth == 0 não é < 0
    assert correct_bracketing("()") is True


# ---------------------------------------------------------------------------
# R1 — Caminho: return depth == 0 verdadeiro / falso
# ---------------------------------------------------------------------------

def test_r1_retorno_final_true_quando_depth_zero():
    assert correct_bracketing("(())") is True


def test_r1_retorno_final_false_quando_depth_positivo():
    assert correct_bracketing("(()") is False


def test_r1_retorno_final_false_quando_depth_positivo_com_fechamentos_parciais():
    assert correct_bracketing("(()())(") is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite de profundidade
# ---------------------------------------------------------------------------

def test_r1_profundidade_um_balanceada():
    assert correct_bracketing("()") is True


def test_r1_profundidade_um_desbalanceada_por_excesso_de_abertura():
    assert correct_bracketing("(") is False


def test_r1_profundidade_um_desbalanceada_por_excesso_de_fechamento():
    assert correct_bracketing(")") is False


def test_r1_profundidade_grande_balanceada():
    assert correct_bracketing("(" * 500 + ")" * 500) is True


def test_r1_profundidade_grande_desbalanceada_por_um():
    assert correct_bracketing("(" * 500 + ")" * 499) is False


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / caracteres fora de "(" e ")"
# (o código trata qualquer caractere que não seja "(" como fechamento)
# ---------------------------------------------------------------------------

def test_r1_caractere_invalido_e_tratado_como_fechamento():
    # "a" não é "(" -> entra no else e decrementa depth
    assert correct_bracketing("a") is False


def test_r1_caractere_invalido_com_abertura_compensa_como_fechamento():
    # "(" +1, "x" -1 -> depth 0 -> True
    assert correct_bracketing("(x") is True


def test_r1_espaco_tratado_como_fechamento():
    assert correct_bracketing(" ") is False


def test_r1_espaco_entre_par_valido_gera_depth_negativo():
    # "( )" -> +1, else(" ") -> 0, else(")") -> -1 -> False
    assert correct_bracketing("( )") is False


def test_r1_colchete_tratado_como_fechamento():
    assert correct_bracketing("[") is False


def test_r1_par_de_colchetes_retorna_false():
    # "[" decrementa depth (else) -> -1 -> False
    assert correct_bracketing("[]") is False
