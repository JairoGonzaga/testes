import pytest
from alvo import is_multiply_prime


# R1 — Retorna True quando o número é o produto de exatamente 3 primos
# (a < 100). Retorna False caso contrário.

def test_r1_produto_de_tres_primos_distintos_retorna_true():
    # 30 = 2 * 3 * 5 (exemplo da especificação)
    assert is_multiply_prime(30) is True


def test_r1_produto_de_tres_primos_iguais_retorna_true():
    # 8 = 2 * 2 * 2
    assert is_multiply_prime(8) is True


def test_r1_produto_de_tres_primos_com_repeticao_retorna_true():
    # 12 = 2 * 2 * 3
    assert is_multiply_prime(12) is True


def test_r1_menor_produto_de_tres_primos_retorna_true():
    # 8 = 2 * 2 * 2 é o menor produto possível de 3 primos
    assert is_multiply_prime(8) is True


def test_r1_maior_produto_de_tres_primos_abaixo_de_100_retorna_true():
    # 97 é primo, mas o maior produto de 3 primos abaixo de 100 é 94 = 2 * 47 ... (2 fatores),
    # portanto usa-se 90 = 2 * 3 * 3 * 5 (4 fatores) não se aplica;
    # 75 = 3 * 5 * 5 (3 fatores) é um caso válido próximo ao limite superior.
    assert is_multiply_prime(75) is True


def test_r1_numero_primo_retorna_false():
    # Primo tem apenas 1 fator primo
    assert is_multiply_prime(7) is False


def test_r1_produto_de_dois_primos_retorna_false():
    # 6 = 2 * 3 (apenas 2 primos)
    assert is_multiply_prime(6) is False


def test_r1_produto_de_quatro_primos_retorna_false():
    # 16 = 2 * 2 * 2 * 2 (4 primos)
    assert is_multiply_prime(16) is False


def test_r1_produto_de_quatro_primos_distintos_retorna_false():
    # 210 excede 100; usar 2*3*5*7 = 210 não é válido pelas regras.
    # Para permanecer abaixo de 100, usa-se 2*2*2*3 = 24 (4 primos).
    assert is_multiply_prime(24) is False


def test_r1_um_retorna_false():
    # 1 não é produto de 3 primos
    assert is_multiply_prime(1) is False


def test_r1_zero_retorna_false():
    # 0 não é produto de primos
    assert is_multiply_prime(0) is False


@pytest.mark.parametrize("valor", [18, 20, 27, 45, 50, 63, 98])
def test_r1_outros_produtos_de_tres_primos_retornam_true(valor):
    # 18=2*3*3, 20=2*2*5, 27=3*3*3, 45=3*3*5, 50=2*5*5, 63=3*3*7, 98=2*7*7
    assert is_multiply_prime(valor) is True


@pytest.mark.parametrize("valor", [2, 3, 4, 5, 9, 10, 11, 13, 25, 49, 64])
def test_r1_numeros_sem_exatamente_tres_fatores_primos_retornam_false(valor):
    # 2,3,5,11,13: primos; 4=2*2, 9=3*3, 10=2*5, 25=5*5, 49=7*7: dois fatores;
    # 64=2^6: seis fatores
    assert is_multiply_prime(valor) is False
