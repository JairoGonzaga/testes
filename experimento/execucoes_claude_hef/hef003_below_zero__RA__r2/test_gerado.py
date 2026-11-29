import pytest
from alvo import below_zero


# R1: detectar se o saldo, começando em zero, fica abaixo de zero em algum ponto.
# Retorna True assim que o saldo fica negativo; caso contrário, False.


# --- Exemplos da docstring ---

def test_r1_docstring_exemplo_sem_negativo_retorna_false():
    assert below_zero([1, 2, 3]) is False


def test_r1_docstring_exemplo_com_negativo_retorna_true():
    assert below_zero([1, 2, -4, 5]) is True


# --- Lista vazia (saldo permanece em zero, não é abaixo de zero) ---

def test_r1_lista_vazia_retorna_false():
    assert below_zero([]) is False


# --- Caminho em que o laço termina sem nunca entrar no if (retorno False) ---

def test_r1_somente_depositos_retorna_false():
    assert below_zero([10, 20, 30]) is False


def test_r1_um_unico_deposito_positivo_retorna_false():
    assert below_zero([5]) is False


def test_r1_operacoes_zero_retornam_false():
    assert below_zero([0, 0, 0]) is False


# --- Valores-limite da comparação balance < 0 ---

def test_r1_saldo_exatamente_zero_retorna_false():
    # saldo chega a 0 (não é < 0)
    assert below_zero([5, -5]) is False


def test_r1_saldo_um_abaixo_de_zero_retorna_true():
    # saldo chega a -1 (< 0)
    assert below_zero([5, -6]) is True


def test_r1_saldo_um_acima_de_zero_retorna_false():
    # saldo chega a 1 (não é < 0)
    assert below_zero([5, -4]) is False


def test_r1_primeira_operacao_negativa_retorna_true():
    assert below_zero([-1]) is True


def test_r1_primeira_operacao_zero_nao_fica_negativa():
    assert below_zero([0]) is False


def test_r1_saldo_zero_seguido_de_negativo_retorna_true():
    assert below_zero([0, -1]) is True


# --- Retorno antecipado: ao cair abaixo de zero, retorna True mesmo com operações posteriores ---

def test_r1_retorno_antecipado_ignora_operacoes_posteriores():
    # Após o saldo cair abaixo de zero, o restante não altera o resultado (True)
    assert below_zero([-1, 100, 100, 100]) is True


def test_r1_recuperacao_apos_negativo_ainda_retorna_true():
    # Saldo fica negativo em algum ponto, depois se recupera: ainda True
    assert below_zero([3, -5, 10, 10]) is True


def test_r1_negativo_no_meio_da_lista_retorna_true():
    assert below_zero([1, 2, -4, 5]) is True


def test_r1_negativo_no_fim_da_lista_retorna_true():
    assert below_zero([1, 2, 3, -10]) is True


# --- Acúmulo do saldo (balance += op) ---

def test_r1_saldo_acumulado_so_fica_negativo_no_total():
    # Nenhum passo isolado é negativo, mas o acumulado chega a -1 no último passo
    assert below_zero([-1, -1]) is True


def test_r1_saldo_acumulado_nunca_negativo_com_mistura():
    assert below_zero([5, -3, -2, 4]) is False


def test_r1_saldo_acumulado_cai_abaixo_de_zero_e_depois_sobe():
    assert below_zero([2, -3, 4]) is True


# --- Entradas com valores grandes e negativos ---

def test_r1_valores_grandes_positivos_e_negativos():
    assert below_zero([1_000_000, -1_000_001]) is True
    assert below_zero([1_000_000, -1_000_000]) is False


# --- Tipo de retorno ---

def test_r1_retorno_e_booleano_true():
    assert isinstance(below_zero([-1]), bool)


def test_r1_retorno_e_booleano_false():
    assert isinstance(below_zero([1]), bool)


# --- Entradas inválidas ---
# O código atual não valida a entrada: com elementos não numéricos, a soma levanta TypeError.

def test_r1_elemento_nao_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        below_zero([1, "2"])


def test_r1_none_como_lista_levanta_type_error():
    with pytest.raises(TypeError):
        below_zero(None)
