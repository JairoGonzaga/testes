import pytest
from alvo import digits


# R1 — Retorna o produto dos dígitos ímpares de um inteiro positivo.
# R1 — Retorna 0 se todos os dígitos forem pares.

def test_r1_exemplo_um_digito_impar():
    # Exemplo da docstring: digits(1) == 1
    assert digits(1) == 1


def test_r1_exemplo_um_digito_par_retorna_zero():
    # Exemplo da docstring: digits(4) == 0
    assert digits(4) == 0


def test_r1_exemplo_produto_dos_impares():
    # Exemplo da docstring: digits(235) == 15 (3 * 5; o 2 é par e é ignorado)
    assert digits(235) == 15


def test_r1_todos_digitos_impares_produto_completo():
    # 1 * 3 * 5 = 15
    assert digits(135) == 15


def test_r1_todos_digitos_pares_retorna_zero():
    # Nenhum dígito ímpar -> 0
    assert digits(2468) == 0


def test_r1_mistura_pares_e_impares_ignora_pares():
    # 2 e 4 são pares e não entram no produto; 1 * 3 = 3
    assert digits(1234) == 3 * 1


def test_r1_digitos_repetidos_impares():
    # 3 * 3 * 3 = 27
    assert digits(333) == 27


def test_r1_zero_isolado_e_par_retorna_zero():
    # 0 é par; não há dígitos ímpares -> 0
    assert digits(0) == 0


def test_r1_zero_entre_impares_nao_zera_produto():
    # Dígito 0 é par e é ignorado; 1 * 5 = 5
    assert digits(105) == 5


def test_r1_um_unico_impar_grande_numero():
    # Apenas o 9 é ímpar; produto = 9
    assert digits(2486) == 0 or digits(2486) == 0  # todos pares: 2,4,8,6
    assert digits(29) == 9


def test_r1_resultado_independe_da_ordem_dos_digitos():
    # 1 * 3 * 5 = 15 em qualquer ordem
    assert digits(153) == 15
    assert digits(351) == 15
    assert digits(513) == 15


def test_r1_numero_grande_com_varios_impares():
    # Dígitos ímpares: 1, 9, 9 -> 81; pares ignorados
    assert digits(1928) == 1 * 9
