"""Testes de regressão para below_zero.

Fixam o comportamento atual da função. Qualquer mudança que altere o
resultado para estas entradas fará o teste falhar.
"""
import pytest

from alvo import below_zero


# R1 — Saldo inicia em zero; retorna True assim que o saldo fica < 0,
#      caso contrário False.

# --- Exemplos da docstring ---

def test_r1_exemplo_docstring_sem_saldo_negativo():
    assert below_zero([1, 2, 3]) is False


def test_r1_exemplo_docstring_com_saldo_negativo():
    assert below_zero([1, 2, -4, 5]) is True


# --- Caminho: lista vazia (laço não executa, retorna False) ---

def test_r1_lista_vazia_retorna_false():
    assert below_zero([]) is False


# --- Caminho: if balance < 0 verdadeiro na primeira operação ---

def test_r1_primeira_operacao_negativa_retorna_true():
    assert below_zero([-1]) is True


def test_r1_primeira_operacao_negativa_grande_retorna_true():
    assert below_zero([-100, 5, 5]) is True


# --- Valores-limite do comparador (balance < 0) ---

def test_r1_saldo_exatamente_zero_nao_e_negativo():
    # Fronteira: balance == 0 não deve disparar o retorno True
    assert below_zero([0]) is False


def test_r1_saldo_zero_apos_operacoes_nao_e_negativo():
    assert below_zero([5, -5]) is False


def test_r1_saldo_um_acima_de_zero_nao_e_negativo():
    assert below_zero([1]) is False


def test_r1_saldo_um_abaixo_de_zero_e_negativo():
    assert below_zero([-1]) is True


def test_r1_saldo_zero_seguido_de_menos_um_retorna_true():
    # Fronteira: sai de 0 para -1 exatamente na segunda operação
    assert below_zero([0, -1]) is True


def test_r1_saldo_um_acima_zero_depois_menos_um_nao_negativo():
    # Fronteira: 1 + (-1) == 0, não é < 0
    assert below_zero([1, -1]) is False


def test_r1_saldo_um_acima_zero_depois_menos_dois_retorna_true():
    assert below_zero([1, -2]) is True


# --- Caminho: saldo volta a ficar não-negativo após ter ficado negativo ---
# O código retorna True no primeiro instante em que o saldo fica < 0,
# então a recuperação posterior não altera o resultado.

def test_r1_negativo_seguido_de_recuperacao_ainda_retorna_true():
    assert below_zero([-1, 10]) is True


def test_r1_saldo_fica_negativo_no_meio_e_recupera_retorna_true():
    assert below_zero([3, -5, 4, 1]) is True


# --- Caminho: laço percorre toda a lista sem saldo negativo ---

def test_r1_todas_operacoes_positivas_retorna_false():
    assert below_zero([1, 2, 3, 4, 5]) is False


def test_r1_muitas_operacoes_sem_ficar_negativo_retorna_false():
    assert below_zero([10, -3, -3, -3, 2, 1]) is False


# --- Entradas com valores grandes e zeros ---

def test_r1_operacoes_zero_nao_alteram_saldo():
    assert below_zero([0, 0, 0]) is False


def test_r1_valores_grandes_sem_negativo_retorna_false():
    assert below_zero([10**9, -10**9, 10**9]) is False


def test_r1_valores_grandes_com_negativo_retorna_true():
    assert below_zero([10**9, -10**9 - 1]) is True


# --- Entradas inválidas / não tratadas pelo código ---
# O código não valida tipos: somas com str levantam TypeError.

def test_r1_entrada_com_string_levanta_type_error():
    with pytest.raises(TypeError):
        below_zero(["1", 2])


def test_r1_entrada_com_none_levanta_type_error():
    with pytest.raises(TypeError):
        below_zero([1, None, 2])


def test_r1_entrada_none_como_lista_levanta_type_error():
    with pytest.raises(TypeError):
        below_zero(None)
