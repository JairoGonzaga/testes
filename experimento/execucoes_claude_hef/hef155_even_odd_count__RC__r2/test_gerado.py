import pytest
from alvo import even_odd_count


# R1: retorna tupla (quantidade_pares, quantidade_impares) dos dígitos do inteiro

# --- Exemplos da docstring ---

def test_r1_exemplo_negativo_docstring():
    assert even_odd_count(-12) == (1, 1)


def test_r1_exemplo_positivo_docstring():
    assert even_odd_count(123) == (1, 2)


# --- Caminho do if (dígito par) e do else (dígito ímpar) ---

def test_r1_somente_digito_par_unico():
    assert even_odd_count(2) == (1, 0)


def test_r1_somente_digito_impar_unico():
    assert even_odd_count(3) == (0, 1)


def test_r1_todos_pares():
    assert even_odd_count(2468) == (4, 0)


def test_r1_todos_impares():
    assert even_odd_count(13579) == (0, 5)


def test_r1_mistura_pares_e_impares():
    assert even_odd_count(12345) == (2, 3)


# --- Valor zero (limite: único dígito par, abs(0) == 0) ---

def test_r1_zero_conta_como_par():
    assert even_odd_count(0) == (1, 0)


# --- Sinal negativo: abs() remove o sinal antes da conversão ---

def test_r1_negativo_ignora_sinal_digito_unico_par():
    assert even_odd_count(-2) == (1, 0)


def test_r1_negativo_ignora_sinal_digito_unico_impar():
    assert even_odd_count(-7) == (0, 1)


def test_r1_negativo_igual_ao_positivo_correspondente():
    assert even_odd_count(-12345) == even_odd_count(12345)


def test_r1_negativo_com_mistura():
    assert even_odd_count(-12) == (1, 1)


# --- Limites de tamanho do número (um, dois, muitos dígitos) ---

def test_r1_dois_digitos_par_par():
    assert even_odd_count(24) == (2, 0)


def test_r1_dois_digitos_impar_impar():
    assert even_odd_count(35) == (0, 2)


def test_r1_dois_digitos_par_impar():
    assert even_odd_count(42) == (2, 0)


def test_r1_numero_grande_com_muitos_digitos():
    assert even_odd_count(1234567890) == (5, 5)


def test_r1_numero_grande_negativo():
    assert even_odd_count(-1234567890) == (5, 5)


# --- Repetição de dígitos ---

def test_r1_digitos_repetidos_pares():
    assert even_odd_count(888) == (3, 0)


def test_r1_digitos_repetidos_impares():
    assert even_odd_count(111) == (0, 3)


def test_r1_zeros_a_esquerda_nao_existem_em_int():
    assert even_odd_count(1000) == (3, 1)


# --- Soma das contagens igual ao número de dígitos ---

@pytest.mark.parametrize(
    "num, esperado",
    [
        (0, (1, 0)),
        (5, (0, 1)),
        (10, (1, 1)),
        (99, (0, 2)),
        (100, (2, 1)),
        (-100, (2, 1)),
        (987654321, (4, 5)),
        (-987654321, (4, 5)),
    ],
)
def test_r1_parametrizado_contagens(num, esperado):
    assert even_odd_count(num) == esperado


# --- Tipo de retorno ---

def test_r1_retorno_e_tupla():
    resultado = even_odd_count(123)
    assert isinstance(resultado, tuple)


def test_r1_retorno_tem_dois_elementos():
    assert len(even_odd_count(123)) == 2


def test_r1_retorno_elementos_sao_inteiros():
    pares, impares = even_odd_count(123)
    assert isinstance(pares, int)
    assert isinstance(impares, int)
