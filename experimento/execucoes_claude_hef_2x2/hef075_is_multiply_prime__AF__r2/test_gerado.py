import pytest
from alvo import is_multiply_prime


# R1 — Retorna True se o número for o produto de exatamente 3 primos (inclui repetições),
#      False caso contrário. Válido para a < 100.

@pytest.mark.parametrize("a", [
    30,   # 2 * 3 * 5
    8,    # 2 * 2 * 2
    12,   # 2 * 2 * 3
    18,   # 2 * 3 * 3
    27,   # 3 * 3 * 3
    45,   # 3 * 3 * 5
    63,   # 3 * 3 * 7
    99,   # 3 * 3 * 11
    50,   # 2 * 5 * 5
    98,   # 2 * 7 * 7
])
def test_r1_true_quando_produto_de_3_primos(a):
    assert is_multiply_prime(a) is True


@pytest.mark.parametrize("a", [
    1,    # sem fatores primos
    2,    # um primo
    3,    # um primo
    4,    # 2 * 2 (dois primos)
    6,    # 2 * 3 (dois primos)
    10,   # 2 * 5 (dois primos)
    16,   # 2 * 2 * 2 * 2 (quatro primos)
    31,   # primo (um fator)
    60,   # 2 * 2 * 3 * 5 (quatro primos)
    64,   # 2 ** 6 (seis primos)
    97,   # primo
])
def test_r1_false_quando_nao_e_produto_de_3_primos(a):
    assert is_multiply_prime(a) is False


# R1 — Valores-limite da fronteira (a < 100).

def test_r1_fronteira_menor_valor_valido_true():
    # 8 = 2 * 2 * 2 é o menor número que é produto de 3 primos
    assert is_multiply_prime(8) is True


def test_r1_fronteira_maior_valor_valido_false():
    # 99 < 100 é válido; 97 é primo e portanto False
    assert is_multiply_prime(97) is False


def test_r1_fronteira_99_valido_true():
    # 99 = 3 * 3 * 11, último inteiro antes do limite
    assert is_multiply_prime(99) is True
