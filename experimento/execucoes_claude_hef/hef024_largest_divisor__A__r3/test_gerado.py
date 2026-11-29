import pytest

from alvo import largest_divisor


# R1 — Para um número n, retorna o maior divisor de n que seja menor que n.

def test_r1_exemplo_da_docstring_15():
    # Exemplo explícito da docstring: largest_divisor(15) == 5
    assert largest_divisor(15) == 5


def test_r1_resultado_e_divisor_de_n():
    # O resultado deve dividir n exatamente
    for n in [2, 3, 7, 12, 15, 100, 97]:
        r = largest_divisor(n)
        assert n % r == 0


def test_r1_resultado_menor_que_n():
    # O resultado deve ser estritamente menor que n
    for n in [2, 3, 7, 12, 15, 100, 97]:
        assert largest_divisor(n) < n


def test_r1_e_o_maior_divisor_proprio():
    # Nenhum divisor de n maior que o resultado (e menor que n) deve existir
    for n in [4, 6, 12, 15, 18, 30, 100]:
        r = largest_divisor(n)
        for d in range(r + 1, n):
            assert n % d != 0


def test_r1_numero_primo_retorna_1():
    # Para primos, o único divisor menor que n é 1
    for n in [2, 3, 5, 7, 11, 13, 97]:
        assert largest_divisor(n) == 1


def test_r1_potencia_de_dois():
    assert largest_divisor(2) == 1
    assert largest_divisor(4) == 2
    assert largest_divisor(8) == 4
    assert largest_divisor(1024) == 512


def test_r1_composto_exemplos_conhecidos():
    assert largest_divisor(12) == 6
    assert largest_divisor(100) == 50
    assert largest_divisor(18) == 9


def test_r1_quadrado_perfeito():
    assert largest_divisor(9) == 3
    assert largest_divisor(49) == 7
    assert largest_divisor(144) == 72
