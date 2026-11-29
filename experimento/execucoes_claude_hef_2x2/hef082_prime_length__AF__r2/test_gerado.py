import pytest
from alvo import prime_length


# R1 — Retorna True quando o comprimento da string é primo, False caso contrário.
# Exemplos da docstring


def test_r1_exemplo_hello_comprimento_5_primo():
    # 'Hello' tem comprimento 5 (primo)
    assert prime_length('Hello') is True


def test_r1_exemplo_abcdcba_comprimento_7_primo():
    # 'abcdcba' tem comprimento 7 (primo)
    assert prime_length('abcdcba') is True


def test_r1_exemplo_kittens_comprimento_7_primo():
    # 'kittens' tem comprimento 7 (primo)
    assert prime_length('kittens') is True


def test_r1_exemplo_orange_comprimento_6_nao_primo():
    # 'orange' tem comprimento 6 (não primo)
    assert prime_length('orange') is False


# R1 — Valores-limite: comprimentos 0 e 1 não são primos


def test_r1_limite_string_vazia_comprimento_0_nao_primo():
    assert prime_length('') is False


def test_r1_limite_comprimento_1_nao_primo():
    assert prime_length('a') is False


# R1 — Valores-limite: menor primo (2) e primeiros primos


def test_r1_limite_comprimento_2_primo():
    assert prime_length('ab') is True


def test_r1_limite_comprimento_3_primo():
    assert prime_length('abc') is True


def test_r1_limite_comprimento_4_nao_primo():
    assert prime_length('abcd') is False


# R1 — Demais comprimentos primos e não primos


@pytest.mark.parametrize("tamanho", [11, 13, 17, 19, 23, 29, 31, 37, 41, 43])
def test_r1_comprimentos_primos_retornam_true(tamanho):
    assert prime_length('a' * tamanho) is True


@pytest.mark.parametrize("tamanho", [8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 25, 49])
def test_r1_comprimentos_nao_primos_retornam_false(tamanho):
    assert prime_length('a' * tamanho) is False


# R1 — Tipo de retorno booleano


def test_r1_retorno_e_booleano_para_primo():
    assert isinstance(prime_length('Hello'), bool)


def test_r1_retorno_e_booleano_para_nao_primo():
    assert isinstance(prime_length('orange'), bool)
