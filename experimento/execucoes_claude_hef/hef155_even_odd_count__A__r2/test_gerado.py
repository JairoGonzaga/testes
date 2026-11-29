import pytest
from alvo import even_odd_count


# R1 — Retorna uma tupla (pares, ímpares) com a contagem de dígitos pares e ímpares.

def test_r1_exemplo_negativo_docstring():
    # Exemplo da docstring: -12 -> dígitos 1 (ímpar) e 2 (par)
    assert even_odd_count(-12) == (1, 1)


def test_r1_exemplo_positivo_docstring():
    # Exemplo da docstring: 123 -> dígitos 1 (ímpar), 2 (par), 3 (ímpar)
    assert even_odd_count(123) == (1, 2)


def test_r1_retorna_tupla():
    resultado = even_odd_count(123)
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


def test_r1_ordem_pares_depois_impares():
    # Só dígitos pares: primeiro elemento é a contagem de pares
    assert even_odd_count(246) == (3, 0)


def test_r1_somente_impares():
    assert even_odd_count(135) == (0, 3)


def test_r1_um_unico_digito_par():
    assert even_odd_count(8) == (1, 0)


def test_r1_um_unico_digito_impar():
    assert even_odd_count(7) == (0, 1)


def test_r1_zero_conta_como_par():
    # O zero é um dígito par
    assert even_odd_count(0) == (1, 0)


def test_r1_negativo_ignora_sinal():
    # O sinal de menos não é um dígito; -123 tem os mesmos dígitos que 123
    assert even_odd_count(-123) == even_odd_count(123)


def test_r1_zeros_no_meio_do_numero():
    # 1001: dígitos 1, 0, 0, 1 -> pares 2 (zeros), ímpares 2 (uns)
    assert even_odd_count(1001) == (2, 2)


def test_r1_numero_grande():
    # 1234567890: pares 0,2,4,6,8 (5); ímpares 1,3,5,7,9 (5)
    assert even_odd_count(1234567890) == (5, 5)


@pytest.mark.parametrize(
    "num, esperado",
    [
        (0, (1, 0)),
        (5, (0, 1)),
        (10, (1, 1)),
        (-10, (1, 1)),
        (999, (0, 3)),
        (-4444, (4, 0)),
    ],
)
def test_r1_casos_parametrizados(num, esperado):
    assert even_odd_count(num) == esperado
