import pytest
from alvo import is_multiply_prime


# R1 — Retorna True se o número for o produto de exatamente 3 primos (podendo repetir),
#       e False caso contrário. Entrada menor que 100.


@pytest.mark.parametrize("valor", [
    30,   # 2 * 3 * 5
    8,    # 2 * 2 * 2
    12,   # 2 * 2 * 3
    18,   # 2 * 3 * 3
    27,   # 3 * 3 * 3
    42,   # 2 * 3 * 7
    60,   # 2 * 2 * 3 * 5 -> não é produto de 3 primos; ver teste de negativo abaixo
][:-1])
def test_r1_true_para_produto_de_tres_primos(valor):
    assert is_multiply_prime(valor) is True


@pytest.mark.parametrize("valor", [
    60,   # 2 * 2 * 3 * 5 (4 primos)
    2,    # 1 primo
    3,    # 1 primo
    5,    # 1 primo
    6,    # 2 primos (2 * 3)
    10,   # 2 primos (2 * 5)
    1,    # 1 não é primo e não é produto de 3 primos
    0,    # zero não é produto de primos
    4,    # 2 * 2 -> 2 primos
    9,    # 3 * 3 -> 2 primos
])
def test_r1_false_para_numeros_que_nao_sao_produto_de_tres_primos(valor):
    assert is_multiply_prime(valor) is False


# R1 — Fronteira superior: entradas próximas a 100 (limite exclusivo).

def test_r1_fronteira_99_nao_e_produto_de_tres_primos():
    # 99 = 3 * 3 * 11 -> é produto de 3 primos, deve ser True
    assert is_multiply_prime(99) is True


def test_r1_fronteira_98_e_produto_de_tres_primos():
    # 98 = 2 * 7 * 7 -> produto de 3 primos
    assert is_multiply_prime(98) is True


def test_r1_fronteira_97_primo_retorna_false():
    # 97 é primo -> não é produto de 3 primos
    assert is_multiply_prime(97) is False
