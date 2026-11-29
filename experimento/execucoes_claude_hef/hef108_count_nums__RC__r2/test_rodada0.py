import pytest
from alvo import count_nums


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    assert count_nums([]) == 0


def test_r1_exemplo_com_negativo_e_onze():
    # -1 -> soma -1 (não > 0); 11 -> 2 (> 0); -11 -> -1 + 1 = 0 (não > 0)
    assert count_nums([-1, 11, -11]) == 1


def test_r1_todos_positivos_de_um_digito():
    assert count_nums([1, 1, 2]) == 3


# ---------------------------------------------------------------------------
# R1 — Caminhos de digits_sum: n >= 0 (ramo sem inversão de sinal)
# ---------------------------------------------------------------------------

def test_r1_zero_tem_soma_zero_e_nao_conta():
    # digits_sum(0) = 0 -> não > 0
    assert count_nums([0]) == 0


def test_r1_zero_nao_conta_mas_positivo_conta():
    assert count_nums([0, 1]) == 1


def test_r1_positivo_um_digito_limite_inferior_conta():
    # 1 é o menor inteiro positivo com soma > 0
    assert count_nums([1]) == 1


def test_r1_positivo_multidigito_soma_maior_que_zero():
    # 123 -> 1+2+3 = 6 > 0
    assert count_nums([123]) == 1


def test_r1_positivo_com_zeros_internos_conta():
    # 1001 -> 1+0+0+1 = 2 > 0
    assert count_nums([1001]) == 1


# ---------------------------------------------------------------------------
# R1 — Caminhos de digits_sum: n < 0 (ramo com inversão de sinal)
# ---------------------------------------------------------------------------

def test_r1_negativo_um_digito_nao_conta():
    # -1 -> primeiro dígito -1 -> soma -1
    assert count_nums([-1]) == 0


def test_r1_negativo_menos_dois_digitos_soma_positiva_conta():
    # -12 -> -1 + 2 = 1 > 0
    assert count_nums([-12]) == 1


def test_r1_negativo_soma_exatamente_zero_nao_conta():
    # -11 -> -1 + 1 = 0 (limite: não > 0)
    assert count_nums([-11]) == 0


def test_r1_negativo_soma_negativa_nao_conta():
    # -123 -> -1 + 2 + 3 = 4 > 0 (conta)
    # -19 -> -1 + 9 = 8 > 0 (conta)
    # -21 -> -2 + 1 = -1 (não conta)
    assert count_nums([-21]) == 0


def test_r1_negativo_multidigito_soma_positiva_conta():
    # -123 -> -1 + 2 + 3 = 4
    assert count_nums([-123]) == 1


def test_r1_negativo_primeiro_digito_zero_soma_do_resto():
    # -102 -> -1 + 0 + 2 = 1 > 0 (primeiro dígito é o 1 com sinal)
    assert count_nums([-102]) == 1


def test_r1_negativo_com_zero_como_primeiro_digito_nao_ocorre_mas_menos_zero():
    # -0 é 0 em Python; cai no ramo n >= 0 e soma 0
    assert count_nums([-0]) == 0


# ---------------------------------------------------------------------------
# R1 — Comparação "x > 0" no filter (limites)
# ---------------------------------------------------------------------------

def test_r1_filtro_soma_exatamente_um_conta():
    assert count_nums([1]) == 1


def test_r1_filtro_soma_exatamente_zero_nao_conta():
    assert count_nums([0, -11, -10]) == 0
    # -10 -> -1 + 0 = -1 (não conta); -11 -> 0 (não conta); 0 -> 0 (não conta)


def test_r1_filtro_soma_menos_um_nao_conta():
    assert count_nums([-2, -10]) == 0
    # -2 -> -2 ; -10 -> -1 + 0 = -1


# ---------------------------------------------------------------------------
# R1 — Laço de list comprehension / filter: mistura e agregação
# ---------------------------------------------------------------------------

def test_r1_lista_mista_conta_apenas_somas_positivas():
    # 1 (+), -1 (-), 11 (+), -11 (0), 123 (+), -123 (+)
    assert count_nums([1, -1, 11, -11, 123, -123]) == 4


def test_r1_lista_so_negativos_que_nao_contam():
    assert count_nums([-1, -2, -3]) == 0


def test_r1_lista_so_positivos_todos_contam():
    assert count_nums([5, 10, 100]) == 3


def test_r1_elementos_repetidos_sao_contados_individualmente():
    assert count_nums([7, 7, 7]) == 3


def test_r1_lista_com_um_elemento_negativo_que_conta():
    assert count_nums([-19]) == 1


# ---------------------------------------------------------------------------
# R1 — Entradas de tamanho/magnitude maiores (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_inteiro_grande_positivo():
    # 999999999 -> 9*9 = 81 > 0
    assert count_nums([999999999]) == 1


def test_r1_inteiro_grande_negativo_soma_positiva():
    # -999999999 -> -9 + 8*9 = 63 > 0
    assert count_nums([-999999999]) == 1


def test_r1_inteiro_grande_negativo_soma_nao_positiva():
    # -100000000 -> -1 + 0 = -1 (não conta)
    assert count_nums([-100000000]) == 0


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual observado)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_lista_none_levanta_typeerror():
    with pytest.raises(TypeError):
        count_nums(None)


def test_r1_elemento_float_levanta_valueerror():
    # str(1.5) inclui "." que não converte em int -> ValueError
    with pytest.raises(ValueError):
        count_nums([1.5])




def test_r1_elemento_none_levanta_typeerror():
    with pytest.raises(TypeError):
        count_nums([None])
