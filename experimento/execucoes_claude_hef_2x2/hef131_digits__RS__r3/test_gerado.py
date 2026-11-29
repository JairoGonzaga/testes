import pytest
from alvo import digits


# R1 — Produto dos dígitos ímpares; retorna 0 se todos forem pares.

# --- Exemplos da docstring ---

def test_r1_exemplo_digito_unico_impar():
    assert digits(1) == 1


def test_r1_exemplo_digito_unico_par_retorna_zero():
    assert digits(4) == 0


def test_r1_exemplo_multiplos_digitos_mistos():
    assert digits(235) == 15


# --- Caminho: todos os dígitos ímpares (odd_count > 0, product acumulado) ---

def test_r1_todos_impares_produto_completo():
    assert digits(135) == 1 * 3 * 5


def test_r1_todos_impares_repetidos():
    assert digits(111) == 1


def test_r1_todos_nove_impares():
    assert digits(999) == 729


# --- Caminho: todos os dígitos pares (odd_count == 0 -> return 0) ---

def test_r1_todos_pares_retorna_zero():
    assert digits(2468) == 0


def test_r1_multiplos_zeros_retorna_zero():
    assert digits(000) == 0


def test_r1_zero_unico_retorna_zero():
    assert digits(0) == 0


def test_r1_par_com_muitos_digitos_retorna_zero():
    assert digits(88888888) == 0


# --- Caminho: mistura de pares e ímpares (pares são ignorados no produto) ---

def test_r1_pares_ignorados_no_produto():
    assert digits(2357) == 3 * 5 * 7


def test_r1_par_no_inicio_e_fim():
    assert digits(2 * 10 ** 0 + 1) == 1  # n = 3 (controle simples)


def test_r1_um_impar_entre_pares():
    assert digits(20402) == 0


def test_r1_um_impar_entre_pares_com_impar_no_meio():
    assert digits(4351) == 3 * 5 * 1


def test_r1_zero_ignorado_com_impar():
    assert digits(105) == 1 * 5


# --- Valores-limite do teste de paridade (int_digit % 2 == 1) ---

@pytest.mark.parametrize("n, esperado", [
    (1, 1),    # menor ímpar positivo
    (2, 0),    # menor par positivo
    (3, 3),
    (9, 9),    # maior dígito ímpar
    (8, 0),    # maior dígito par
    (0, 0),    # zero: par
])
def test_r1_limites_de_paridade_digito_unico(n, esperado):
    assert digits(n) == esperado


# --- Valores-limite de tamanho (um dígito vs. vários) ---

def test_r1_limite_um_digito_impar():
    assert digits(7) == 7


def test_r1_limite_dois_digitos_ambos_impares():
    assert digits(11) == 1


def test_r1_limite_dois_digitos_um_impar():
    assert digits(12) == 1


def test_r1_limite_dois_digitos_ambos_pares():
    assert digits(24) == 0


# --- Entradas de magnitude grande ---

def test_r1_inteiro_grande_todos_impares():
    assert digits(13579) == 1 * 3 * 5 * 7 * 9


def test_r1_inteiro_grande_com_pares():
    assert digits(1234567890) == 1 * 3 * 5 * 7 * 9


def test_r1_inteiro_grande_todos_pares_retorna_zero():
    assert digits(24680246802468) == 0


# --- Entradas inválidas / não tratadas explicitamente pelo código ---
# O código converte str(n) e int() por dígito; entradas não numéricas
# geram ValueError, e negativos geram ValueError pelo sinal '-'.

def test_r1_negativo_levanta_value_error():
    with pytest.raises(ValueError):
        digits(-135)


def test_r1_string_nao_numerica_levanta_value_error():
    with pytest.raises(ValueError):
        digits("abc")


def test_r1_float_levanta_value_error():
    with pytest.raises(ValueError):
        digits(3.5)


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        digits(None)
