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
    # Primeiro elemento são os pares, segundo os ímpares
    assert even_odd_count(2) == (1, 0)
    assert even_odd_count(3) == (0, 1)


def test_r1_um_unico_digito_par():
    assert even_odd_count(0) == (1, 0)
    assert even_odd_count(8) == (1, 0)


def test_r1_um_unico_digito_impar():
    assert even_odd_count(1) == (0, 1)
    assert even_odd_count(9) == (0, 1)


def test_r1_todos_digitos_pares():
    assert even_odd_count(24680) == (5, 0)


def test_r1_todos_digitos_impares():
    assert even_odd_count(13579) == (0, 5)


def test_r1_digitos_repetidos_sao_contados_cada_um():
    # 1 ímpar repetido 3 vezes -> 3 ímpares
    assert even_odd_count(111) == (0, 3)
    # 2 pares repetidos -> 2 pares
    assert even_odd_count(22) == (2, 0)


def test_r1_zero_e_considerado_par():
    assert even_odd_count(100) == (3, 0) or even_odd_count(100) == (3, 0)
    assert even_odd_count(10) == (1, 1)


def test_r1_ignora_sinal_negativo():
    # O sinal não é dígito: -123 deve contar igual a 123
    assert even_odd_count(-123) == even_odd_count(123)
    assert even_odd_count(-12) == (1, 1)


def test_r1_soma_dos_contadores_igual_numero_de_digitos():
    numero = 987654321
    pares, impares = even_odd_count(numero)
    assert pares + impares == len(str(abs(numero)))


def test_r1_valores_limite_inteiro_grande():
    # Número com muitos dígitos: 1234567890 -> pares 2,4,6,8,0 (5); ímpares 1,3,5,7,9 (5)
    assert even_odd_count(1234567890) == (5, 5)
