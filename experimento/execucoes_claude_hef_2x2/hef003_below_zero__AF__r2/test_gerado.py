import pytest
from alvo import below_zero


# R1 — Saldo começa em zero; retorna True se, em algum ponto, o saldo ficar abaixo de zero.
# Retorna False caso o saldo nunca fique abaixo de zero.


def test_r1_exemplo_docstring_sem_saldo_negativo():
    # Exemplo da docstring: depósitos apenas, nunca fica abaixo de zero
    assert below_zero([1, 2, 3]) is False


def test_r1_exemplo_docstring_com_saldo_negativo():
    # Exemplo da docstring: saldo fica abaixo de zero após o saque de -4
    assert below_zero([1, 2, -4, 5]) is True


def test_r1_lista_vazia_retorna_false():
    # Saldo inicial é zero, nenhuma operação => nunca abaixo de zero
    assert below_zero([]) is False


def test_r1_saldo_exatamente_zero_nao_e_abaixo_de_zero():
    # Fronteira: saldo chega a exatamente zero, não está abaixo de zero
    assert below_zero([1, -1]) is False


def test_r1_saldo_um_abaixo_de_zero_retorna_true():
    # Fronteira: saldo chega a -1, que está abaixo de zero
    assert below_zero([1, -2]) is True


def test_r1_primeira_operacao_negativa_retorna_true():
    # Saldo inicial zero; primeiro saque já deixa o saldo abaixo de zero
    assert below_zero([-1]) is True


def test_r1_saldo_negativo_no_meio_seguido_de_recuperacao_retorna_true():
    # Basta uma vez ficar abaixo de zero, mesmo que depois se recupere
    assert below_zero([5, -10, 20, 30]) is True


def test_r1_saldo_nunca_negativo_com_muitas_operacoes_retorna_false():
    assert below_zero([3, -1, 2, -4, 5, -5]) is False


def test_r1_apenas_depositos_retorna_false():
    assert below_zero([10, 20, 30, 40]) is False


def test_r1_saques_levando_a_negativo_retorna_true():
    assert below_zero([-1, -1, -1]) is True


def test_r1_saldo_zero_repetido_nao_e_negativo():
    # Saldo passa por zero várias vezes sem ficar abaixo
    assert below_zero([5, -5, 3, -3, 0]) is False


def test_r1_retorno_e_booleano():
    assert isinstance(below_zero([1, 2, 3]), bool)
    assert isinstance(below_zero([1, -5]), bool)
