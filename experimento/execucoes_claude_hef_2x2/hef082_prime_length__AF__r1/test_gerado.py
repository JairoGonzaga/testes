import pytest
from alvo import prime_length


# R1 — Retorna True se o comprimento da string for primo, False caso contrário.
# Exemplos da docstring.

def test_r1_exemplo_hello_comprimento_5_primo():
    # 'Hello' tem 5 caracteres (5 é primo)
    assert prime_length('Hello') is True


def test_r1_exemplo_abcdcba_comprimento_7_primo():
    # 'abcdcba' tem 7 caracteres (7 é primo)
    assert prime_length('abcdcba') is True


def test_r1_exemplo_kittens_comprimento_7_primo():
    # 'kittens' tem 7 caracteres (7 é primo)
    assert prime_length('kittens') is True


def test_r1_exemplo_orange_comprimento_6_nao_primo():
    # 'orange' tem 6 caracteres (6 não é primo)
    assert prime_length('orange') is False


# R1 — Valores-limite de comprimento: 0 e 1 não são primos.

def test_r1_string_vazia_comprimento_0_nao_primo():
    assert prime_length('') is False


def test_r1_comprimento_1_nao_primo():
    assert prime_length('a') is False


# R1 — Menor primo (2) e primeiros primos.

def test_r1_comprimento_2_primo_menor_primo():
    assert prime_length('ab') is True


def test_r1_comprimento_3_primo():
    assert prime_length('abc') is True


def test_r1_comprimento_4_nao_primo_primeiro_composto_par():
    assert prime_length('abcd') is False


# R1 — Fronteiras em torno de primos maiores.

@pytest.mark.parametrize("tamanho", [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47])
def test_r1_comprimentos_primos_maiores_retornam_true(tamanho):
    assert prime_length('a' * tamanho) is True


@pytest.mark.parametrize("tamanho", [8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 25, 27, 30, 49])
def test_r1_comprimentos_compostos_retornam_false(tamanho):
    assert prime_length('a' * tamanho) is False


# R1 — Strings com caracteres variados não alteram a regra, que depende apenas do comprimento.

def test_r1_comprimento_primo_com_espacos_e_simbolos_retorna_true():
    # comprimento 7
    assert prime_length('a b!c d') is True


def test_r1_comprimento_composto_com_espacos_retorna_false():
    # comprimento 6
    assert prime_length('a b c ') is False
