import pytest
from alvo import eat


# R1 — Exemplos da docstring

def test_r1_exemplo_eat_5_6_10():
    # R1: eat(5, 6, 10) -> [11, 4]
    assert eat(5, 6, 10) == [11, 4]


def test_r1_exemplo_eat_4_8_9():
    # R1: eat(4, 8, 9) -> [12, 1]
    assert eat(4, 8, 9) == [12, 1]


def test_r1_exemplo_eat_1_10_10():
    # R1: eat(1, 10, 10) -> [11, 0]
    assert eat(1, 10, 10) == [11, 0]


def test_r1_exemplo_eat_2_11_5():
    # R1: eat(2, 11, 5) -> [7, 0]
    assert eat(2, 11, 5) == [7, 0]


# R1 — Retorno é uma lista de dois elementos [total comido, restante]

def test_r1_retorno_tem_dois_elementos():
    # R1: o resultado é um array de [total de cenouras comidas, cenouras restantes]
    resultado = eat(3, 2, 10)
    assert isinstance(resultado, list)
    assert len(resultado) == 2


# R1 — Quando há cenouras suficientes, come exatamente "need"

def test_r1_come_exatamente_need_quando_ha_suficiente():
    # R1: remaining >= need -> total = number + need, sobra = remaining - need
    assert eat(0, 3, 10) == [3, 7]


def test_r1_remaining_igual_need_zera_estoque():
    # R1: fronteira remaining == need -> come tudo que precisava, sobra 0
    assert eat(5, 4, 4) == [9, 0]


# R1 — Quando não há cenouras suficientes, come todas as restantes e continua com fome

def test_r1_insuficiente_come_todas_restantes():
    # R1: remaining < need -> come todas as restantes, total = number + remaining, sobra 0
    assert eat(2, 11, 5) == [7, 0]


def test_r1_insuficiente_por_um():
    # R1: fronteira remaining = need - 1 -> come todas as restantes, sobra 0
    assert eat(1, 5, 4) == [5, 0]


# R1 — Casos-limite com zeros

def test_r1_need_zero_nao_come_nada():
    # R1: need = 0 -> nada é comido; total permanece number, sobra permanece remaining
    assert eat(7, 0, 9) == [7, 9]


def test_r1_remaining_zero_sem_estoque():
    # R1: remaining = 0 -> não há cenouras; come zero, total permanece number
    assert eat(6, 3, 0) == [6, 0]


def test_r1_number_zero_e_need_zero():
    # R1: tudo zero -> resultado [0, 0]
    assert eat(0, 0, 0) == [0, 0]


def test_r1_number_zero_com_estoque_e_need():
    # R1: number = 0 com estoque suficiente
    assert eat(0, 5, 5) == [5, 0]


# R1 — Valores-limite do intervalo permitido (0 <= x <= 1000)

def test_r1_valores_maximos_com_estoque_suficiente():
    # R1: limites superiores 1000 com estoque suficiente
    assert eat(1000, 1000, 1000) == [2000, 0]


def test_r1_valores_maximos_com_estoque_insuficiente():
    # R1: limite superior de need com estoque parcial
    assert eat(1000, 1000, 500) == [1500, 0]


def test_r1_valores_maximos_remaining_maior_que_need():
    # R1: remaining máximo com need pequeno
    assert eat(0, 1, 1000) == [1, 999]


def test_r1_number_maximo_need_zero():
    # R1: number máximo, need zero
    assert eat(1000, 0, 1000) == [1000, 1000]


def test_r1_number_maximo_remaining_zero():
    # R1: number máximo, sem estoque
    assert eat(1000, 500, 0) == [1000, 0]


# R1 — Invariantes: soma total de cenouras é conservada entre comidas e estoque

@pytest.mark.parametrize("number, need, remaining", [
    (5, 6, 10),
    (4, 8, 9),
    (1, 10, 10),
    (2, 11, 5),
    (0, 0, 0),
    (1000, 1000, 1000),
])
def test_r1_conservacao_de_cenouras(number, need, remaining):
    # R1: cenouras comidas nesta refeição + restantes = estoque inicial
    total, restante = eat(number, need, remaining)
    comidas_nesta_refeicao = total - number
    assert comidas_nesta_refeicao + restante == remaining
