import pytest

from alvo import greatest_common_divisor


# R1 — Retorna o maior divisor comum de dois inteiros a e b
# Exemplos da docstring: (3, 5) -> 1 e (25, 15) -> 5

def test_r1_exemplo_docstring_primos_entre_si():
    assert greatest_common_divisor(3, 5) == 1


def test_r1_exemplo_docstring_com_divisor_comum():
    assert greatest_common_divisor(25, 15) == 5


def test_r1_mesmo_valor_nos_dois_argumentos():
    assert greatest_common_divisor(7, 7) == 7


def test_r1_ordem_dos_argumentos_nao_altera_resultado():
    assert greatest_common_divisor(15, 25) == greatest_common_divisor(25, 15)


def test_r1_um_dos_argumentos_divide_o_outro():
    assert greatest_common_divisor(4, 12) == 4
    assert greatest_common_divisor(12, 4) == 4


def test_r1_argumento_um_resulta_em_um():
    assert greatest_common_divisor(1, 97) == 1
    assert greatest_common_divisor(97, 1) == 1
