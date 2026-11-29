import pytest
from alvo import eat


# R1: Regra principal da função.
# Se need <= remaining: come 'need' cenouras -> [number + need, remaining - need].
# Caso contrário: come todas as restantes -> [number + remaining, 0].


# ---------- Exemplos da docstring (R1) ----------

def test_r1_exemplo_eat_5_6_10():
    assert eat(5, 6, 10) == [11, 4]


def test_r1_exemplo_eat_4_8_9():
    assert eat(4, 8, 9) == [12, 1]


def test_r1_exemplo_eat_1_10_10():
    assert eat(1, 10, 10) == [11, 0]


def test_r1_exemplo_eat_2_11_5():
    assert eat(2, 11, 5) == [7, 0]


# ---------- Caminho if: need <= remaining (R1) ----------

def test_r1_ramo_if_need_menor_que_remaining():
    # need < remaining: sobra estoque positivo
    assert eat(3, 2, 10) == [5, 8]


def test_r1_ramo_if_need_igual_a_remaining_limite():
    # Limite: need == remaining -> entra no if, estoque zera
    assert eat(3, 10, 10) == [13, 0]


def test_r1_ramo_if_need_zero():
    # need = 0 -> nada é comido
    assert eat(7, 0, 5) == [7, 5]


def test_r1_ramo_if_need_zero_remaining_zero():
    # need = 0 e remaining = 0 -> limite inferior de ambos
    assert eat(0, 0, 0) == [0, 0]


def test_r1_ramo_if_need_um_remaining_um_limite():
    # Limite logo acima/igual ao mínimo positivo
    assert eat(0, 1, 1) == [1, 0]


def test_r1_ramo_if_number_zero():
    assert eat(0, 4, 9) == [4, 5]


# ---------- Caminho else: need > remaining (R1) ----------

def test_r1_ramo_else_need_um_acima_de_remaining_limite():
    # Limite: need = remaining + 1 -> entra no else
    assert eat(2, 6, 5) == [7, 0]


def test_r1_ramo_else_remaining_zero_need_positivo():
    # Sem estoque: come 0 extra, sobra 0
    assert eat(4, 3, 0) == [4, 0]


def test_r1_ramo_else_need_maximo_remaining_pequeno():
    assert eat(10, 1000, 1) == [11, 0]


def test_r1_ramo_else_need_maximo_remaining_zero():
    assert eat(0, 1000, 0) == [0, 0]


# ---------- Valores-limite dos domínios (constraints) ----------

def test_r1_limites_maximos_need_igual_remaining():
    # Limite superior: 1000 em todos os parâmetros, need == remaining
    assert eat(1000, 1000, 1000) == [2000, 0]


def test_r1_limites_maximos_need_menor_que_remaining():
    assert eat(1000, 999, 1000) == [1999, 1]


def test_r1_limites_maximos_need_maior_que_remaining():
    assert eat(1000, 1000, 999) == [1999, 0]


def test_r1_limites_minimos_todos_zero():
    assert eat(0, 0, 0) == [0, 0]


def test_r1_limites_number_maximo_need_zero():
    assert eat(1000, 0, 1000) == [1000, 1000]


# ---------- Invariantes observadas no comportamento atual (R1) ----------

def test_r1_retorno_e_lista_de_dois_elementos():
    resultado = eat(5, 6, 10)
    assert isinstance(resultado, list)
    assert len(resultado) == 2


def test_r1_soma_total_conservada_no_ramo_if():
    # Em need <= remaining: number + remaining == total_comido + sobra
    number, need, remaining = 5, 6, 10
    total, sobra = eat(number, need, remaining)
    assert total + sobra == number + remaining


def test_r1_soma_total_conservada_no_ramo_else():
    # Em need > remaining: total comido + sobra == number + remaining
    number, need, remaining = 2, 11, 5
    total, sobra = eat(number, need, remaining)
    assert total + sobra == number + remaining
