import pytest
from alvo import prime_length


# R1 — Retorna True se o comprimento da string é primo, False caso contrário.
# Exemplos da docstring.

def test_r1_exemplo_hello_comprimento_5_primo():
    assert prime_length('Hello') is True


def test_r1_exemplo_abcdcba_comprimento_7_primo():
    assert prime_length('abcdcba') is True


def test_r1_exemplo_kittens_comprimento_7_primo():
    assert prime_length('kittens') is True


def test_r1_exemplo_orange_comprimento_6_nao_primo():
    assert prime_length('orange') is False


# R1 — Valores-limite: comprimentos 0 e 1 não são primos.

def test_r1_comprimento_zero_nao_e_primo():
    assert prime_length('') is False


def test_r1_comprimento_um_nao_e_primo():
    assert prime_length('a') is False


# R1 — Menor primo (2) e primeiros primos.

def test_r1_comprimento_dois_e_primo():
    assert prime_length('ab') is True


def test_r1_comprimento_tres_e_primo():
    assert prime_length('abc') is True


def test_r1_comprimento_quatro_nao_e_primo():
    assert prime_length('abcd') is False


# R1 — Fronteiras ao redor de primos e compostos maiores.

@pytest.mark.parametrize("comprimento", [2, 3, 5, 7, 11, 13, 17, 19, 23])
def test_r1_comprimentos_primos_retornam_true(comprimento):
    assert prime_length('x' * comprimento) is True


@pytest.mark.parametrize("comprimento", [4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 22, 24])
def test_r1_comprimentos_compostos_retornam_false(comprimento):
    assert prime_length('x' * comprimento) is False


# R1 — Retorno é booleano.

def test_r1_retorno_e_do_tipo_bool_para_primo():
    assert isinstance(prime_length('Hello'), bool)


def test_r1_retorno_e_do_tipo_bool_para_nao_primo():
    assert isinstance(prime_length('orange'), bool)
