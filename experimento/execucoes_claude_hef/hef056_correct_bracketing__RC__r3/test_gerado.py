"""Testes de regressão para correct_bracketing.

Fixam o comportamento atual da função. Qualquer mudança que altere
os resultados abaixo fará o teste correspondente falhar.
"""
import pytest

from alvo import correct_bracketing


# ---------------------------------------------------------------------------
# R1 — Retorna True se e somente se cada "<" tiver um ">" correspondente.
# ---------------------------------------------------------------------------

# Exemplos da docstring original
def test_r1_exemplo_docstring_um_abre_sem_fecha():
    assert correct_bracketing("<") is False


def test_r1_exemplo_docstring_par_simples():
    assert correct_bracketing("<>") is True


def test_r1_exemplo_docstring_aninhados_e_sequenciais():
    assert correct_bracketing("<<><>>") is True


def test_r1_exemplo_docstring_fecha_antes_de_abrir():
    assert correct_bracketing("><<>") is False


# Caminho: string vazia (laço não executa, depth == 0 no retorno)
def test_r1_string_vazia_retorna_true():
    assert correct_bracketing("") is True


# Caminho: apenas um ">" (depth fica negativo na primeira iteração -> False)
def test_r1_apenas_fechamento_retorna_false():
    assert correct_bracketing(">") is False


# Caminho: apenas aberturas (depth > 0 no retorno -> False)
def test_r1_apenas_aberturas_retorna_false():
    assert correct_bracketing("<<<") is False


# Caminho: depth < 0 no meio, mas depth final == 0 (deve retornar False antecipadamente)
def test_r1_fechamento_extra_no_meio_com_saldo_final_zero_retorna_false():
    assert correct_bracketing("><") is False


def test_r1_fecha_antes_de_abrir_com_pares_depois_retorna_false():
    assert correct_bracketing("><<>>") is False


# Valores-limite do ramo "depth < 0": exatamente zero vs. um abaixo de zero
def test_r1_depth_chega_a_zero_sem_ficar_negativo_no_meio():
    # depth: 1,0,1,0 -> nunca < 0 -> True
    assert correct_bracketing("<><>") is True


def test_r1_depth_vai_a_menos_um_no_ultimo_caractere():
    # depth: 1,0,-1 -> False antecipado
    assert correct_bracketing("<>>") is False


# Valores-limite do retorno "depth == 0": zero vs. diferente de zero
def test_r1_depth_final_um_retorna_false():
    assert correct_bracketing("<<>") is False


def test_r1_depth_final_zero_retorna_true():
    assert correct_bracketing("<<>>") is True


# Profundidade maior que 1 que se resolve
def test_r1_aninhamento_profundo_balanceado_retorna_true():
    assert correct_bracketing("<<<<>>>>") is True


def test_r1_aninhamento_profundo_desbalanceado_retorna_false():
    assert correct_bracketing("<<<<>>>") is False


# ---------------------------------------------------------------------------
# Entradas inválidas / caracteres fora do alfabeto "<" e ">".
# O código trata qualquer caractere que não seja "<" como fechamento.
# ---------------------------------------------------------------------------

def test_r1_caractere_nao_bracket_e_tratado_como_fechamento_true():
    # "a" conta como fechamento: depth -1 -> False
    assert correct_bracketing("a") is False


def test_r1_espaco_tratado_como_fechamento_retorna_false():
    assert correct_bracketing(" ") is False


def test_r1_par_com_caractere_estranho_no_meio_retorna_false():
    # "<a>": depth 1, 0, -1 -> False
    assert correct_bracketing("<a>") is False


def test_r1_abertura_seguida_de_caractere_estranho_retorna_true():
    # "<x": depth 1, 0 -> True (x é contado como fechamento)
    assert correct_bracketing("<x") is True


def test_r1_string_com_apenas_espacos_retorna_false():
    assert correct_bracketing("   ") is False


@pytest.mark.parametrize("entrada", ["<>", "<<>>", "<><>", "<<><>>"])
def test_r1_balanceados_parametrizados_retornam_true(entrada):
    assert correct_bracketing(entrada) is True


@pytest.mark.parametrize("entrada", ["<", ">", "<<>", "><", "><<>", "<>>", "<<<"])
def test_r1_desbalanceados_parametrizados_retornam_false(entrada):
    assert correct_bracketing(entrada) is False
