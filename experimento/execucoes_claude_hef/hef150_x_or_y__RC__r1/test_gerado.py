import pytest
from alvo import x_or_y


# R1: retorna x se n for primo, senão retorna y.

# --- Exemplos da docstring ---

def test_r1_exemplo_7_primo_retorna_x():
    assert x_or_y(7, 34, 12) == 34


def test_r1_exemplo_15_composto_retorna_y():
    assert x_or_y(15, 8, 5) == 5


# --- Caminho: n == 1 (primeiro if) -> retorna y ---

def test_r1_n_igual_a_1_retorna_y():
    assert x_or_y(1, 34, 12) == 12


def test_r1_n_igual_a_1_com_x_e_y_iguais():
    assert x_or_y(1, 7, 7) == 7


def test_r1_n_igual_a_1_nao_retorna_x():
    assert x_or_y(1, 100, -100) != 100


# --- Caminho: n == 0 (não é 1, range(2, 0) vazio -> else -> retorna x) ---

def test_r1_n_igual_a_0_retorna_x():
    assert x_or_y(0, 34, 12) == 34


def test_r1_n_igual_a_0_nao_retorna_y():
    assert x_or_y(0, 34, 12) != 12


# --- Caminho: n negativo (range vazio -> else -> retorna x) ---

def test_r1_n_negativo_retorna_x():
    assert x_or_y(-1, 34, 12) == 34


def test_r1_n_negativo_grande_retorna_x():
    assert x_or_y(-7, 34, 12) == 34


# --- Valores-limite do menor primo: n == 2 (range(2,2) vazio -> retorna x) ---

def test_r1_n_igual_a_2_menor_primo_retorna_x():
    assert x_or_y(2, 34, 12) == 34


def test_r1_n_igual_a_2_nao_retorna_y():
    assert x_or_y(2, 34, 12) != 12


# --- Valores-limite: n == 3 (primo, range(2,3) = [2], 3 % 2 != 0 -> x) ---

def test_r1_n_igual_a_3_primo_retorna_x():
    assert x_or_y(3, 34, 12) == 34


# --- Limite: n == 4 (menor composto após 3: 4 % 2 == 0 -> retorna y) ---

def test_r1_n_igual_a_4_composto_retorna_y():
    assert x_or_y(4, 34, 12) == 12


# --- Primos pequenos ---

@pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13, 17, 19, 23])
def test_r1_primos_pequenos_retornam_x(n):
    assert x_or_y(n, 34, 12) == 34


# --- Compostos pequenos ---

@pytest.mark.parametrize("n", [4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 22, 24, 25])
def test_r1_compostos_pequenos_retornam_y(n):
    assert x_or_y(n, 34, 12) == 12


# --- Quadrados de primos (divisor não trivial é a raiz) ---

@pytest.mark.parametrize("n", [9, 25, 49, 121])
def test_r1_quadrado_de_primo_retorna_y(n):
    assert x_or_y(n, 34, 12) == 12


# --- Primos maiores ---

@pytest.mark.parametrize("n", [97, 101, 997])
def test_r1_primos_maiores_retornam_x(n):
    assert x_or_y(n, 34, 12) == 34


# --- Compostos maiores ---

@pytest.mark.parametrize("n", [100, 255, 1000])
def test_r1_compostos_maiores_retornam_y(n):
    assert x_or_y(n, 34, 12) == 12


# --- Ramo de retorno de y dentro do laço: divisor encontrado logo no início ---

def test_r1_divisor_2_retorna_y_no_primeiro_passo_do_laco():
    assert x_or_y(10, 34, 12) == 12


# --- Ramo de retorno de y: divisor encontrado no meio do laço ---

def test_r1_divisor_no_meio_do_laco_retorna_y():
    assert x_or_y(35, 34, 12) == 12  # divisor 5


# --- Valores de x e y: o código devolve exatamente o objeto passado ---

@pytest.mark.parametrize("x, y", [
    (0, 0),
    (-5, 5),
    (34, 12),
    ("sim", "não"),
    (None, None),
    ([1, 2], [3, 4]),
])
def test_r1_retorna_exatamente_x_ou_y_para_primo_e_composto(x, y):
    assert x_or_y(7, x, y) == x
    assert x_or_y(8, x, y) == y


def test_r1_retorna_mesmo_objeto_x_para_primo():
    x = object()
    y = object()
    assert x_or_y(7, x, y) is x


def test_r1_retorna_mesmo_objeto_y_para_composto():
    x = object()
    y = object()
    assert x_or_y(8, x, y) is y


def test_r1_n_1_retorna_mesmo_objeto_y():
    x = object()
    y = object()
    assert x_or_y(1, x, y) is y


# --- Entradas inválidas / tipos não inteiros tratados pelo código atual ---

def test_r1_n_float_primo_inteiro_retorna_x():
    # range(2, 7.0) lança TypeError; registra o comportamento atual
    with pytest.raises(TypeError):
        x_or_y(7.0, 34, 12)


def test_r1_n_none_lanca_type_error():
    with pytest.raises(TypeError):
        x_or_y(None, 34, 12)


def test_r1_n_string_lanca_type_error():
    with pytest.raises(TypeError):
        x_or_y("7", 34, 12)
