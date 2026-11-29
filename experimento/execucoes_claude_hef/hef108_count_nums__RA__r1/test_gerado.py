import pytest
from alvo import count_nums


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    assert count_nums([]) == 0


def test_r1_exemplo_com_negativo_de_dois_digitos():
    # -1 -> soma 1 (>0); 11 -> soma 2 (>0); -11 -> dígitos -1, 1 -> soma 0 (não >0)
    assert count_nums([-1, 11, -11]) == 1


def test_r1_exemplo_todos_positivos():
    assert count_nums([1, 1, 2]) == 3


# ---------------------------------------------------------------------------
# R1 — Regra de sinal: primeiro dígito de número negativo fica negativo
# ---------------------------------------------------------------------------

def test_r1_negativo_de_um_digito_soma_negativa_nao_conta():
    # -1 -> dígito assinado -1 -> soma -1 (não > 0)
    assert count_nums([-1]) == 0


def test_r1_negativo_123_soma_positiva_conta():
    # -123 -> -1 + 2 + 3 = 4 > 0
    assert count_nums([-123]) == 1


def test_r1_negativo_com_primeiro_digito_dominante_soma_negativa():
    # -912 -> -9 + 1 + 2 = -6 (não > 0)
    assert count_nums([-912]) == 0


def test_r1_negativo_soma_exatamente_zero_nao_conta():
    # -11 -> -1 + 1 = 0 (limite: não > 0)
    assert count_nums([-11]) == 0


def test_r1_negativo_soma_um_conta():
    # -2 -> -2 (não conta); -10 -> -1 + 0 = -1 (não conta)
    # -21 -> -2 + 1 = -1 (não conta); -111 -> -1+1+1 = 1 (conta)
    assert count_nums([-111]) == 1


# ---------------------------------------------------------------------------
# R1 — Limites de soma: > 0 (zero, um, negativo)
# ---------------------------------------------------------------------------

def test_r1_zero_soma_zero_nao_conta():
    assert count_nums([0]) == 0


def test_r1_um_soma_um_conta():
    assert count_nums([1]) == 1


def test_r1_soma_exatamente_zero_em_positivo_nao_conta():
    # Nenhum inteiro positivo tem soma de dígitos 0 exceto 0; testa o limite via lista mista
    assert count_nums([0, 0, 0]) == 0


# ---------------------------------------------------------------------------
# R1 — Caminho do if n < 0 (ramo negativo vs. não negativo)
# ---------------------------------------------------------------------------

def test_r1_ramo_nao_negativo_positivo_multidigito():
    # 999 -> 27 > 0
    assert count_nums([999]) == 1


def test_r1_ramo_negativo_limite_inferior_menos_um():
    # Limite: -1 é o menor negativo de um dígito
    assert count_nums([-1]) == 0


def test_r1_ramo_negativo_e_positivo_mesmo_modulo():
    # 12 -> 3 (conta); -12 -> -1 + 2 = 1 (conta)
    assert count_nums([12, -12]) == 2


def test_r1_ramo_negativo_e_positivo_modulo_soma_negativa():
    # 21 -> 3 (conta); -21 -> -2 + 1 = -1 (não conta)
    assert count_nums([21, -21]) == 1


# ---------------------------------------------------------------------------
# R1 — Laço de contagem: filtro sobre a lista
# ---------------------------------------------------------------------------

def test_r1_lista_so_com_negativos_que_nao_contam():
    assert count_nums([-1, -2, -3]) == 0


def test_r1_lista_mista_conta_apenas_somas_positivas():
    # 1 (sim), -1 (não), 0 (não), 5 (sim), -10 (não: -1+0=-1)
    assert count_nums([1, -1, 0, 5, -10]) == 2


def test_r1_lista_com_repeticoes_conta_cada_elemento():
    assert count_nums([7, 7, 7]) == 3


def test_r1_lista_grande_de_positivos():
    assert count_nums(list(range(1, 101))) == 100


# ---------------------------------------------------------------------------
# R1 — Caminho recursivo/auxiliar: conversão para string e soma de dígitos
# ---------------------------------------------------------------------------

def test_r1_soma_de_digitos_multiplos_zeros():
    # 1000 -> 1 > 0
    assert count_nums([1000]) == 1


def test_r1_negativo_com_zeros_internos():
    # -100 -> -1 + 0 + 0 = -1 (não conta)
    assert count_nums([-100]) == 0


def test_r1_negativo_com_zeros_e_primeiro_digito_positivo_soma():
    # -1000 -> -1 + 0 + 0 + 0 = -1 (não conta)
    assert count_nums([-1000]) == 0


def test_r1_grande_inteiro_positivo():
    # 987654321 -> 45 > 0
    assert count_nums([987654321]) == 1


def test_r1_grande_inteiro_negativo_soma_positiva():
    # -987654321 -> -9 + 8+7+6+5+4+3+2+1 = 7 > 0
    assert count_nums([-987654321]) == 1


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / tipos limite (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_tupla_funciona_como_iteravel():
    assert count_nums((1, -1, 11)) == 2


def test_r1_entrada_nao_iteravel_levanta_erro():
    with pytest.raises(TypeError):
        count_nums(5)


def test_r1_elemento_nao_inteiro_levanta_erro():
    # str(1.5) -> "1.5" -> int('.') falha
    with pytest.raises(ValueError):
        count_nums([1.5])
