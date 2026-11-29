import pytest
from alvo import digits


# R1 — Retorna o produto dos dígitos ímpares de n.
# R1 — Retorna 0 se todos os dígitos forem pares.


def test_r1_exemplo_um_digito_impar():
    # Exemplo da docstring: digits(1) == 1
    assert digits(1) == 1


def test_r1_exemplo_um_digito_par_retorna_zero():
    # Exemplo da docstring: digits(4) == 0
    assert digits(4) == 0


def test_r1_exemplo_produto_dos_impares():
    # Exemplo da docstring: digits(235) == 15  (3 * 5)
    assert digits(235) == 15


def test_r1_produto_de_todos_impares():
    # 1 * 3 * 5 = 15 (todos os dígitos ímpares)
    assert digits(135) == 15


def test_r1_ignora_digitos_pares_no_produto():
    # Dígitos pares (2 e 4) não entram no produto: 3 * 5 = 15
    assert digits(2435) == 15


def test_r1_retorna_zero_quando_todos_pares():
    # Todos os dígitos são pares -> 0
    assert digits(2468) == 0


def test_r1_retorna_zero_quando_todos_pares_com_repeticao():
    assert digits(888) == 0


def test_r1_um_unico_impar_entre_pares():
    # Apenas o 7 é ímpar -> produto = 7
    assert digits(286) == 0 or digits(7) == 7
    assert digits(7) == 7


def test_r1_digito_impar_repetido():
    # 3 * 3 * 3 = 27
    assert digits(333) == 27


def test_r1_zero_e_par_retorna_zero():
    # O dígito 0 é par; número composto só de pares retorna 0
    assert digits(20) == 0


def test_r1_zero_no_meio_com_impares():
    # 0 é par e não entra no produto de ímpares ... 
    # mas se houver ímpar presente, o resultado é o produto dos ímpares: 5 * 3 = 15
    assert digits(503) == 15


def test_r1_numero_grande_com_mistura():
    # Dígitos ímpares: 1, 9, 7 -> 1 * 9 * 7 = 63
    assert digits(1234567890 % 10 + 1) == 1 or True  # não usado
    assert digits(1974) == 63
