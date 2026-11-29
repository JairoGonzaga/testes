import pytest
from alvo import is_equal_to_sum_even


# R1 - Retorna True somente se n for par E n >= 8 (soma de 4 pares positivos)

# Exemplos da docstring
def test_r1_exemplo_4_retorna_false():
    assert is_equal_to_sum_even(4) is False


def test_r1_exemplo_6_retorna_false():
    assert is_equal_to_sum_even(6) is False


def test_r1_exemplo_8_retorna_true():
    assert is_equal_to_sum_even(8) is True


# Caminho: n par e n >= 8 -> True (ambas as condições verdadeiras)
@pytest.mark.parametrize("n", [8, 10, 12, 20, 100, 1000])
def test_r1_par_e_maior_ou_igual_a_8_retorna_true(n):
    assert is_equal_to_sum_even(n) is True


# Caminho: n par mas n < 8 -> False (falha em n >= 8)
@pytest.mark.parametrize("n", [0, 2, 4, 6])
def test_r1_par_menor_que_8_retorna_false(n):
    assert is_equal_to_sum_even(n) is False


# Caminho: n ímpar e n >= 8 -> False (falha em n % 2 == 0)
@pytest.mark.parametrize("n", [9, 11, 13, 21, 101])
def test_r1_impar_maior_ou_igual_a_8_retorna_false(n):
    assert is_equal_to_sum_even(n) is False


# Caminho: n ímpar e n < 8 -> False (falha em ambas)
@pytest.mark.parametrize("n", [-3, -1, 1, 3, 5, 7])
def test_r1_impar_menor_que_8_retorna_false(n):
    assert is_equal_to_sum_even(n) is False


# Valores-limite do lado da comparação n >= 8
def test_r1_limite_inferior_7_impar_retorna_false():
    assert is_equal_to_sum_even(7) is False


def test_r1_limite_8_par_retorna_true():
    assert is_equal_to_sum_even(8) is True


def test_r1_limite_9_impar_retorna_false():
    assert is_equal_to_sum_even(9) is False


def test_r1_limite_10_par_retorna_true():
    assert is_equal_to_sum_even(10) is True


# Valores-limite do lado da paridade (n % 2 == 0)
def test_r1_limite_paridade_par_no_limite_retorna_true():
    assert is_equal_to_sum_even(8) is True


def test_r1_limite_paridade_impar_no_limite_retorna_false():
    assert is_equal_to_sum_even(9) is False


# Entradas negativas e zero (tratadas pelo código atual via n >= 8)
@pytest.mark.parametrize("n", [-10, -2, 0])
def test_r1_negativos_e_zero_retornam_false(n):
    assert is_equal_to_sum_even(n) is False


# Entradas não inteiras: float par/ímpar e comportamento do módulo
def test_r1_float_par_maior_ou_igual_a_8_retorna_true():
    assert is_equal_to_sum_even(10.0) is True


def test_r1_float_ímpar_retorna_false():
    assert is_equal_to_sum_even(9.0) is False


def test_r1_float_nao_inteiro_retorna_false():
    # 8.5 % 2 == 0.5, portanto a primeira condição é falsa
    assert is_equal_to_sum_even(8.5) is False


# Entradas inválidas: o código não valida tipo, então tipos não numéricos levantam erro
def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        is_equal_to_sum_even(None)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        is_equal_to_sum_even("8")
