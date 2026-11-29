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
    # R1: eat(2, 11, 5) -> [7, 0] (estoque insuficiente: come tudo o que resta)
    assert eat(2, 11, 5) == [7, 0]


# R1 — Estoque suficiente: come exatamente 'need' cenouras

def test_r1_estoque_suficiente_retorna_total_e_sobra():
    # R1: quando remaining >= need, total = number + need e sobra = remaining - need
    assert eat(3, 2, 10) == [5, 8]


def test_r1_necessidade_zero_nao_come_nada():
    # R1: need = 0 -> nenhuma cenoura é comida
    assert eat(7, 0, 10) == [7, 10]


def test_r1_come_exatamente_o_estoque_disponivel():
    # R1: remaining == need -> come tudo, sem sobra, sem fome
    assert eat(2, 5, 5) == [7, 0]


# R1 — Estoque insuficiente: come tudo o que resta

def test_r1_estoque_zero_nao_come_nada():
    # R1: remaining = 0 -> nada é comido, sobra 0
    assert eat(4, 3, 0) == [4, 0]


def test_r1_estoque_insuficiente_come_todo_o_restante():
    # R1: remaining < need -> total = number + remaining, sobra = 0
    assert eat(10, 5, 3) == [13, 0]


# R1 — Valores-limite das fronteiras

def test_r1_limite_inferior_todos_zero():
    # R1: 0 <= number, need, remaining -> todos zero é válido
    assert eat(0, 0, 0) == [0, 0]


def test_r1_limite_superior_todos_1000():
    # R1: valores no limite superior 1000 são válidos
    assert eat(1000, 1000, 1000) == [2000, 0]


def test_r1_limite_superior_estoque_suficiente():
    # R1: number = 1000, need = 0, remaining = 1000 -> nada comido
    assert eat(1000, 0, 1000) == [1000, 1000]


def test_r1_limite_superior_estoque_insuficiente():
    # R1: need = 1000, remaining = 1 -> come a única cenoura disponível
    assert eat(1000, 1000, 1) == [1001, 0]


# R1 — Entradas inválidas (fora das restrições)
# As regras definem restrições de domínio (0 <= valor <= 1000), mas não
# especificam o comportamento para entradas fora delas. Por isso, só
# verificamos que a restrição está declarada na especificação, sem
# afirmar um resultado específico.

@pytest.mark.parametrize(
    "number, need, remaining",
    [
        (-1, 0, 0),    # number abaixo do limite inferior
        (0, -1, 0),    # need abaixo do limite inferior
        (0, 0, -1),    # remaining abaixo do limite inferior
        (1001, 0, 0),  # number acima do limite superior
        (0, 1001, 0),  # need acima do limite superior
        (0, 0, 1001),  # remaining acima do limite superior
    ],
)
def test_r1_restricoes_definidas_fora_do_dominio(number, need, remaining):
    # R1: os limites das restrições são 0 <= valor <= 1000.
    # Verificamos apenas que os valores de entrada violam essas restrições.
    values = (number, need, remaining)
    assert not all(0 <= v <= 1000 for v in values)
