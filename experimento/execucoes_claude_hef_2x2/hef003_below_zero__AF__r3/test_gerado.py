import pytest
from alvo import below_zero


# R1 — Saldo inicial zero; retorna True se, em algum ponto, o saldo ficar abaixo de zero.

def test_r1_exemplo_docstring_sem_saldo_negativo():
    # Exemplo da docstring: depósitos apenas, saldo nunca fica abaixo de zero
    assert below_zero([1, 2, 3]) is False


def test_r1_exemplo_docstring_com_saldo_negativo():
    # Exemplo da docstring: saldo fica negativo após o saque de -4
    assert below_zero([1, 2, -4, 5]) is True


def test_r1_lista_vazia_retorna_false():
    # Conta começa com saldo zero e nenhuma operação: nunca cai abaixo de zero
    assert below_zero([]) is False


def test_r1_saque_que_leva_saldo_a_negativo_no_primeiro_passo():
    # Saldo inicial zero; primeiro saque de -1 deixa saldo em -1 (abaixo de zero)
    assert below_zero([-1]) is True


def test_r1_saldo_exatamente_zero_nao_e_abaixo_de_zero():
    # Fronteira: saldo chega a exatamente zero, que não é "abaixo de zero"
    assert below_zero([5, -5]) is False


def test_r1_saldo_um_abaixo_de_zero_e_detectado():
    # Fronteira: saldo chega a -1, que é abaixo de zero
    assert below_zero([5, -6]) is True


def test_r1_saldo_negativo_no_meio_da_sequencia_e_detectado():
    # Deve retornar True assim que o saldo cai abaixo de zero em um ponto intermediário,
    # mesmo que a conta se recupere depois
    assert below_zero([10, -11, 20, 30]) is True


def test_r1_saldo_sempre_nao_negativo_com_varios_movimentos():
    # Saldo oscila mas nunca fica abaixo de zero
    assert below_zero([3, -1, 2, -4, 5]) is False


def test_r1_retorno_e_booleano_verdadeiro():
    # O retorno deve ser exatamente True (booleano) quando há saldo negativo
    resultado = below_zero([-10])
    assert resultado is True
    assert isinstance(resultado, bool)


def test_r1_retorno_e_booleano_falso():
    # O retorno deve ser exatamente False (booleano) quando não há saldo negativo
    resultado = below_zero([1, 1])
    assert resultado is False
    assert isinstance(resultado, bool)
