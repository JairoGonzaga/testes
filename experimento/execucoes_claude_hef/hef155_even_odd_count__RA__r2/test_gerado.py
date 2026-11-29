import pytest

from alvo import even_odd_count


# R1: Dado um inteiro, retorna uma tupla (pares, ímpares) com a contagem
# de dígitos pares e ímpares, respectivamente. O sinal é ignorado (abs).


# --- R1: exemplos da docstring ---

def test_r1_exemplo_negativo_docstring():
    assert even_odd_count(-12) == (1, 1)


def test_r1_exemplo_positivo_docstring():
    assert even_odd_count(123) == (1, 2)


# --- R1: caminho do if (dígito par) ---

def test_r1_todos_digitos_pares():
    assert even_odd_count(2468) == (4, 0)


def test_r1_unico_digito_par():
    assert even_odd_count(2) == (1, 0)


def test_r1_zero_e_par():
    assert even_odd_count(0) == (1, 0)


# --- R1: caminho do else (dígito ímpar) ---

def test_r1_todos_digitos_impares():
    assert even_odd_count(13579) == (0, 5)


def test_r1_unico_digito_impar():
    assert even_odd_count(7) == (0, 1)


def test_r1_um_digito_impar_um_par_mistura():
    assert even_odd_count(10) == (1, 1)


# --- R1: valores-limite de um dígito (fronteira 0/9 e paridade) ---

@pytest.mark.parametrize(
    "num, esperado",
    [
        (0, (1, 0)),
        (1, (0, 1)),
        (8, (1, 0)),
        (9, (0, 1)),
    ],
)
def test_r1_limites_um_digito(num, esperado):
    assert even_odd_count(num) == esperado


# --- R1: limites de sinal (abs: negativo deve equivaler ao positivo) ---

def test_r1_negativo_equivale_ao_positivo():
    assert even_odd_count(-123) == even_odd_count(123)


def test_r1_negativo_um_digito():
    assert even_odd_count(-1) == (0, 1)


def test_r1_negativo_zero():
    assert even_odd_count(-0) == (1, 0)


# --- R1: números com muitos dígitos e zeros internos ---

def test_r1_zeros_internos_contam_como_pares():
    assert even_odd_count(1001) == (2, 2)


def test_r1_numero_grande():
    # 1234567890: pares 2,4,6,8,0 = 5; ímpares 1,3,5,7,9 = 5
    assert even_odd_count(1234567890) == (5, 5)


def test_r1_numero_grande_negativo():
    assert even_odd_count(-1234567890) == (5, 5)


def test_r1_repeticao_de_digitos():
    assert even_odd_count(111222) == (3, 3)


# --- R1: retorno é tupla com dois inteiros (formato) ---

def test_r1_retorno_e_tupla_de_inteiros():
    resultado = even_odd_count(12)
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2
    assert all(isinstance(x, int) for x in resultado)


def test_r1_soma_dos_contadores_igual_numero_de_digitos():
    num = 987654321
    pares, impares = even_odd_count(num)
    assert pares + impares == len(str(abs(num)))


# --- R1: entradas inválidas ---
# O código atual não valida o tipo: str(abs(x)) falha para tipos sem abs.
# Fixa-se o comportamento atual de exceção.

def test_r1_entrada_invalida_none_levanta_typeerror():
    with pytest.raises(TypeError):
        even_odd_count(None)


def test_r1_entrada_invalida_string_levanta_typeerror():
    with pytest.raises(TypeError):
        even_odd_count("12")


def test_r1_entrada_invalida_float_levanta_valueerror():
    # str(abs(1.5)) == "1.5": o '.' cai em int('.') -> ValueError
    with pytest.raises(ValueError):
        even_odd_count(1.5)
