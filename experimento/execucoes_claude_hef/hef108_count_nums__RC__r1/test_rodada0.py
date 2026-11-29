import pytest
from alvo import count_nums


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    assert count_nums([]) == 0


def test_r1_exemplo_com_negativo_e_onze():
    # -1 -> soma -1 (nao conta); 11 -> 1+1=2 (conta); -11 -> -1+1=0 (nao conta)
    assert count_nums([-1, 11, -11]) == 1


def test_r1_todos_positivos_de_um_digito():
    assert count_nums([1, 1, 2]) == 3


# ---------------------------------------------------------------------------
# R1 - Caminho da recursao/funcao auxiliar digits_sum: ramo n >= 0 (sem neg)
# ---------------------------------------------------------------------------

def test_r1_zero_nao_conta():
    # digits_sum(0) = 0, nao > 0
    assert count_nums([0]) == 0


def test_r1_zero_com_outros_positivos():
    assert count_nums([0, 1, 0, 5]) == 2


def test_r1_menor_numero_positivo_com_soma_um_conta():
    assert count_nums([1]) == 1


def test_r1_soma_exatamente_um_e_limite_inferior_positivo():
    # 10 -> soma 1 (limite: 1 > 0 conta)
    assert count_nums([10]) == 1


def test_r1_soma_exatamente_zero_com_positivo_nao_conta():
    # 10 -> ja testado; aqui 100 -> soma 1 conta; combinacao com 0 nao conta
    assert count_nums([0, 10, 100]) == 2


# ---------------------------------------------------------------------------
# R1 - Caminho negativo: n < 0 (ramo if n < 0)
# ---------------------------------------------------------------------------

def test_r1_negativo_de_um_digito_nao_conta():
    # -1 -> primeiro digito -1, soma -1, nao conta
    assert count_nums([-1]) == 0


def test_r1_negativo_de_um_digito_limite_menos_dois():
    # -2 -> soma -2, nao conta
    assert count_nums([-2]) == 0


def test_r1_negativo_com_primeiro_digito_negativo_e_soma_positiva():
    # -123 -> digitos -1, 2, 3 -> soma 4 > 0, conta
    assert count_nums([-123]) == 1


def test_r1_negativo_com_soma_exatamente_zero_nao_conta():
    # -11 -> digitos -1, 1 -> soma 0, nao conta (limite)
    assert count_nums([-11]) == 0


def test_r1_negativo_com_soma_um_conta():
    # -10 -> digitos -1, 0 -> soma -1, nao conta
    # -21 -> digitos -2, 1 -> soma -1, nao conta
    # -111 -> digitos -1, 1, 1 -> soma 1, conta (limite inferior positivo)
    assert count_nums([-111]) == 1


def test_r1_negativo_soma_negativa_nao_conta():
    # -20 -> digitos -2, 0 -> soma -2
    assert count_nums([-20]) == 0


def test_r1_negativo_com_zeros_no_meio():
    # -1001 -> digitos -1, 0, 0, 1 -> soma 0, nao conta
    assert count_nums([-1001]) == 0


def test_r1_negativo_com_zeros_e_soma_positiva():
    # -1002 -> digitos -1, 0, 0, 2 -> soma 1, conta
    assert count_nums([-1002]) == 1


def test_r1_negativo_com_digito_maior_no_primeiro_nao_conta():
    # -90 -> digitos -9, 0 -> soma -9
    assert count_nums([-90]) == 0


def test_r1_negativo_grande_positivo_conta():
    # -999 -> digitos -9, 9, 9 -> soma 9, conta
    assert count_nums([-999]) == 1


# ---------------------------------------------------------------------------
# R1 - Laco/list comprehension e filtro (x > 0)
# ---------------------------------------------------------------------------

def test_r1_lista_so_negativos_resultado_zero():
    assert count_nums([-1, -2, -3]) == 0


def test_r1_lista_mista_positivos_e_negativos():
    # 1 -> conta; -1 -> nao; 2 -> conta; -2 -> nao; 3 -> conta
    assert count_nums([1, -1, 2, -2, 3]) == 3


def test_r1_lista_com_repeticao_conta_cada_ocorrencia():
    assert count_nums([5, 5, 5]) == 3


def test_r1_lista_com_duplicados_negativos():
    assert count_nums([-111, -111]) == 2


def test_r1_elemento_unico_positivo_grande():
    # 999999 -> soma 54 > 0
    assert count_nums([999999]) == 1


def test_r1_ordem_nao_altera_contagem():
    a = count_nums([-123, 0, 7, -1, 11])
    b = count_nums([11, -1, 7, 0, -123])
    assert a == b == 3


# ---------------------------------------------------------------------------
# R1 - Entradas com numeros grandes e formatos incomuns
# ---------------------------------------------------------------------------

def test_r1_numero_grande_positivo_soma_grande():
    # 123456789 -> soma 45 > 0
    assert count_nums([123456789]) == 1


def test_r1_numero_grande_negativo_soma_positiva():
    # -123456789 -> digitos -1,2,...,9 -> soma 44 > 0
    assert count_nums([-123456789]) == 1


def test_r1_numero_grande_negativo_soma_negativa():
    # -900000000000 -> digito -9 e zeros -> soma -9
    assert count_nums([-900000000000]) == 0


def test_r1_zeros_multiplos_nao_contam():
    assert count_nums([0, 0, 0]) == 0


def test_r1_mistura_completa_contagem_esperada():
    # 0 nao; -1 nao; 11 sim; -11 nao; 1 sim; 2 sim; -123 sim
    assert count_nums([0, -1, 11, -11, 1, 2, -123]) == 4
