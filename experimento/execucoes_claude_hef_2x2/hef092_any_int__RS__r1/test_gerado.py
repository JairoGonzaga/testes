import pytest
from alvo import any_int


# ---------------------------------------------------------------------------
# R1 — Retorna True se um dos números é igual à soma dos outros dois
#      e todos são inteiros; False nos demais casos.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_5_2_7_true():
    assert any_int(5, 2, 7) is True


def test_r1_exemplo_docstring_3_2_2_false():
    assert any_int(3, 2, 2) is False


def test_r1_exemplo_docstring_3_neg2_1_true():
    assert any_int(3, -2, 1) is True


def test_r1_exemplo_docstring_float_false():
    assert any_int(3.6, -2.2, 2) is False


# Caminho: x + y == z (primeira condição do OR), todos int
def test_r1_x_mais_y_igual_z_true():
    assert any_int(1, 2, 3) is True


def test_r1_x_mais_y_igual_z_com_zeros_true():
    assert any_int(0, 0, 0) is True


def test_r1_x_mais_y_igual_z_negativos_true():
    assert any_int(-1, -2, -3) is True


# Caminho: x + z == y (segunda condição do OR)
def test_r1_x_mais_z_igual_y_true():
    assert any_int(1, 3, 2) is True


def test_r1_x_mais_z_igual_y_negativos_true():
    assert any_int(-2, 5, 3) is True


# Caminho: y + z == x (terceira condição do OR)
def test_r1_y_mais_z_igual_x_true():
    assert any_int(3, 1, 2) is True


def test_r1_y_mais_z_igual_x_negativos_true():
    assert any_int(-4, -1, -3) is True


# Caminho: nenhuma condição verdadeira, todos int -> False
def test_r1_inteiros_sem_relacao_soma_false():
    assert any_int(1, 2, 4) is False


def test_r1_inteiros_todos_iguais_false():
    assert any_int(3, 3, 3) is False


def test_r1_inteiros_todos_zero_exceto_um_false():
    assert any_int(0, 0, 1) is False


# Valores-limite das comparações de igualdade (lado "quase" verdadeiro)
def test_r1_limite_soma_uma_unidade_acima_false():
    assert any_int(1, 2, 4) is False


def test_r1_limite_soma_uma_unidade_abaixo_false():
    assert any_int(1, 2, 2) is False


def test_r1_limite_soma_exata_true():
    assert any_int(10, 5, 15) is True


# ---------------------------------------------------------------------------
# R1 — Entradas não inteiras: ramo "else" de isinstance -> False
# ---------------------------------------------------------------------------

def test_r1_x_float_inteiro_retorna_false():
    # 2.0 é float, mesmo sendo igual a 2 -> código exige int
    assert any_int(2.0, 3, 5) is False


def test_r1_y_float_retorna_false():
    assert any_int(1, 2.0, 3) is False


def test_r1_z_float_retorna_false():
    assert any_int(1, 2, 3.0) is False


def test_r1_x_float_nao_inteiro_retorna_false():
    assert any_int(3.6, -2.2, 2) is False


def test_r1_todos_float_retorna_false():
    assert any_int(1.0, 2.0, 3.0) is False


def test_r1_x_string_retorna_false():
    assert any_int("1", 2, 3) is False


def test_r1_y_string_retorna_false():
    assert any_int(1, "2", 3) is False


def test_r1_z_string_retorna_false():
    assert any_int(1, 2, "3") is False


def test_r1_x_none_retorna_false():
    assert any_int(None, 2, 3) is False


def test_r1_y_none_retorna_false():
    assert any_int(1, None, 3) is False


def test_r1_z_none_retorna_false():
    assert any_int(1, 2, None) is False


def test_r1_x_lista_retorna_false():
    assert any_int([1], 2, 3) is False


def test_r1_y_tupla_retorna_false():
    assert any_int(1, (2,), 3) is False


def test_r1_z_dict_retorna_false():
    assert any_int(1, 2, {3: 3}) is False


def test_r1_x_complexo_retorna_false():
    assert any_int(1 + 0j, 2, 3) is False


def test_r1_bool_true_retorna_false_em_posicao_x():
    # bool é subclasse de int, mas o código atual usa isinstance(x, int)
    # e portanto True é aceito como int; o comportamento atual é fixado aqui.
    assert any_int(True, 2, 3) is True


def test_r1_bool_false_como_zero_em_posicao_z():
    # False é int (0); 1 + 0 == 1 -> True
    assert any_int(1, 1, False) is True


def test_r1_bool_em_todas_posicoes_true():
    # True=1, True=1, True=1: nenhuma soma é igual (1+1=2 != 1) -> False
    assert any_int(True, True, True) is False


# ---------------------------------------------------------------------------
# Retorno sempre booleano
# ---------------------------------------------------------------------------

def test_r1_retorno_true_e_bool():
    assert type(any_int(1, 2, 3)) is bool


def test_r1_retorno_false_e_bool():
    assert type(any_int(1, 2, 4)) is bool


def test_r1_retorno_para_entrada_invalida_e_bool():
    assert type(any_int("a", "b", "c")) is bool
