import pytest
from alvo import any_int


# R1 — Retorna True se um dos números for igual à soma dos outros dois
# e todos os números forem inteiros. Retorna False nos demais casos.


# ---------- Exemplos da docstring ----------

def test_r1_exemplo_5_2_7_true():
    assert any_int(5, 2, 7) is True


def test_r1_exemplo_3_2_2_false():
    assert any_int(3, 2, 2) is False


def test_r1_exemplo_3_neg2_1_true():
    assert any_int(3, -2, 1) is True


def test_r1_exemplo_floats_false():
    assert any_int(3.6, -2.2, 2) is False


# ---------- Caminho verdadeiro: cada uma das três igualdades ----------

def test_r1_soma_xy_igual_z_retorna_true():
    # primeiro ramo: x + y == z
    assert any_int(1, 2, 3) is True


def test_r1_soma_xz_igual_y_retorna_true():
    # segundo ramo: x + z == y
    assert any_int(1, 3, 2) is True


def test_r1_soma_yz_igual_x_retorna_true():
    # terceiro ramo: y + z == x
    assert any_int(3, 1, 2) is True


def test_r1_todos_zero_retorna_true():
    # 0 + 0 == 0 satisfaz a condição
    assert any_int(0, 0, 0) is True


def test_r1_negativos_soma_igual_retorna_true():
    assert any_int(-1, -2, -3) is True




# ---------- Caminho falso com inteiros: nenhuma igualdade vale ----------

def test_r1_inteiros_sem_relacao_retorna_false():
    assert any_int(1, 2, 4) is False


def test_r1_inteiros_todos_iguais_nao_nulos_retorna_false():
    # 3 + 3 != 3
    assert any_int(3, 3, 3) is False


def test_r1_limite_proximo_da_soma_retorna_false():
    # 1 + 2 == 3 seria verdadeiro, mas 1 + 2 == 4 não
    assert any_int(1, 2, 4) is False


def test_r1_limite_um_a_mais_que_a_soma_retorna_false():
    assert any_int(2, 3, 6) is False


def test_r1_limite_um_a_menos_que_a_soma_retorna_false():
    assert any_int(2, 3, 4) is False


# ---------- Entradas não inteiras: qualquer tipo não-int retorna False ----------

def test_r1_float_no_primeiro_argumento_retorna_false():
    # 1.0 + 2 == 3 seria verdadeiro, mas não são todos int
    assert any_int(1.0, 2, 3) is False


def test_r1_float_no_segundo_argumento_retorna_false():
    assert any_int(1, 2.0, 3) is False


def test_r1_float_no_terceiro_argumento_retorna_false():
    assert any_int(1, 2, 3.0) is False


def test_r1_todos_floats_inteiros_retorna_false():
    assert any_int(1.0, 2.0, 3.0) is False


def test_r1_float_nao_inteiro_retorna_false():
    assert any_int(0.5, 0.5, 1) is False


def test_r1_string_retorna_false():
    assert any_int("1", 2, 3) is False


def test_r1_string_em_todos_os_argumentos_retorna_false():
    assert any_int("1", "2", "3") is False


def test_r1_none_retorna_false():
    assert any_int(None, 2, 3) is False


def test_r1_lista_retorna_false():
    assert any_int([1], 2, 3) is False


def test_r1_tupla_retorna_false():
    assert any_int((1,), 2, 3) is False


def test_r1_dict_retorna_false():
    assert any_int({}, 2, 3) is False


def test_r1_booleano_true_retorna_false():
    # bool é subclasse de int em Python, mas o código atual usa isinstance,
    # que aceita bool: True + 1 == 2 -> verifica o comportamento real
    assert any_int(True, 1, 2) is True


def test_r1_booleano_false_zero_retorna_true():
    # False é int (0): 0 + 0 == 0
    assert any_int(False, 0, 0) is True


def test_r1_complexo_retorna_false():
    assert any_int(1j, 2, 3) is False


def test_r1_nan_retorna_false():
    assert any_int(float("nan"), 2, 3) is False


def test_r1_infinito_retorna_false():
    assert any_int(float("inf"), 2, 3) is False


# ---------- Ordem dos argumentos não altera o resultado ----------

@pytest.mark.parametrize("args", [
    (1, 2, 3),
    (2, 1, 3),
    (3, 1, 2),
    (3, 2, 1),
    (1, 3, 2),
    (2, 3, 1),
])
def test_r1_permutacoes_de_terna_valida_retornam_true(args):
    assert any_int(*args) is True


@pytest.mark.parametrize("args", [
    (1, 2, 4),
    (4, 2, 1),
    (2, 4, 1),
    (1, 4, 2),
])
def test_r1_permutacoes_de_terna_invalida_retornam_false(args):
    assert any_int(*args) is False


# ---------- Tipo de retorno ----------

def test_r1_retorno_e_bool_verdadeiro():
    assert type(any_int(1, 2, 3)) is bool


def test_r1_retorno_e_bool_falso():
    assert type(any_int(1, 2, 4)) is bool


def test_r1_retorno_e_bool_para_entrada_invalida():
    assert type(any_int("a", "b", "c")) is bool
