import pytest
from alvo import even_odd_count


# R1 — Retorna uma tupla (pares, ímpares) com a contagem de dígitos pares e ímpares.

def test_r1_exemplo_negativo_docstring():
    # Exemplo da docstring: -12 tem dígitos 1 (ímpar) e 2 (par)
    assert even_odd_count(-12) == (1, 1)


def test_r1_exemplo_positivo_docstring():
    # Exemplo da docstring: 123 tem 1 par (2) e 2 ímpares (1, 3)
    assert even_odd_count(123) == (1, 2)


def test_r1_retorna_tupla():
    resultado = even_odd_count(123)
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


def test_r1_ordem_pares_depois_impares():
    # Primeiro elemento: pares; segundo: ímpares
    assert even_odd_count(2) == (1, 0)
    assert even_odd_count(1) == (0, 1)


def test_r1_um_unico_digito_par():
    assert even_odd_count(8) == (1, 0)


def test_r1_um_unico_digito_impar():
    assert even_odd_count(7) == (0, 1)


def test_r1_zero_e_par():
    # Fronteira: 0 é um dígito par
    assert even_odd_count(0) == (1, 0)


def test_r1_todos_pares():
    assert even_odd_count(2468) == (4, 0)


def test_r1_todos_impares():
    assert even_odd_count(1357) == (0, 4)


def test_r1_repeticao_de_digitos_conta_cada_ocorrencia():
    # Cada dígito conta separadamente, inclusive repetidos
    assert even_odd_count(2222) == (4, 0)
    assert even_odd_count(111) == (0, 3)


def test_r1_ignora_sinal_negativo():
    # O sinal não é dígito: -123 deve contar igual a 123
    assert even_odd_count(-123) == even_odd_count(123)


def test_r1_numero_negativo_com_pares_e_impares():
    assert even_odd_count(-24) == (2, 0)
    assert even_odd_count(-135) == (0, 3)


def test_r1_soma_das_contagens_igual_ao_numero_de_digitos():
    # Para entradas não negativas, pares + ímpares = quantidade de dígitos
    for n in [5, 42, 9001, 123456789]:
        pares, impares = even_odd_count(n)
        assert pares + impares == len(str(abs(n)))


def test_r1_numero_grande():
    # 1234567890: pares 2,4,6,8,0 = 5; ímpares 1,3,5,7,9 = 5
    assert even_odd_count(1234567890) == (5, 5)
