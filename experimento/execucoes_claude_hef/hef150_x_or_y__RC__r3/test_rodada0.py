import pytest
from alvo import x_or_y


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_primo_retorna_x():
    # x_or_y(7, 34, 12) == 34 (7 é primo)
    assert x_or_y(7, 34, 12) == 34


def test_r1_exemplo_composto_retorna_y():
    # x_or_y(15, 8, 5) == 5 (15 é composto)
    assert x_or_y(15, 8, 5) == 5


# ---------------------------------------------------------------------------
# R1 - Caminho `if n == 1` (n igual a 1 -> retorna y)
# ---------------------------------------------------------------------------

def test_r1_n_igual_a_1_retorna_y_mesmo_com_x_diferente():
    assert x_or_y(1, 34, 12) == 12


def test_r1_n_igual_a_1_com_x_e_y_iguais():
    assert x_or_y(1, 7, 7) == 7


def test_r1_n_igual_a_2_nao_cai_no_ramo_de_1():
    # Lado de fronteira logo acima de 1: 2 é primo -> x
    assert x_or_y(2, 34, 12) == 34


def test_r1_n_igual_a_0_nao_cai_no_ramo_de_1():
    # range(2, 0) é vazio -> else -> x
    assert x_or_y(0, 34, 12) == 34


def test_r1_n_negativo_nao_cai_no_ramo_de_1():
    # range(2, -5) é vazio -> else -> x
    assert x_or_y(-5, 34, 12) == 34


# ---------------------------------------------------------------------------
# R1 - Laço `for i in range(2, n)` e `if n % i == 0` (divisor encontrado -> y)
# ---------------------------------------------------------------------------

def test_r1_laco_vazio_para_n_2_retorna_x():
    # range(2, 2) vazio -> else -> x (menor primo)
    assert x_or_y(2, 'x', 'y') == 'x'


def test_r1_n_3_primo_retorna_x():
    # range(2, 3) = [2]; 3 % 2 != 0 -> else -> x
    assert x_or_y(3, 'x', 'y') == 'x'


def test_r1_n_4_composto_menor_quadrado_retorna_y():
    # range(2, 4) = [2, 3]; 4 % 2 == 0 -> y
    assert x_or_y(4, 'x', 'y') == 'y'


def test_r1_divisor_no_limite_inferior_retorna_y():
    # 6 % 2 == 0 -> primeiro elemento do range já divide
    assert x_or_y(6, 'x', 'y') == 'y'


def test_r1_divisor_no_meio_do_laco_retorna_y():
    # 25 % 5 == 0; range(2, 25) passa por 2,3,4 antes
    assert x_or_y(25, 'x', 'y') == 'y'


def test_r1_divisor_no_ultimo_elemento_do_laco_retorna_y():
    # 49 = 7*7; range(2, 49) termina em 48, 7 é encontrado antes do fim
    assert x_or_y(49, 'x', 'y') == 'y'


def test_r1_quadrado_de_primo_grande_retorna_y():
    # 97 é primo, 97*97 composto
    assert x_or_y(97 * 97, 'x', 'y') == 'y'


def test_r1_n_composto_com_divisor_so_no_fim_retorna_y():
    # n = 2*p com p primo grande; divisor 2 é encontrado de imediato
    assert x_or_y(2 * 101, 'x', 'y') == 'y'


def test_r1_primo_grande_retorna_x():
    assert x_or_y(101, 'x', 'y') == 'x'


def test_r1_primo_11_retorna_x():
    assert x_or_y(11, 'x', 'y') == 'x'


def test_r1_primo_13_retorna_x():
    assert x_or_y(13, 'x', 'y') == 'x'


# ---------------------------------------------------------------------------
# R1 - Retornos preservam o objeto x/y (não são transformados)
# ---------------------------------------------------------------------------

def test_r1_retorna_x_sem_alteracao_de_tipo():
    obj = {"k": [1, 2]}
    assert x_or_y(7, obj, 12) is obj


def test_r1_retorna_y_sem_alteracao_de_tipo():
    obj = ["a", "b"]
    assert x_or_y(15, 8, obj) is obj


def test_r1_x_e_y_none_retornam_none_para_primo():
    assert x_or_y(7, None, None) is None


def test_r1_x_e_y_none_retornam_none_para_composto():
    assert x_or_y(15, None, None) is None


def test_r1_x_zero_e_y_nao_sao_confundidos_com_falsy():
    assert x_or_y(7, 0, 99) == 0
    assert x_or_y(15, 99, 0) == 0


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / não inteiras (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_n_float_inteiro_equivalente_a_primo():
    # 7.0 == 7 -> comparação passa; range(2, 7.0) lança TypeError
    with pytest.raises(TypeError):
        x_or_y(7.0, 34, 12)


def test_r1_n_float_fracionario_lanca_type_error():
    with pytest.raises(TypeError):
        x_or_y(7.5, 34, 12)


def test_r1_n_none_lanca_type_error():
    # None == 1 é False; range(2, None) lança TypeError
    with pytest.raises(TypeError):
        x_or_y(None, 34, 12)


def test_r1_n_string_lanca_type_error():
    with pytest.raises(TypeError):
        x_or_y("7", 34, 12)
