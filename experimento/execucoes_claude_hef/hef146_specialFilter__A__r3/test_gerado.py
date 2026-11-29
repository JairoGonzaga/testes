import pytest
from alvo import specialFilter


# R1 - Exemplos da docstring

def test_r1_exemplo_docstring_1():
    # 15 > 10, primeiro dígito 1 (ímpar), último dígito 5 (ímpar) -> conta
    # -73 não: |−73| = 73 > 10, primeiro 7 ímpar, último 3 ímpar -> conta
    # 14 não: último dígito 4 é par
    # -15: |−15| = 15 > 10, primeiro 1 ímpar, último 5 ímpar -> conta
    # Esperado pelo exemplo: 1
    assert specialFilter([15, -73, 14, -15]) == 1


def test_r1_exemplo_docstring_2():
    assert specialFilter([33, -2, -3, 45, 21, 109]) == 2


# R1 - Condição "maior que 10"

def test_r1_valor_exatamente_10_nao_conta():
    # 10 não é maior que 10; ademais o último dígito é par
    assert specialFilter([10]) == 0


def test_r1_valor_11_conta():
    # 11 > 10, primeiro 1 ímpar, último 1 ímpar
    assert specialFilter([11]) == 1


def test_r1_valor_9_nao_conta_mesmo_com_digitos_impares():
    # 9 < 10, mesmo tendo primeiro e último dígito ímpares
    assert specialFilter([9]) == 0


# R1 - Condição sobre primeiro e último dígitos ímpares (1,3,5,7,9)

def test_r1_primeiro_digito_par_nao_conta():
    # 21 > 10, último 1 ímpar, mas primeiro 2 é par
    assert specialFilter([21]) == 0


def test_r1_ultimo_digito_par_nao_conta():
    # 12 > 10, primeiro 1 ímpar, último 2 é par
    assert specialFilter([12]) == 0


def test_r1_ambos_digitos_pares_nao_conta():
    assert specialFilter([24]) == 0


def test_r1_digitos_ambos_impares_conta():
    # 19: primeiro 1, último 9, ambos ímpares
    assert specialFilter([19]) == 1


def test_r1_todos_digitos_impares_validos_conta():
    # Verifica os dígitos 1,3,5,7,9 como extremidades de números de dois dígitos
    assert specialFilter([11, 33, 55, 77, 99]) == 5


def test_r1_digito_zero_como_ultimo_nao_conta():
    # 30 > 10, primeiro 3 ímpar, último 0 é par
    assert specialFilter([30]) == 0


# R1 - Números negativos (dígitos avaliados sobre o valor absoluto)

def test_r1_negativo_com_digitos_impares_conta():
    # -13: |−13| = 13 > 10, primeiro 1 ímpar, último 3 ímpar
    assert specialFilter([-13]) == 1


def test_r1_negativo_menor_que_menos_10_conta():
    # -11: |−11| = 11 > 10, ambos dígitos ímpares
    assert specialFilter([-11]) == 1


def test_r1_negativo_com_digito_par_nao_conta():
    # -12: último dígito 2 é par
    assert specialFilter([-12]) == 0


def test_r1_negativo_nao_conta_se_valor_absoluto_menor_que_10():
    # -5: |−5| = 5 não é maior que 10
    assert specialFilter([-5]) == 0


# R1 - Números de um único dígito (primeiro e último dígito coincidem)

def test_r1_numero_de_um_digito_nunca_conta():
    # Qualquer valor de um dígito tem valor absoluto <= 9 < 10
    assert specialFilter([1, 3, 5, 7, 9]) == 0


# R1 - Entradas vazias e múltiplos elementos

def test_r1_lista_vazia_retorna_zero():
    assert specialFilter([]) == 0


def test_r1_nenhum_elemento_qualificado_retorna_zero():
    assert specialFilter([2, 4, 6, 8, 10, 12]) == 0


def test_r1_todos_elementos_qualificados():
    assert specialFilter([11, 13, 15]) == 3


def test_r1_contagem_mista():
    # 11 conta; 22 não (par); -33 conta; 4 não (<10); 100 não (último 0 par)
    assert specialFilter([11, 22, -33, 4, 100]) == 2
