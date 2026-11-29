import pytest

from alvo import is_prime


# R1 — Retorna True para números primos e False caso contrário (exemplos da docstring)

def test_r1_composto_seis_retorna_false():
    assert is_prime(6) is False


def test_r1_primo_101_retorna_true():
    assert is_prime(101) is True


def test_r1_primo_onze_retorna_true():
    assert is_prime(11) is True


def test_r1_grande_composto_13441_retorna_true():
    assert is_prime(13441) is True


def test_r1_primo_61_retorna_true():
    assert is_prime(61) is True


def test_r1_composto_quatro_retorna_false():
    assert is_prime(4) is False


def test_r1_um_nao_e_primo_retorna_false():
    assert is_prime(1) is False


# R1 — Demais casos de primalidade derivados diretamente da definição de primo

@pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37])
def test_r1_primos_pequenos_retornam_true(n):
    assert is_prime(n) is True


@pytest.mark.parametrize("n", [8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 22, 25, 27])
def test_r1_compostos_pequenos_retornam_false(n):
    assert is_prime(n) is False


def test_r1_menor_primo_dois_retorna_true():
    assert is_prime(2) is True


def test_r1_zero_nao_e_primo_retorna_false():
    assert is_prime(0) is False


@pytest.mark.parametrize("n", [-1, -2, -3, -7, -101])
def test_r1_negativos_nao_sao_primos_retornam_false(n):
    assert is_prime(n) is False


def test_r1_quadrado_de_primo_retorna_false():
    assert is_prime(49) is False


def test_r1_produto_de_dois_primos_grandes_retorna_false():
    assert is_prime(101 * 103) is False
