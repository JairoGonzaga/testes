import pytest
from alvo import x_or_y


# R1 — Retorna x se n for primo, y caso contrário.

# --- Exemplos da docstring ---

def test_r1_exemplo_docstring_primo_retorna_x():
    # x_or_y(7, 34, 12) == 34
    assert x_or_y(7, 34, 12) == 34


def test_r1_exemplo_docstring_composto_retorna_y():
    # x_or_y(15, 8, 5) == 5
    assert x_or_y(15, 8, 5) == 5


# --- Caminho: n == 1 (ramo do if inicial) -> retorna y ---

def test_r1_n_igual_a_1_retorna_y():
    assert x_or_y(1, 34, 12) == 12


def test_r1_n_igual_a_1_com_x_e_y_iguais():
    assert x_or_y(1, 5, 5) == 5


# --- Caminho: n == 0 (não passa no if, range(2, 0) vazio -> else -> retorna x) ---

def test_r1_n_igual_a_0_retorna_x():
    assert x_or_y(0, 34, 12) == 34


# --- Caminho: n negativo (range vazio -> else -> retorna x) ---

def test_r1_n_negativo_retorna_x():
    assert x_or_y(-1, 34, 12) == 34


def test_r1_n_negativo_grande_retorna_x():
    assert x_or_y(-7, 34, 12) == 34


# --- Caminho: n == 2 (menor primo; range(2, 2) vazio -> retorna x) ---

def test_r1_n_igual_a_2_menor_primo_retorna_x():
    assert x_or_y(2, 34, 12) == 34


# --- Caminho: n == 3 (primo pequeno, range(2, 3) = [2], 3 % 2 != 0 -> retorna x) ---

def test_r1_n_igual_a_3_primo_retorna_x():
    assert x_or_y(3, 34, 12) == 34


# --- Caminho: n == 4 (menor composto > 2; divisível por 2 -> retorna y) ---

def test_r1_n_igual_a_4_menor_composto_retorna_y():
    assert x_or_y(4, 34, 12) == 12


# --- Primos e compostos variados (fronteiras do laço) ---

@pytest.mark.parametrize("n", [5, 7, 11, 13, 17, 19, 23, 29, 31, 97, 101])
def test_r1_primos_retornam_x(n):
    assert x_or_y(n, 34, 12) == 34


@pytest.mark.parametrize("n", [6, 8, 9, 10, 12, 15, 16, 20, 25, 49, 100])
def test_r1_compostos_retornam_y(n):
    assert x_or_y(n, 34, 12) == 12


# --- Quadrados de primos: divisor encontrado no meio do laço ---

@pytest.mark.parametrize("n", [9, 25, 49, 121])
def test_r1_quadrado_de_primo_retorna_y(n):
    assert x_or_y(n, 34, 12) == 12


# --- Composto cujo menor divisor é o próprio n//2 / limite superior do range ---

def test_r1_composto_com_divisor_no_fim_do_range_retorna_y():
    # 2 * 47 = 94: divisor 2 é encontrado logo no início; testa limite par.
    assert x_or_y(94, 34, 12) == 12


def test_r1_primo_grande_sem_divisor_retorna_x():
    # 7919 é primo (1000º primo): percorre todo o laço sem achar divisor.
    assert x_or_y(7919, 34, 12) == 34


# --- Valores de x e y: a função devolve exatamente o objeto recebido ---

@pytest.mark.parametrize("x, y", [
    (0, 0),
    (-1, 1),
    (3.5, 2.5),
    ("sim", "não"),
    (None, None),
    ([1, 2], [3]),
])
def test_r1_retorna_x_ou_y_sem_transformar_valor(x, y):
    assert x_or_y(7, x, y) is x
    assert x_or_y(8, x, y) is y


def test_r1_x_e_y_iguais_primo_e_composto():
    assert x_or_y(7, 42, 42) == 42
    assert x_or_y(8, 42, 42) == 42


# --- Entradas inválidas / não inteiras (comportamento atual) ---

def test_r1_n_float_primo_levanta_type_error():
    # range() não aceita float: o código atual levanta TypeError.
    with pytest.raises(TypeError):
        x_or_y(7.0, 34, 12)


def test_r1_n_none_levanta_type_error():
    # None == 1 é False; range(2, None) levanta TypeError.
    with pytest.raises(TypeError):
        x_or_y(None, 34, 12)


def test_r1_n_string_levanta_type_error():
    with pytest.raises(TypeError):
        x_or_y("7", 34, 12)
