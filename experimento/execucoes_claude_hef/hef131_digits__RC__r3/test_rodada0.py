"""Testes de regressão para digits (HumanEval/131)."""

import pytest

from alvo import digits


# ---------------------------------------------------------------------------
# R1 — produto dos dígitos ímpares; 0 se todos forem pares
# ---------------------------------------------------------------------------

# Exemplos explícitos da docstring
def test_r1_exemplo_docstring_um_digito_impar():
    assert digits(1) == 1


def test_r1_exemplo_docstring_todos_pares_retorna_zero():
    assert digits(4) == 0


def test_r1_exemplo_docstring_235_produto_dos_impares():
    assert digits(235) == 15


# Caminho: somente dígito ímpar (odd_count > 0, primeiro ramo do if de paridade)
@pytest.mark.parametrize(
    "n, esperado",
    [
        (1, 1),
        (3, 3),
        (5, 5),
        (7, 7),
        (9, 9),
    ],
)
def test_r1_unico_digito_impar_retorna_o_proprio_digito(n, esperado):
    assert digits(n) == esperado


# Caminho: somente dígito par -> odd_count == 0 -> retorna 0
@pytest.mark.parametrize("n", [0, 2, 4, 6, 8])
def test_r1_unico_digito_par_retorna_zero(n):
    assert digits(n) == 0


# Caminho: todos pares com múltiplos dígitos -> retorna 0
@pytest.mark.parametrize("n", [20, 44, 246, 8888, 2000])
def test_r1_todos_digitos_pares_multiplos_retorna_zero(n):
    assert digits(n) == 0


# Caminho: mistura par/ímpar -> apenas ímpares entram no produto
@pytest.mark.parametrize(
    "n, esperado",
    [
        (12, 1),       # 1 ímpar (1), 2 par
        (21, 1),       # 2 e 1
        (13, 3),       # 1 e 3
        (24, 0),       # sem ímpares
        (125, 5),      # 1*5
        (2468, 0),     # todos pares
        (13579, 945),  # 1*3*5*7*9
        (100, 1),      # 1 ímpar, zeros pares
        (202, 0),      # somente pares
        (1020, 1),     # só 1 ímpar
    ],
)
def test_r1_mistura_pares_e_impares(n, esperado):
    assert digits(n) == esperado


# Ímpares repetidos: produto multiplica todas as ocorrências
@pytest.mark.parametrize(
    "n, esperado",
    [
        (11, 1),
        (33, 9),
        (555, 125),
        (1111, 1),
        (9999, 6561),
        (3535, 225),
    ],
)
def test_r1_impares_repetidos_multiplicam_todas_ocorrencias(n, esperado):
    assert digits(n) == esperado


# Valores-limite do teste de paridade: dígito 0 (par, mínimo), 1 (menor ímpar), 9 (maior dígito ímpar)
def test_r1_limite_digito_zero_nao_entra_no_produto():
    assert digits(10) == 1
    assert digits(105) == 5


def test_r1_limite_menor_impar_1_e_maior_impar_9():
    assert digits(19) == 9
    assert digits(91) == 9


# Valores-limite numéricos: número de um dígito no limite inferior e número grande
def test_r1_limite_entrada_zero_retorna_zero():
    # str(0) == "0" -> dígito par -> sem ímpares -> 0
    assert digits(0) == 0


def test_r1_entrada_grande_com_muitos_digitos():
    # 1 ímpar a cada posição: 1,3,5,7,9 -> produto 945, com pares intercalados
    assert digits(1234567890) == 945


def test_r1_entrada_grande_todos_impares():
    assert digits(111111111111) == 1
    assert digits(999999999999) == 9 ** 12


# Comportamento com ordem dos dígitos: produto independe da posição
@pytest.mark.parametrize("n", [135, 351, 513, 531])
def test_r1_produto_independe_da_ordem_dos_digitos(n):
    assert digits(n) == 15


# Entradas inválidas: o código converte via str(n) e int(digit).
# Negativos: str(-3) == "-3" -> int("-") levanta ValueError.
def test_r1_entrada_negativa_levanta_value_error():
    with pytest.raises(ValueError):
        digits(-3)


def test_r1_entrada_negativa_multi_digito_levanta_value_error():
    with pytest.raises(ValueError):
        digits(-235)


# Tipos não inteiros: float "2.5" -> int(".") levanta ValueError
def test_r1_entrada_float_levanta_value_error():
    with pytest.raises(ValueError):
        digits(2.5)


# None: str(None) == "None" -> int("N") levanta ValueError
def test_r1_entrada_none_levanta_value_error():
    with pytest.raises(ValueError):
        digits(None)


# String numérica: str("235") funciona e produz o mesmo resultado que int 235
def test_r1_entrada_string_numerica_equivale_a_inteiro():
    assert digits("235") == 15
    assert digits("4") == 0
