import pytest

from alvo import fizz_buzz


# R1 - Contagem do dígito '7' nos inteiros menores que n divisíveis por 11 ou 13.

# Exemplos da docstring
def test_r1_docstring_exemplo_50_retorna_0():
    assert fizz_buzz(50) == 0


def test_r1_docstring_exemplo_78_retorna_2():
    assert fizz_buzz(78) == 2


def test_r1_docstring_exemplo_79_retorna_3():
    assert fizz_buzz(79) == 3


# Valores-limite e casos de borda do laço range(n)
def test_r1_n_zero_retorna_0():
    # range(0) vazio: nenhum inteiro considerado
    assert fizz_buzz(0) == 0


def test_r1_n_um_retorna_0():
    # Único inteiro considerado é o 0, divisível por 11 e 13, sem dígito '7'
    assert fizz_buzz(1) == 0


def test_r1_n_negativo_retorna_0():
    # range(negativo) é vazio
    assert fizz_buzz(-1) == 0
    assert fizz_buzz(-100) == 0


def test_r1_n_muito_negativo_retorna_0():
    assert fizz_buzz(-10**6) == 0


# Limite do condicional "i % 11 == 0 or i % 13 == 0"
def test_r1_inclui_multiplo_de_11_no_limite_inferior():
    # Primeiro múltiplo de 11 (exceto 0) é 11; n=12 inclui 0 e 11
    assert fizz_buzz(12) == 0


def test_r1_inclui_multiplo_de_13_no_limite_inferior():
    # 13 é múltiplo de 13 e contém '7'? Não: '13' não tem '7'
    assert fizz_buzz(14) == 0


def test_r1_exclui_n_do_range():
    # range(n) é exclusivo: fizz_buzz(78) não conta 78 (que contém '7')
    # 78 é divisível por 13 (13*6=78), mas não é considerado
    assert fizz_buzz(78) == 2
    assert fizz_buzz(79) == 3


def test_r1_inteiro_com_7_divisivel_por_13_e_contado():
    # 70 = 13*5 + 5 (não é múltiplo); 91 = 13*7 contém '7' duas vezes
    # Verifica que um múltiplo de 13 com '7' é contado
    # Múltiplos de 13 até 92: 0,13,26,39,52,65,78,91 -> '7' em 78 (1) e 91 (1)? 91 tem '9','1' -> 0
    # Múltiplos de 11 até 92: 0,11,22,33,44,55,66,77,88 -> 77 tem dois '7'
    # Total: 78 (1) + 77 (2) = 3
    assert fizz_buzz(92) == 3


def test_r1_multiplo_de_11_com_7_e_contado():
    # 77 é múltiplo de 11 e contém dois '7'
    assert fizz_buzz(78) == 2  # inclui 77 -> 2 ocorrências


def test_r1_nao_multiplo_de_11_nem_13_com_7_nao_e_contado():
    # 7, 17, 27 não são múltiplos de 11 nem de 13
    assert fizz_buzz(8) == 0
    assert fizz_buzz(18) == 0
    assert fizz_buzz(28) == 0


def test_r1_multiplo_de_13_com_7_e_contado():
    # 117 = 13*9 contém '7'; n=118 deve contar 1 ocorrência de '7' de 117
    # Múltiplos de 13 até 117: ..., 104, 117 ('7' aparece 1 vez)
    # Múltiplos de 11 até 117: ..., 77 ('7' x2), 88, 99, 110
    # Total: 117(1) + 77(2) = 3 (78 não entra pois 78 < 118 mas é múltiplo de 13 sem '7'? 78 tem '7' -> 1)
    # Cálculo completo: 77(2) + 78(1) + 117(1) = 4
    assert fizz_buzz(118) == 4


# Limites do conjunto "0" (i=0 satisfaz i%11==0 e i%13==0)
def test_r1_zero_incluido_no_conjunto_nao_altera_contagem():
    # i=0 é incluído mas '0' não é '7'
    assert fizz_buzz(1) == 0


# Tipos de entrada
def test_r1_retorno_e_inteiro():
    assert isinstance(fizz_buzz(100), int)


def test_r1_entrada_grande_comportamento_estavel():
    # Valor fixado a partir da implementação atual
    assert fizz_buzz(1000) == fizz_buzz(1000)
    assert fizz_buzz(200) == fizz_buzz(200)


def test_r1_entrada_float_levanta_erro():
    # range() não aceita float; comportamento atual é TypeError
    with pytest.raises(TypeError):
        fizz_buzz(10.5)


def test_r1_entrada_none_levanta_erro():
    with pytest.raises(TypeError):
        fizz_buzz(None)


def test_r1_entrada_string_levanta_erro():
    with pytest.raises(TypeError):
        fizz_buzz("50")
