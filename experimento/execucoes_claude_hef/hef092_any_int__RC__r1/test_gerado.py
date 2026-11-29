import pytest
from alvo import any_int


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_5_2_7_true():
    assert any_int(5, 2, 7) is True


def test_r1_exemplo_3_2_2_false():
    assert any_int(3, 2, 2) is False


def test_r1_exemplo_3_neg2_1_true():
    assert any_int(3, -2, 1) is True


def test_r1_exemplo_3_6_neg2_2_false():
    assert any_int(3.6, -2.2, 2) is False


# ---------------------------------------------------------------------------
# R1 - Caminho: x + y == z (primeira condição do if composto)
# ---------------------------------------------------------------------------

def test_r1_soma_x_y_igual_z_true():
    assert any_int(2, 3, 5) is True


def test_r1_soma_x_y_igual_z_com_zero_true():
    assert any_int(0, 4, 4) is True


def test_r1_soma_x_y_diferente_de_z_false():
    assert any_int(2, 3, 6) is False


def test_r1_soma_x_y_menos_um_de_z_false():
    # limite: diferença de 1 em relação à igualdade
    assert any_int(2, 3, 4) is False


def test_r1_soma_x_y_mais_um_de_z_false():
    assert any_int(2, 3, 6) is False


# ---------------------------------------------------------------------------
# R1 - Caminho: x + z == y (segunda condição do if composto)
# ---------------------------------------------------------------------------

def test_r1_soma_x_z_igual_y_true():
    assert any_int(2, 5, 3) is True


def test_r1_soma_x_z_igual_y_com_zero_true():
    assert any_int(4, 4, 0) is True


def test_r1_soma_x_z_diferente_de_y_false():
    assert any_int(2, 6, 3) is False


def test_r1_soma_x_z_menos_um_de_y_false():
    assert any_int(2, 4, 3) is False


def test_r1_soma_x_z_mais_um_de_y_false():
    assert any_int(2, 6, 3) is False


# ---------------------------------------------------------------------------
# R1 - Caminho: y + z == x (terceira condição do if composto)
# ---------------------------------------------------------------------------

def test_r1_soma_y_z_igual_x_true():
    assert any_int(5, 2, 3) is True


def test_r1_soma_y_z_igual_x_com_zero_true():
    assert any_int(4, 0, 4) is True


def test_r1_soma_y_z_diferente_de_x_false():
    assert any_int(6, 2, 3) is False


def test_r1_soma_y_z_menos_um_de_x_false():
    assert any_int(4, 2, 3) is False


def test_r1_soma_y_z_mais_um_de_x_false():
    assert any_int(6, 2, 3) is False


# ---------------------------------------------------------------------------
# R1 - Caminho: nenhuma condição satisfeita (retorno False do bloco int)
# ---------------------------------------------------------------------------

def test_r1_nenhuma_relacao_soma_false():
    assert any_int(1, 2, 4) is False


def test_r1_todos_zeros_true():
    # 0 + 0 == 0 satisfaz as três igualdades
    assert any_int(0, 0, 0) is True


def test_r1_negativos_sem_relacao_false():
    assert any_int(-1, -2, -4) is False


# ---------------------------------------------------------------------------
# R1 - Entradas com números negativos que satisfazem a relação
# ---------------------------------------------------------------------------

def test_r1_negativo_satisfaz_relacao_true():
    assert any_int(-3, -2, -5) is True


def test_r1_misto_positivo_negativo_true():
    assert any_int(-1, 3, 2) is True


# ---------------------------------------------------------------------------
# R1 - Entradas não inteiras (ramo externo: retorno False)
# ---------------------------------------------------------------------------

def test_r1_float_inteiro_valor_true_mas_tipo_float_false():
    # 2.0 + 3.0 == 5.0 mas o tipo é float, não int
    assert any_int(2.0, 3.0, 5.0) is False


def test_r1_float_em_x_false():
    assert any_int(2.5, 1, 3.5) is False


def test_r1_float_em_y_false():
    assert any_int(2, 1.5, 3.5) is False


def test_r1_float_em_z_false():
    assert any_int(2, 3, 5.0) is False


def test_r1_string_em_entrada_false():
    assert any_int("2", 3, 5) is False


def test_r1_none_em_entrada_false():
    assert any_int(None, 3, 5) is False


def test_r1_lista_em_entrada_false():
    assert any_int([2], 3, 5) is False


def test_r1_bool_true_e_int_relacao_retorna_resultado_do_int():
    # bool é subclasse de int em Python; True == 1
    # any_int(True, 1, 2): isinstance(True, int) é True, 1+1==2 -> True
    assert any_int(True, 1, 2) is True


def test_r1_bool_false_e_int_relacao_retorna_resultado_do_int():
    # False == 0; any_int(False, 0, 0): 0+0==0 -> True
    assert any_int(False, 0, 0) is True


def test_r1_bool_sem_relacao_false():
    assert any_int(True, True, True) is False


def test_r1_complexo_false():
    assert any_int(1 + 0j, 0j, 1) is False


def test_r1_tudo_none_false():
    assert any_int(None, None, None) is False


def test_r1_argumentos_faltando_levanta_typeerror():
    with pytest.raises(TypeError):
        any_int(1, 2)
