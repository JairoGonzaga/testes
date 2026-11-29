import pytest
from alvo import eat


# R1 - Exemplos da docstring

def test_r1_exemplo_eat_5_6_10():
    assert eat(5, 6, 10) == [11, 4]


def test_r1_exemplo_eat_4_8_9():
    assert eat(4, 8, 9) == [12, 1]


def test_r1_exemplo_eat_1_10_10():
    assert eat(1, 10, 10) == [11, 0]


def test_r1_exemplo_eat_2_11_5():
    assert eat(2, 11, 5) == [7, 0]


# R1 - Caminho "need <= remaining" (come o necessario e sobram cenouras)

def test_r1_need_menor_que_remaining_retorna_soma_e_sobra():
    assert eat(3, 2, 10) == [5, 8]


def test_r1_need_zero_nao_come_nada_e_mantem_estoque():
    assert eat(7, 0, 9) == [7, 9]


def test_r1_number_zero_need_positivo_suficiente():
    assert eat(0, 4, 4) == [4, 0]


def test_r1_resultado_e_lista():
    resultado = eat(1, 1, 2)
    assert isinstance(resultado, list)
    assert len(resultado) == 2


# R1 - Valores-limite de need == remaining (fronteira do if)

def test_r1_limite_need_igual_remaining_zera_estoque():
    assert eat(5, 10, 10) == [15, 0]


def test_r1_limite_need_igual_remaining_zero():
    assert eat(5, 0, 0) == [5, 0]


def test_r1_limite_need_igual_remaining_um():
    assert eat(0, 1, 1) == [1, 0]


# R1 - Valores-limite de need == remaining + 1 (lado else)

def test_r1_limite_need_um_acima_de_remaining_entra_no_else():
    assert eat(5, 11, 10) == [15, 0]


def test_r1_limite_need_um_acima_de_remaining_zero():
    assert eat(5, 1, 0) == [5, 0]


def test_r1_limite_need_um_acima_de_remaining_um():
    assert eat(0, 2, 1) == [1, 0]


# R1 - Caminho else: estoque insuficiente, come tudo que resta e continua com fome

def test_r1_estoque_insuficiente_come_todo_remaining():
    assert eat(2, 11, 5) == [7, 0]


def test_r1_estoque_zero_nao_come_nada():
    assert eat(4, 5, 0) == [4, 0]


def test_r1_estoque_insuficiente_com_number_zero():
    assert eat(0, 100, 30) == [30, 0]


def test_r1_estoque_insuficiente_retorno_sobra_sempre_zero():
    _, sobra = eat(1, 999, 500)
    assert sobra == 0


# R1 - Limites de faixa das constantes (0 e 1000)

def test_r1_limites_inferiores_todos_zero():
    assert eat(0, 0, 0) == [0, 0]


def test_r1_limites_superiores_need_igual_remaining_1000():
    assert eat(0, 1000, 1000) == [1000, 0]


def test_r1_limites_superiores_number_1000_need_zero():
    assert eat(1000, 0, 1000) == [1000, 1000]


def test_r1_limites_superiores_soma_1000_mais_1000():
    assert eat(1000, 1000, 1000) == [2000, 0]


def test_r1_limites_superiores_estoque_insuficiente_1000():
    assert eat(1000, 1000, 999) == [1999, 0]


def test_r1_limite_need_maximo_com_estoque_maximo_sobra_zero_quando_nao_resta():
    assert eat(500, 1000, 999) == [1499, 0]


# R1 - Entradas fora das restricoes (comportamento atual do codigo, sem validacao)

def test_r1_entrada_negativa_need_mantem_comportamento_atual():
    assert eat(5, -2, 10) == [3, 12]


def test_r1_entrada_negativa_remaining_entra_no_else():
    assert eat(5, 3, -1) == [4, 0]


def test_r1_entrada_negativa_number_nao_e_validada():
    assert eat(-5, 2, 10) == [-3, 8]


def test_r1_entrada_acima_do_limite_nao_e_validada():
    assert eat(1001, 1, 1) == [1002, 0]


def test_r1_entrada_nao_inteira_float_mantem_tipo_do_calculo():
    assert eat(1.5, 2.0, 5.0) == [3.5, 3.0]


def test_r1_entrada_tipo_invalido_levanta_erro():
    with pytest.raises(TypeError):
        eat("5", 2, 10)
