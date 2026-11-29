import pytest
from alvo import below_zero


# R1 — Saldo inicial é zero; a função deve retornar True assim que o saldo
# ficar abaixo de zero em algum ponto, e False caso contrário.


def test_r1_exemplo_docstring_sem_saldo_negativo():
    # Exemplo da docstring: saldo nunca fica abaixo de zero
    assert below_zero([1, 2, 3]) is False


def test_r1_exemplo_docstring_com_saldo_negativo():
    # Exemplo da docstring: saldo fica abaixo de zero após o saque de -4
    assert below_zero([1, 2, -4, 5]) is True


def test_r1_lista_vazia_retorna_false():
    # Saldo inicial zero e nenhuma operação: nunca fica abaixo de zero
    assert below_zero([]) is False


def test_r1_saque_que_leva_saldo_exatamente_a_zero_retorna_false():
    # Saldo chega a zero, mas não fica abaixo de zero
    assert below_zero([5, -5]) is False


def test_r1_saque_que_leva_saldo_a_um_abaixo_de_zero_retorna_true():
    # Fronteira: saldo vai para -1, abaixo de zero
    assert below_zero([5, -6]) is True


def test_r1_primeira_operacao_saque_retorna_true():
    # Saldo inicial zero; primeiro saque já deixa o saldo negativo
    assert below_zero([-1]) is True


def test_r1_primeira_operacao_deposito_retorna_false():
    # Depósito positivo inicial mantém saldo não negativo
    assert below_zero([1]) is False


def test_r1_operacao_zero_nao_altera_saldo_retorna_false():
    # Operações de valor zero não mudam o saldo, que permanece em zero
    assert below_zero([0, 0, 0]) is False


def test_r1_saldo_negativo_no_meio_da_sequencia_retorna_true():
    # Saldo fica negativo em um ponto intermediário, mesmo que depois se recupere
    assert below_zero([10, -20, 15]) is True


def test_r1_saldo_negativo_apenas_no_fim_retorna_true():
    # Saldo só cai abaixo de zero na última operação
    assert below_zero([3, 3, 3, -10]) is True


def test_r1_recuperacao_apos_saldo_negativo_ainda_retorna_true():
    # A função deve retornar True assim que o saldo fica negativo,
    # independentemente de operações posteriores o recuperarem
    assert below_zero([-1, 100, 100]) is True


def test_r1_somente_depositos_retorna_false():
    # Apenas depósitos positivos: saldo sempre não negativo
    assert below_zero([1, 2, 3, 4, 5]) is False


def test_r1_somente_saques_retorna_true():
    # Apenas saques: o saldo cai abaixo de zero no primeiro saque
    assert below_zero([-1, -2, -3]) is True
