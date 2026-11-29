import pytest
from alvo import x_or_y


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_primo_7_retorna_x():
    assert x_or_y(7, 34, 12) == 34


def test_r1_exemplo_composto_15_retorna_y():
    assert x_or_y(15, 8, 5) == 5


# ---------------------------------------------------------------------------
# R1 — Caminho `if n == 1` (lado verdadeiro e lado falso da comparação)
# ---------------------------------------------------------------------------

def test_r1_n_igual_a_1_retorna_y():
    # n == 1 é tratado como não primo: retorna y
    assert x_or_y(1, 34, 12) == 12


def test_r1_n_diferente_de_1_nao_retorna_y_direto():
    # Valor logo acima do limite: não cai no ramo n == 1
    assert x_or_y(2, 34, 12) == 34


def test_r1_n_igual_a_zero_nao_cai_no_ramo_1():
    # Lado falso da comparação com n == 0: laço range(2, 0) é vazio -> retorna x
    assert x_or_y(0, 34, 12) == 34


def test_r1_n_negativo_nao_cai_no_ramo_1():
    # Lado falso com n negativo: range(2, -3) é vazio -> retorna x
    assert x_or_y(-3, 34, 12) == 34


# ---------------------------------------------------------------------------
# R1 — Laço `for i in range(2, n)` e condição `n % i == 0`
# ---------------------------------------------------------------------------

def test_r1_laco_vazio_quando_n_igual_a_2_retorna_x():
    # range(2, 2) é vazio: o laço não executa, else retorna x
    assert x_or_y(2, 34, 12) == 34


def test_r1_laco_com_um_elemento_n_igual_a_3_primo_retorna_x():
    # range(2, 3) = [2]; 3 % 2 != 0 -> else retorna x
    assert x_or_y(3, 34, 12) == 34


def test_r1_divisor_no_primeiro_passo_retorna_y():
    # 4 % 2 == 0 no primeiro passo do laço -> retorna y
    assert x_or_y(4, 34, 12) == 12


def test_r1_divisor_no_ultimo_passo_retorna_y():
    # n = 9: range(2, 9) passa por 2..8; divisor 3 é encontrado antes do fim
    assert x_or_y(9, 34, 12) == 12


def test_r1_quadrado_de_primo_retorna_y():
    # 25 = 5 * 5: divisor 5 é encontrado no laço
    assert x_or_y(25, 34, 12) == 12


def test_r1_primo_grande_retorna_x():
    # 97 é primo: nenhum i em range(2, 97) divide 97 -> retorna x
    assert x_or_y(97, 34, 12) == 34


def test_r1_composto_grande_retorna_y():
    # 91 = 7 * 13: divisor encontrado -> retorna y
    assert x_or_y(91, 34, 12) == 12


def test_r1_limite_menor_primo_2_retorna_x():
    # Menor primo: laço vazio -> else -> x
    assert x_or_y(2, 0, 99) == 0


def test_r1_limite_menor_composto_4_retorna_y():
    # Menor composto positivo com divisor 2 -> y
    assert x_or_y(4, 0, 99) == 99


# ---------------------------------------------------------------------------
# R1 — Entradas de tipos/valores variados nos ramos de retorno
# ---------------------------------------------------------------------------

def test_r1_retorna_x_sem_alterar_tipo_do_valor():
    assert x_or_y(7, "sim", "não") == "sim"


def test_r1_retorna_y_sem_alterar_tipo_do_valor():
    assert x_or_y(15, "sim", "não") == "não"


def test_r1_retorna_none_quando_x_e_none_e_primo():
    assert x_or_y(7, None, 5) is None


def test_r1_retorna_none_quando_y_e_none_e_composto():
    assert x_or_y(15, 8, None) is None


def test_r1_x_e_y_iguais_retorna_mesmo_valor_para_primo():
    assert x_or_y(7, 42, 42) == 42


def test_r1_x_e_y_iguais_retorna_mesmo_valor_para_composto():
    assert x_or_y(15, 42, 42) == 42


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / não tratadas explicitamente pelo código
# ---------------------------------------------------------------------------

def test_r1_n_float_com_tipo_nao_inteiro_levanta_erro():
    # range(2, 7.0) lança TypeError: comportamento atual para float
    with pytest.raises(TypeError):
        x_or_y(7.0, 34, 12)


def test_r1_n_none_levanta_erro():
    # None == 1 é False; range(2, None) lança TypeError
    with pytest.raises(TypeError):
        x_or_y(None, 34, 12)


def test_r1_n_string_levanta_erro():
    # "7" == 1 é False; range(2, "7") lança TypeError
    with pytest.raises(TypeError):
        x_or_y("7", 34, 12)
