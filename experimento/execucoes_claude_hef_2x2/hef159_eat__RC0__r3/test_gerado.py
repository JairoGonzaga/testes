import pytest
from alvo import eat


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_eat_5_6_10():
    assert eat(5, 6, 10) == [11, 4]


def test_r1_exemplo_eat_4_8_9():
    assert eat(4, 8, 9) == [12, 1]


def test_r1_exemplo_eat_1_10_10():
    assert eat(1, 10, 10) == [11, 0]


def test_r1_exemplo_eat_2_11_5():
    assert eat(2, 11, 5) == [7, 0]


# ---------------------------------------------------------------------------
# R1 — Ramo "need <= remaining" (come o necessário, sobra estoque)
# ---------------------------------------------------------------------------

def test_r1_ramo_suficiente_need_menor_que_remaining():
    assert eat(0, 1, 5) == [1, 4]


def test_r1_ramo_suficiente_need_igual_remaining():
    # Limite: need == remaining -> entra no primeiro ramo, sobra 0
    assert eat(3, 7, 7) == [10, 0]


def test_r1_ramo_suficiente_need_zero():
    # need = 0 com estoque disponível: nada é comido
    assert eat(5, 0, 10) == [5, 10]


def test_r1_ramo_suficiente_need_zero_remaining_zero():
    # Limite inferior de ambos: need == remaining == 0 -> primeiro ramo
    assert eat(0, 0, 0) == [0, 0]


def test_r1_ramo_suficiente_number_zero():
    assert eat(0, 4, 9) == [4, 5]


# ---------------------------------------------------------------------------
# R1 — Ramo "need > remaining" (come todo o estoque, continua com fome)
# ---------------------------------------------------------------------------

def test_r1_ramo_faltante_need_um_acima_de_remaining():
    # Limite: need == remaining + 1 -> entra no segundo ramo
    assert eat(2, 4, 3) == [5, 0]


def test_r1_ramo_faltante_remaining_zero_need_positivo():
    # Estoque vazio: não come nada além do que já tinha
    assert eat(6, 3, 0) == [6, 0]


def test_r1_ramo_faltante_need_maximo_remaining_zero():
    assert eat(10, 1000, 0) == [10, 0]


def test_r1_ramo_faltante_need_maior_que_remaining_com_number_alto():
    assert eat(900, 500, 100) == [1000, 0]


# ---------------------------------------------------------------------------
# R1 — Valores-limite dos extremos das constraints (0 e 1000)
# ---------------------------------------------------------------------------

def test_r1_limite_todos_zero():
    assert eat(0, 0, 0) == [0, 0]


def test_r1_limite_todos_maximos_need_igual_remaining():
    assert eat(1000, 1000, 1000) == [2000, 0]


def test_r1_limite_number_maximo_need_zero():
    assert eat(1000, 0, 1000) == [1000, 1000]


def test_r1_limite_need_maximo_remaining_maximo_sobra_zero():
    assert eat(0, 1000, 1000) == [1000, 0]


def test_r1_limite_need_maximo_remaining_insuficiente():
    assert eat(0, 1000, 999) == [999, 0]


def test_r1_limite_remaining_maximo_need_um():
    assert eat(0, 1, 1000) == [1, 999]


def test_r1_limite_number_maximo_remaining_zero():
    assert eat(1000, 500, 0) == [1000, 0]


# ---------------------------------------------------------------------------
# R1 — Invariantes observadas no código atual (fixação de comportamento)
# ---------------------------------------------------------------------------

def test_r1_retorna_lista_de_dois_elementos():
    resultado = eat(3, 2, 5)
    assert isinstance(resultado, list)
    assert len(resultado) == 2


def test_r1_soma_total_comido_quando_suficiente():
    # total = number + need, restante = remaining - need
    resultado = eat(7, 3, 20)
    assert resultado == [10, 17]


def test_r1_quando_faltante_total_igual_number_mais_remaining():
    resultado = eat(7, 30, 5)
    assert resultado == [12, 0]


# ---------------------------------------------------------------------------
# R1 — Entradas fora das constraints
# Os testes abaixo fixam o comportamento atual do código para entradas que a
# especificação não cobre. O código não valida argumentos, então a aritmética
# é aplicada diretamente.
# ---------------------------------------------------------------------------

def test_r1_entrada_negativa_need_fora_constraint_ramo_suficiente():
    # need negativo satisfaz need <= remaining, então é aritmética direta
    assert eat(5, -2, 10) == [3, 12]


def test_r1_entrada_negativa_remaining_fora_constraint_ramo_faltante():
    # need > remaining (negativo) -> segundo ramo, retorna remaining negativo
    assert eat(5, 1, -3) == [2, 0]


def test_r1_entrada_negativa_number_fora_constraint():
    assert eat(-4, 2, 5) == [-2, 3]


def test_r1_entrada_acima_do_maximo_need_fora_constraint():
    assert eat(0, 1001, 1000) == [1000, 0]


def test_r1_entrada_acima_do_maximo_remaining_fora_constraint():
    assert eat(0, 1, 1001) == [1, 1000]


def test_r1_entrada_acima_do_maximo_number_fora_constraint():
    assert eat(1001, 1, 5) == [1002, 4]
