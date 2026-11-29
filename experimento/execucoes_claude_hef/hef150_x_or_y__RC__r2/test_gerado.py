import pytest
from alvo import x_or_y


# R1 — retorna x se n é primo, y caso contrário

# Exemplos da docstring
def test_r1_exemplo_primo_7_retorna_x():
    assert x_or_y(7, 34, 12) == 34


def test_r1_exemplo_composto_15_retorna_y():
    assert x_or_y(15, 8, 5) == 5


# Caminho: n == 1 -> retorna y
def test_r1_n_igual_a_1_retorna_y():
    assert x_or_y(1, 34, 12) == 12


# Caminho: laço não executa (range(2, n) vazio) -> else -> retorna x
def test_r1_n_igual_a_0_retorna_x():
    assert x_or_y(0, 34, 12) == 34


def test_r1_n_negativo_retorna_x():
    assert x_or_y(-7, 34, 12) == 34


def test_r1_n_igual_a_2_menor_primo_retorna_x():
    # range(2, 2) é vazio: primo menor, cai no else
    assert x_or_y(2, 34, 12) == 34


# Caminho: n % i == 0 -> retorna y
def test_r1_n_3_primo_retorna_x():
    # range(2, 3) = [2]; 3 % 2 != 0 -> else -> x
    assert x_or_y(3, 34, 12) == 34


def test_r1_n_4_menor_composto_par_retorna_y():
    # 4 % 2 == 0 -> y
    assert x_or_y(4, 34, 12) == 12


def test_r1_n_9_quadrado_de_primo_retorna_y():
    # 9 % 3 == 0 -> y
    assert x_or_y(9, 34, 12) == 12


def test_r1_n_composto_com_fator_primo_maior_retorna_y():
    # 25 % 5 == 0 -> y
    assert x_or_y(25, 34, 12) == 12


def test_r1_n_composto_par_grande_retorna_y():
    assert x_or_y(100, 34, 12) == 12


# Primos variados -> x
@pytest.mark.parametrize("n", [5, 11, 13, 17, 19, 23, 29, 31, 97, 101])
def test_r1_primos_retornam_x(n):
    assert x_or_y(n, 34, 12) == 34


# Compostos variados -> y
@pytest.mark.parametrize("n", [6, 8, 10, 12, 14, 15, 16, 21, 27, 49, 91])
def test_r1_compostos_retornam_y(n):
    assert x_or_y(n, 34, 12) == 12


# Valores de x e y são devolvidos sem alteração (identidade do objeto)
def test_r1_retorna_x_sem_alterar_valor():
    assert x_or_y(7, "abc", None) == "abc"


def test_r1_retorna_y_sem_alterar_valor():
    assert x_or_y(4, None, "abc") == "abc"


def test_r1_retorna_y_quando_n_igual_a_1_com_y_none():
    assert x_or_y(1, 34, None) is None


# Entradas inválidas / tipos não inteiros
def test_r1_n_float_primo_lanca_type_error():
    # range() não aceita float
    with pytest.raises(TypeError):
        x_or_y(7.0, 34, 12)


def test_r1_n_none_lanca_type_error():
    # None == 1 é False; range(2, None) lança TypeError
    with pytest.raises(TypeError):
        x_or_y(None, 34, 12)


def test_r1_n_string_lanca_type_error():
    with pytest.raises(TypeError):
        x_or_y("7", 34, 12)
