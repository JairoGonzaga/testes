"""Testes de regressão para below_zero.

Fixam o comportamento atual (código em produção). Qualquer mudança que
altere o resultado para estas entradas deve fazer o teste falhar.
"""
import pytest

from alvo import below_zero


# R1 — Saldo inicial zero; retorna True assim que o saldo fica < 0,
# caso contrário False. Exemplos da docstring.

def test_r1_exemplo_docstring_sem_saldo_negativo():
    # Exemplo 1 da docstring: saldo 1, 3, 6 -> nunca negativo
    assert below_zero([1, 2, 3]) is False


def test_r1_exemplo_docstring_com_saldo_negativo():
    # Exemplo 2 da docstring: saldo 1, 3, -1 (negativo) -> True
    assert below_zero([1, 2, -4, 5]) is True


# R1 — Caminho do laço sem nenhuma operação: saldo permanece 0 -> False.

def test_r1_lista_vazia_retorna_false():
    assert below_zero([]) is False


# R1 — Limite: saldo exatamente igual a zero NÃO é "abaixo de zero".
# Código usa `balance < 0`, logo 0 deve retornar False.

def test_r1_saldo_exatamente_zero_retorna_false():
    assert below_zero([0]) is False


def test_r1_saldo_zero_apos_operacoes_retorna_false():
    # Saldo passa por 5 e volta exatamente a 0, nunca fica < 0
    assert below_zero([5, -5]) is False


# R1 — Limite: saldo -1 já é abaixo de zero -> True (lado oposto do limite).

def test_r1_saldo_um_abaixo_de_zero_retorna_true():
    assert below_zero([-1]) is True


def test_r1_saldo_um_acima_de_zero_retorna_false():
    assert below_zero([1]) is False


# R1 — Primeira operação negativa já torna o saldo negativo.

def test_r1_primeira_operacao_negativa_retorna_true():
    assert below_zero([-10, 5, 5]) is True


# R1 — Retorno antecipado: assim que o saldo fica negativo, retorna True
# mesmo que operações posteriores recuperem o saldo.

def test_r1_retorno_antecipado_mesmo_com_recuperacao_posterior():
    # Saldo: -3 (True já aqui); depois sobe para 100
    assert below_zero([-3, 100, 100]) is True


def test_r1_saldo_negativo_no_meio_da_lista_retorna_true():
    # Saldo: 2, 4, 1, -2 (negativo na 4ª operação)
    assert below_zero([2, 2, -3, -3, 10]) is True


# R1 — Ramo em que o saldo nunca cai abaixo de zero ao longo de toda a lista.

def test_r1_saldo_sempre_nao_negativo_retorna_false():
    assert below_zero([3, -1, 2, -2, 0, 4]) is False


# R1 — Ramo `if balance < 0` nunca verdadeiro em lista só de depósitos grandes.

def test_r1_somente_depositos_retorna_false():
    assert below_zero([10, 20, 30, 40]) is False


# R1 — Somente saques: o primeiro saque que leva o saldo a < 0 -> True.

def test_r1_somente_saques_retorna_true():
    assert below_zero([-1, -1, -1]) is True


# R1 — Valores-limite do saldo: passa de 0 para -1 exatamente na última operação.

def test_r1_limite_saldo_passa_de_zero_para_negativo_na_ultima_operacao():
    assert below_zero([1, 1, 1, -4]) is True


def test_r1_limite_saldo_chega_a_zero_na_ultima_operacao():
    assert below_zero([1, 1, 1, -3]) is False


# R1 — Grandes valores inteiros.

def test_r1_valores_grandes_que_geram_saldo_negativo():
    assert below_zero([10**12, -(10**12) - 1]) is True


def test_r1_valores_grandes_que_geram_saldo_zero():
    assert below_zero([10**12, -(10**12)]) is False


# R1 — Entradas inválidas: o código não valida tipos; operações não numéricas
# causam TypeError ao somar com int.

def test_r1_entrada_invalida_none_na_lista_levanta_type_error():
    with pytest.raises(TypeError):
        below_zero([1, None, 2])


def test_r1_entrada_invalida_string_na_lista_levanta_type_error():
    with pytest.raises(TypeError):
        below_zero([1, "2", 3])


def test_r1_entrada_invalida_operations_none_levanta_type_error():
    with pytest.raises(TypeError):
        below_zero(None)
