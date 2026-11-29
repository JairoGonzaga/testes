import pytest
from alvo import eat


# R1 - Comportamento principal da docstring (exemplos oficiais)

def test_r1_exemplo_eat_5_6_10():
    assert eat(5, 6, 10) == [11, 4]


def test_r1_exemplo_eat_4_8_9():
    assert eat(4, 8, 9) == [12, 1]


def test_r1_exemplo_eat_1_10_10():
    assert eat(1, 10, 10) == [11, 0]


def test_r1_exemplo_eat_2_11_5():
    assert eat(2, 11, 5) == [7, 0]


# R1 - Caminho "need <= remaining" (fronteiras da comparação)

def test_r1_need_menor_que_remaining():
    assert eat(3, 2, 10) == [5, 8]


def test_r1_need_igual_a_remaining_retorna_zero_restante():
    # Limite: need == remaining -> come tudo, sem fome
    assert eat(3, 7, 7) == [10, 0]


def test_r1_need_um_acima_de_remaining_entra_no_else():
    # Limite logo acima: need == remaining + 1 -> else
    assert eat(3, 8, 7) == [10, 0]


# R1 - Caminho "else" (estoque insuficiente)

def test_r1_estoque_insuficiente_come_todo_o_estoque():
    assert eat(10, 5, 3) == [13, 0]


def test_r1_estoque_zero_nao_come_nada():
    assert eat(10, 5, 0) == [10, 0]


def test_r1_estoque_insuficiente_mantem_number_original():
    assert eat(0, 5, 2) == [2, 0]


# R1 - Casos de limite dos domínios (0 e 1000)

def test_r1_todos_zero():
    assert eat(0, 0, 0) == [0, 0]


def test_r1_need_zero_nao_altera_number_nem_remaining():
    assert eat(7, 0, 9) == [7, 9]


def test_r1_need_zero_com_remaining_zero():
    assert eat(1000, 0, 0) == [1000, 0]


def test_r1_number_zero_need_igual_remaining():
    assert eat(0, 4, 4) == [4, 0]


def test_r1_valores_maximos_need_menor_que_remaining():
    assert eat(1000, 999, 1000) == [1999, 1]


def test_r1_valores_maximos_need_igual_remaining():
    assert eat(1000, 1000, 1000) == [2000, 0]


def test_r1_valores_maximos_estoque_insuficiente():
    assert eat(1000, 1000, 999) == [1999, 0]


def test_r1_need_maximo_com_estoque_zero():
    assert eat(0, 1000, 0) == [0, 0]


# R1 - Entradas fora do domínio declarado (comportamento atual, sem validação)

def test_r1_number_negativo_nao_e_validado():
    # Fora da constraint: o código apenas soma; fixa o comportamento atual
    assert eat(-1, 3, 10) == [2, 7]


def test_r1_need_negativo_nao_e_validado():
    # need < 0 satisfaz need <= remaining e devolve remaining - need
    assert eat(5, -2, 10) == [3, 12]


def test_r1_remaining_negativo_entra_no_else():
    # need > remaining (negativo): else devolve [number + remaining, 0]
    assert eat(5, 1, -3) == [2, 0]


def test_r1_entradas_nao_inteiras_float_preservam_tipo():
    # Sem validação de tipo: floats passam pela mesma lógica
    assert eat(2.5, 1.5, 4.0) == [4.0, 2.5]


def test_r1_entradas_invalidas_tipo_string_levanta_erro():
    # Sem validação de tipo: operação aritmética com str falha
    with pytest.raises(TypeError):
        eat("5", 6, 10)


def test_r1_entradas_none_levanta_erro():
    with pytest.raises(TypeError):
        eat(None, 6, 10)
