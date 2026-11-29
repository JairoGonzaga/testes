import pytest
from alvo import x_or_y


# R1 — Retorna x se n for primo, y caso contrário.

# --- Exemplos da docstring ---

def test_r1_exemplo_docstring_primo_retorna_x():
    # for x_or_y(7, 34, 12) == 34
    assert x_or_y(7, 34, 12) == 34


def test_r1_exemplo_docstring_composto_retorna_y():
    # for x_or_y(15, 8, 5) == 5
    assert x_or_y(15, 8, 5) == 5


# --- Caminho: n == 1 (retorna y) ---

def test_r1_n_igual_a_1_retorna_y():
    assert x_or_y(1, 10, 20) == 20


def test_r1_n_igual_a_1_com_x_e_y_iguais():
    assert x_or_y(1, 7, 7) == 7


def test_r1_n_igual_a_1_nao_retorna_x():
    assert x_or_y(1, 100, -100) == -100


# --- Caminho: n == 0 (laço range(2, 0) vazio -> retorna x) ---

def test_r1_n_igual_a_0_retorna_x():
    assert x_or_y(0, 11, 22) == 11


def test_r1_n_igual_a_0_nao_retorna_y():
    assert x_or_y(0, 5, 9) == 5


# --- Caminho: n negativo (laço range vazio -> retorna x) ---

def test_r1_n_negativo_retorna_x():
    assert x_or_y(-1, 3, 4) == 3


def test_r1_n_negativo_grande_retorna_x():
    assert x_or_y(-7, 3, 4) == 3


# --- Caminho: n == 2 (menor primo; laço range(2, 2) vazio -> x) ---

def test_r1_n_igual_a_2_menor_primo_retorna_x():
    assert x_or_y(2, 34, 12) == 34


def test_r1_n_igual_a_2_nao_retorna_y():
    assert x_or_y(2, 1, 99) == 1


# --- Caminho: n == 3 (primo ímpar pequeno) ---

def test_r1_n_igual_a_3_primo_retorna_x():
    assert x_or_y(3, 34, 12) == 34


# --- Caminho: n == 4 (menor composto par; divisível por 2 -> y) ---

def test_r1_n_igual_a_4_composto_retorna_y():
    assert x_or_y(4, 34, 12) == 12


def test_r1_n_igual_a_4_nao_retorna_x():
    assert x_or_y(4, 8, 5) == 5


# --- Caminho: divisor encontrado no laço (retorna y) ---

def test_r1_composto_par_retorna_y():
    assert x_or_y(10, 8, 5) == 5


def test_r1_composto_quadrado_perfeito_retorna_y():
    # 9 = 3 * 3, divisor 3 aparece no laço
    assert x_or_y(9, 8, 5) == 5


def test_r1_composto_quadrado_de_primo_grande_retorna_y():
    # 49 = 7 * 7
    assert x_or_y(49, 8, 5) == 5


def test_r1_composto_com_divisor_no_meio_retorna_y():
    # 35 = 5 * 7
    assert x_or_y(35, 8, 5) == 5


def test_r1_composto_divisor_primo_maior_que_raiz_ainda_detectado():
    # 2 * 97 = 194; laço percorre até 193, detecta 2 primeiro
    assert x_or_y(194, 8, 5) == 5


# --- Caminho: laço completo sem divisor (retorna x) ---

def test_r1_primo_11_retorna_x():
    assert x_or_y(11, 34, 12) == 34


def test_r1_primo_13_retorna_x():
    assert x_or_y(13, 34, 12) == 34


def test_r1_primo_97_retorna_x():
    assert x_or_y(97, 34, 12) == 34


def test_r1_primo_grande_7919_retorna_x():
    assert x_or_y(7919, 34, 12) == 34


# --- Valores-limite ao redor de primos e compostos ---

@pytest.mark.parametrize("n", [5, 7, 11, 13, 17, 19, 23, 29, 31])
def test_r1_primos_pequenos_retornam_x(n):
    assert x_or_y(n, 100, 200) == 100


@pytest.mark.parametrize("n", [6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 25, 27])
def test_r1_compostos_pequenos_retornam_y(n):
    assert x_or_y(n, 100, 200) == 200


@pytest.mark.parametrize("n", [1, 0, -1, -2])
def test_r1_nao_primos_sem_divisor_no_laco_retornam_x_ou_y(n):
    # n == 1 retorna y; n <= 0 tem laço vazio e retorna x
    esperado = 200 if n == 1 else 100
    assert x_or_y(n, 100, 200) == esperado


# --- Valores de x e y: tipos e identidade do retorno ---

def test_r1_retorna_exatamente_o_objeto_x():
    x_obj = object()
    y_obj = object()
    assert x_or_y(7, x_obj, y_obj) is x_obj


def test_r1_retorna_exatamente_o_objeto_y():
    x_obj = object()
    y_obj = object()
    assert x_or_y(4, x_obj, y_obj) is y_obj


def test_r1_x_e_y_strings():
    assert x_or_y(7, "sim", "nao") == "sim"
    assert x_or_y(8, "sim", "nao") == "nao"


def test_r1_x_e_y_none():
    assert x_or_y(7, None, 0) is None
    assert x_or_y(8, None, 0) == 0


def test_r1_x_e_y_zero_e_falsy():
    assert x_or_y(7, 0, 1) == 0
    assert x_or_y(8, 0, 1) == 1


def test_r1_x_e_y_listas_mesma_referencia():
    lx = [1, 2]
    ly = [3, 4]
    assert x_or_y(7, lx, ly) is lx
    assert x_or_y(8, lx, ly) is ly


# --- Entradas de tipo inválido: comportamento atual ---

def test_r1_n_float_primo_lanca_type_error():
    # range() não aceita float; o laço falha antes de qualquer retorno
    with pytest.raises(TypeError):
        x_or_y(7.0, 34, 12)


def test_r1_n_string_lanca_type_error():
    # comparação n == 1 é False; range(2, "7") lança TypeError
    with pytest.raises(TypeError):
        x_or_y("7", 34, 12)


def test_r1_n_none_lanca_type_error():
    with pytest.raises(TypeError):
        x_or_y(None, 34, 12)


def test_r1_n_bool_true_retorna_y():
    # True == 1, cai no caminho n == 1 -> y
    assert x_or_y(True, 34, 12) == 12


def test_r1_n_bool_false_retorna_x():
    # False == 0, laço vazio -> x
    assert x_or_y(False, 34, 12) == 34
