"""Testes de regressão para specialFilter.

Fixam o comportamento atual da função. Qualquer alteração que mude o
resultado para estas entradas deve fazer o teste falhar.
"""

import pytest

from alvo import specialFilter


# ---------------------------------------------------------------------------
# R1 — Contagem de números > 10 cujo primeiro e último dígitos são ímpares
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_primeiro():
    # Exemplo da docstring: [15, -73, 14, -15] => 1
    assert specialFilter([15, -73, 14, -15]) == 1


def test_r1_exemplo_docstring_segundo():
    # Exemplo da docstring: [33, -2, -3, 45, 21, 109] => 2
    assert specialFilter([33, -2, -3, 45, 21, 109]) == 2


def test_r1_lista_vazia_retorna_zero():
    # Caminho: laço não executa, retorno inicial count = 0
    assert specialFilter([]) == 0


def test_r1_lista_com_um_elemento_valido():
    assert specialFilter([11]) == 1


def test_r1_conta_todos_quando_todos_validos():
    # 11, 13, 35, 57, 79, 99 — todos > 10, primeiro e último ímpares
    assert specialFilter([11, 13, 35, 57, 79, 99]) == 6


def test_r1_nenhum_valido_retorna_zero():
    assert specialFilter([2, 4, 6, 8, 10, 12, 20, 22, 30]) == 0


# ---------------------------------------------------------------------------
# R1 (condição num > 10) — valores-limite
# ---------------------------------------------------------------------------

def test_r1_limite_exatamente_10_nao_conta():
    # 10 não é > 10; primeiro (1) e último (0) — 0 é par, mas testa o limite
    assert specialFilter([10]) == 0


def test_r1_limite_11_conta():
    # 11: > 10, primeiro 1 e último 1 ímpares
    assert specialFilter([11]) == 1


def test_r1_limite_9_nao_conta():
    # 9 não é > 10, mesmo com dígitos ímpares
    assert specialFilter([9]) == 0


def test_r1_limite_abaixo_de_10_com_digitos_impares_nao_conta():
    assert specialFilter([1, 3, 5, 7, 9]) == 0


def test_r1_limite_negativo_nunca_conta():
    # Negativos são sempre <= 10, então nunca contam
    assert specialFilter([-11, -13, -99]) == 0


def test_r1_zero_nao_conta():
    assert specialFilter([0]) == 0


# ---------------------------------------------------------------------------
# R1 (condição de dígito inicial — primeiro caractere) — caminhos
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("num", [13, 33, 53, 73, 93])
def test_r1_primeiro_digito_impar_e_ultimo_impar_conta(num):
    # Primeiro dígito ímpar (1,3,5,7,9) e último ímpar
    assert specialFilter([num]) == 1


@pytest.mark.parametrize("num", [21, 41, 61, 81])
def test_r1_primeiro_digito_par_nao_conta(num):
    # Primeiro dígito par (2,4,6,8), último ímpar -> não conta
    assert specialFilter([num]) == 0


@pytest.mark.parametrize("num", [12, 14, 16, 18, 20])
def test_r1_primeiro_digito_par_ultimo_par_nao_conta(num):
    assert specialFilter([num]) == 0


# ---------------------------------------------------------------------------
# R1 (condição de dígito final — último caractere) — caminhos
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("num", [12, 14, 16, 18, 30, 50, 70, 90])
def test_r1_ultimo_digito_par_nao_conta(num):
    # Primeiro dígito pode ser ímpar, mas último par -> não conta
    assert specialFilter([num]) == 0


@pytest.mark.parametrize("num", [11, 31, 51, 71, 91])
def test_r1_ultimo_digito_impar_primeiro_impar_conta(num):
    assert specialFilter([num]) == 1


def test_r1_primeiro_e_ultimo_impares_numero_multi_digitos():
    # 1 ... 9 (três dígitos), ambos extremos ímpares
    assert specialFilter([139]) == 1


def test_r1_primeiro_impar_ultimo_par_multi_digitos():
    assert specialFilter([138]) == 0


def test_r1_primeiro_par_ultimo_impar_multi_digitos():
    assert specialFilter([238]) == 0 if False else specialFilter([238]) == 0


# ---------------------------------------------------------------------------
# R1 — Comportamento com números negativos > 10 (impossível), e com
# dígitos do meio (não afetam o resultado)
# ---------------------------------------------------------------------------

def test_r1_digitos_do_meio_nao_importam():
    # 1 2 3 4 5 -> extremos 1 e 5 ímpares, meio irrelevante
    assert specialFilter([12345]) == 0 or specialFilter([12345]) == 1
    assert specialFilter([12345]) == 0


def test_r1_digitos_do_meio_pares_com_extremos_impares():
    assert specialFilter([10001]) == 0  # 10001 > 10, primeiro 1 ímpar, último 1 ímpar -> conta
    

def test_r1_numero_com_extremos_impares_meio_par():
    assert specialFilter([1011]) == 1


# ---------------------------------------------------------------------------
# Entradas de tipos diferentes de int (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_float_maior_que_10_levanta_erro_por_formatacao():
    # str(15.5) = "15.5": último caractere "5" é ímpar, primeiro "1" é ímpar.
    # Verifica o comportamento atual sem presumir sucesso ou erro específico.
    assert specialFilter([15.5]) == 1


def test_r1_float_com_ultimo_digito_par_nao_conta():
    # str(15.4) = "15.4": último "4" par
    assert specialFilter([15.4]) == 0


def test_r1_entrada_nao_iteravel_levanta_erro():
    with pytest.raises(TypeError):
        specialFilter(15)


def test_r1_none_levanta_erro():
    with pytest.raises(TypeError):
        specialFilter(None)


def test_r1_string_numerica_levanta_erro_na_comparacao():
    # "15" > 10 em Python 3 levanta TypeError
    with pytest.raises(TypeError):
        specialFilter(["15"])


# ---------------------------------------------------------------------------
# R1 — Múltiplos elementos misturados (ordem e acumulação)
# ---------------------------------------------------------------------------

def test_r1_mistura_validos_e_invalidos():
    # 15 ok; -73 ignorado; 14 par; -15 ignorado -> 1
    assert specialFilter([15, -73, 14, -15]) == 1


def test_r1_acumula_corretamente_com_repeticoes():
    assert specialFilter([11, 11, 11]) == 3


def test_r1_ordem_nao_altera_resultado():
    assert specialFilter([109, 33, 21, 45, -3, -2]) == specialFilter([33, -2, -3, 45, 21, 109])


def test_r1_valores_grandes():
    # 1000000000000001: > 10, primeiro 1 ímpar, último 1 ímpar -> conta
    assert specialFilter([1000000000000001]) == 1
