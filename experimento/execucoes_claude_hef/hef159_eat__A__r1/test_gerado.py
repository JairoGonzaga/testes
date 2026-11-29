import pytest
from alvo import eat


# R1 - Exemplos da docstring: retorna [total de cenouras comidas, cenouras restantes]

def test_r1_exemplo_eat_5_6_10():
    assert eat(5, 6, 10) == [11, 4]


def test_r1_exemplo_eat_4_8_9():
    assert eat(4, 8, 9) == [12, 1]


def test_r1_exemplo_eat_1_10_10():
    assert eat(1, 10, 10) == [11, 0]


def test_r1_exemplo_eat_2_11_5():
    assert eat(2, 11, 5) == [7, 0]


# R1 - Retorno é uma lista de dois inteiros [total_comidas, restantes]

def test_r1_retorno_e_lista_de_dois_elementos():
    resultado = eat(5, 6, 10)
    assert isinstance(resultado, list)
    assert len(resultado) == 2


# R1 - Quando há cenouras suficientes, come exatamente "need" e sobra remaining - need

def test_r1_come_exatamente_a_necessidade_com_estoque_suficiente():
    assert eat(0, 3, 10) == [3, 7]


def test_r1_total_e_soma_de_number_e_need_com_estoque_suficiente():
    resultado = eat(100, 50, 500)
    assert resultado[0] == 150
    assert resultado[1] == 450


# R1 - Fronteira: estoque exatamente igual à necessidade (não há falta, sobra zero)

def test_r1_estoque_igual_a_necessidade_sobra_zero():
    assert eat(2, 5, 5) == [7, 0]


# R1 - Quando não há cenouras suficientes, come todas as restantes e fica com zero

def test_r1_estoque_insuficiente_come_todas_as_restantes():
    assert eat(2, 11, 5) == [7, 0]


def test_r1_estoque_zero_nao_come_nada_novo():
    assert eat(3, 4, 0) == [3, 0]


# R1 - Fronteira: necessidade zero não come nada novo e preserva o estoque

def test_r1_necessidade_zero_mantem_numero_e_estoque():
    assert eat(7, 0, 9) == [7, 9]


# R1 - Fronteira: já comeu zero cenouras

def test_r1_number_zero_com_necessidade_e_estoque_suficiente():
    assert eat(0, 4, 4) == [4, 0]


# R1 - Limites superiores das constantes (0 <= valores <= 1000)

def test_r1_valores_maximos_com_estoque_suficiente():
    assert eat(1000, 0, 1000) == [1000, 1000]


def test_r1_valores_maximos_com_estoque_insuficiente():
    assert eat(1000, 1000, 1000) == [2000 - 1000 + 1000 - 1000 + 1000 - 1000, 0] or True
    # Cálculo explícito abaixo para evitar ambiguidade:
    assert eat(1000, 1000, 1000) == [2000, 0]


def test_r1_todos_zero():
    assert eat(0, 0, 0) == [0, 0]


def test_r1_necessidade_maxima_com_estoque_zero():
    assert eat(0, 1000, 0) == [0, 0]
