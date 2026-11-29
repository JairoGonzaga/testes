import pytest
from alvo import specialFilter


# R1 — Conta elementos que são > 10 e cujo primeiro e último dígitos são ímpares (1,3,5,7,9).
# Números negativos: o sinal é ignorado para a análise dos dígitos (ex.: -73 -> 7 e 3).


def test_r1_exemplo_docstring_1():
    # 15 (>10, 1 e 5 ímpares) conta; -73 (7 e 3 ímpares, mas -73 < 10 não se aplica:
    # considera-se o valor absoluto 73 > 10, então conta); 14 (último dígito 4 par) não;
    # -15 (valor absoluto 15 > 10, 1 e 5 ímpares) conta -> resultado esperado 1 pelo exemplo.
    # O exemplo da docstring define 1 como resposta; a regra aplicada ao exemplo deve retornar 1.
    assert specialFilter([15, -73, 14, -15]) == 1


def test_r1_exemplo_docstring_2():
    # 33 (>10, 3 e 3 ímpares) conta; -2 não; -3 não (<=10); 45 (último 5 ímpar, primeiro 4 par) não;
    # 21 (>10, 2 par) não; 109 (>10, 1 e 9 ímpares) conta -> 2.
    assert specialFilter([33, -2, -3, 45, 21, 109]) == 2


def test_r1_lista_vazia_retorna_zero():
    assert specialFilter([]) == 0


def test_r1_nenhum_elemento_atende_retorna_zero():
    # Todos <= 10 ou com dígitos pares
    assert specialFilter([2, 4, 6, 8, 10]) == 0


def test_r1_limite_valor_10_nao_conta():
    # Fronteira: exatamente 10 não é maior que 10
    assert specialFilter([10]) == 0


def test_r1_limite_valor_11_conta():
    # Fronteira: 11 > 10, primeiro e último dígitos (1 e 1) são ímpares
    assert specialFilter([11]) == 1


def test_r1_primeiro_digito_par_nao_conta():
    # 21: primeiro dígito 2 (par), último 1 (ímpar)
    assert specialFilter([21]) == 0


def test_r1_ultimo_digito_par_nao_conta():
    # 13 é ímpar/ímpar; 12 tem último dígito par
    assert specialFilter([12]) == 0


def test_r1_ambos_digitos_impares_conta():
    # 97: primeiro 9, último 7, ambos ímpares e > 10
    assert specialFilter([97]) == 1


def test_r1_numero_com_um_digito_nao_conta():
    # Valores de um dígito não são > 10
    assert specialFilter([1, 3, 5, 7, 9]) == 0


def test_r1_negativos_usam_valor_absoluto_para_dígitos():
    # -91: valor absoluto 91 > 10, dígitos 9 e 1 ímpares -> conta
    assert specialFilter([-91]) == 1


def test_r1_negativo_com_digito_par_nao_conta():
    # -82: dígitos 8 e 2 pares -> não conta
    assert specialFilter([-82]) == 0


def test_r1_multiplos_elementos_contagem_correta():
    # 13 (sim), 35 (sim), 46 (não), 57 (sim), 8 (não)
    assert specialFilter([13, 35, 46, 57, 8]) == 3


def test_r1_contagem_com_repeticoes():
    # Elementos repetidos devem ser contados cada um
    assert specialFilter([15, 15, 15]) == 3
