import pytest
from alvo import count_nums


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (casos canônicos)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    assert count_nums([]) == 0


def test_r1_exemplo_negativo_com_dezenas():
    # -1 -> soma -1 (não conta); 11 -> soma 2 (conta); -11 -> soma -1+1=0 (não conta)
    assert count_nums([-1, 11, -11]) == 1


def test_r1_todos_positivos():
    assert count_nums([1, 1, 2]) == 3


# ---------------------------------------------------------------------------
# R1 — Caminho `if n < 0` (ramo negativo de digits_sum)
# ---------------------------------------------------------------------------

def test_r1_negativo_de_um_digito_soma_negativa_nao_conta():
    # digits_sum(-1): n=[1], n[0]=-1, soma=-1 -> não > 0
    assert count_nums([-1]) == 0


def test_r1_negativo_soma_positiva_conta():
    # -123 -> dígitos [-1, 2, 3] -> soma 4 > 0
    assert count_nums([-123]) == 1


def test_r1_negativo_soma_exatamente_zero_nao_conta():
    # -11 -> [-1, 1] -> soma 0 (limite: não é > 0)
    assert count_nums([-11]) == 0


def test_r1_negativo_soma_um_conta():
    # -10 -> [-1, 0] -> soma -1 (não conta); -12 -> [-1, 2] -> soma 1 (conta)
    assert count_nums([-12]) == 1


def test_r1_negativo_soma_menos_um_nao_conta():
    # -10 -> [-1, 0] -> soma -1
    assert count_nums([-10]) == 0


# ---------------------------------------------------------------------------
# R1 — Caminho sem negativo (n >= 0, ramo else implícito do if)
# ---------------------------------------------------------------------------

def test_r1_zero_nao_conta():
    # digits_sum(0): [0], soma 0 -> não > 0
    assert count_nums([0]) == 0


def test_r1_positivo_um_digito_conta():
    assert count_nums([1]) == 1


def test_r1_positivo_soma_zero_impossivel_mas_limite_um_conta():
    # Menor soma positiva possível para um inteiro não negativo com dígitos: 1
    assert count_nums([10]) == 1


def test_r1_positivo_multiplos_digitos():
    # 99 -> 18 ; 100 -> 1 ; ambos > 0
    assert count_nums([99, 100]) == 2


# ---------------------------------------------------------------------------
# R1 — Laço/filtro: contagem de elementos com soma > 0
# ---------------------------------------------------------------------------

def test_r1_mistura_conta_apenas_somas_positivas():
    # [-1, 11, -11, 0, 5, -123]
    # -1 -> -1 (não); 11 -> 2 (sim); -11 -> 0 (não); 0 -> 0 (não);
    # 5 -> 5 (sim); -123 -> 4 (sim)
    assert count_nums([-1, 11, -11, 0, 5, -123]) == 3


def test_r1_todos_negativos_com_soma_nao_positiva():
    assert count_nums([-1, -2, -10, -11]) == 0


def test_r1_todos_negativos_com_soma_positiva():
    assert count_nums([-12, -123, -19]) == 3


def test_r1_preserva_contagem_com_repeticao():
    assert count_nums([5, 5, 5]) == 3


def test_r1_lista_com_um_elemento_que_nao_conta():
    assert count_nums([0]) == 0


# ---------------------------------------------------------------------------
# R1 — Valores-limite de magnitude
# ---------------------------------------------------------------------------

def test_r1_inteiro_grande_positivo():
    # 9999999999 -> 90 > 0
    assert count_nums([9999999999]) == 1


def test_r1_inteiro_grande_negativo_soma_positiva():
    # -9999999999 -> [-9, 9,...,9] -> -9 + 9*9 = 72 > 0
    assert count_nums([-9999999999]) == 1


def test_r1_inteiro_grande_negativo_soma_nao_positiva():
    # -1000000000 -> [-1, 0,...,0] -> -1 (não conta)
    assert count_nums([-1000000000]) == 0


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_iteravel_lanca_typeerror():
    with pytest.raises(TypeError):
        count_nums(None)


def test_r1_elemento_nao_inteiro_lanca_erro():
    # float: str(1.5) -> '1.5' -> int('.') falha com ValueError
    with pytest.raises(ValueError):
        count_nums([1.5])




def test_r1_elemento_none_lanca_typeerror():
    # None < 0 -> TypeError na comparação
    with pytest.raises(TypeError):
        count_nums([None])
