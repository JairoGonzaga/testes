import pytest
from alvo import eat


# R1 — Comportamento principal: retorna [total comido, restante] conforme a docstring.

def test_r1_exemplo_5_6_10():
    # Exemplo da docstring: eat(5, 6, 10) -> [11, 4]
    assert eat(5, 6, 10) == [11, 4]


def test_r1_exemplo_4_8_9():
    # Exemplo da docstring: eat(4, 8, 9) -> [12, 1]
    assert eat(4, 8, 9) == [12, 1]


def test_r1_exemplo_1_10_10():
    # Exemplo da docstring: eat(1, 10, 10) -> [11, 0]
    assert eat(1, 10, 10) == [11, 0]


def test_r1_exemplo_2_11_5():
    # Exemplo da docstring: eat(2, 11, 5) -> [7, 0]
    assert eat(2, 11, 5) == [7, 0]


# R1 — Caminho "need <= remaining" (ramo if): come exatamente 'need' e sobra remaining - need.

def test_r1_ramo_if_need_menor_que_remaining():
    assert eat(3, 2, 10) == [5, 8]


def test_r1_ramo_if_need_zero():
    # need = 0 satisfaz need <= remaining; nada é comido.
    assert eat(7, 0, 10) == [7, 10]


def test_r1_ramo_if_number_zero():
    assert eat(0, 4, 9) == [4, 5]


def test_r1_ramo_if_tudo_zero():
    assert eat(0, 0, 0) == [0, 0]


# R2 — Limite de igualdade need == remaining: ramo "if" (need <= remaining), sobra 0 e não há fome extra.

def test_r2_limite_need_igual_remaining():
    # need == remaining cai no ramo if: total = number + need, restante = 0.
    assert eat(5, 6, 6) == [11, 0]


def test_r2_limite_need_igual_remaining_zero():
    assert eat(0, 0, 0) == [0, 0]


def test_r2_limite_need_igual_remaining_valor_1():
    assert eat(10, 1, 1) == [11, 0]


# R2 — Limite logo acima: need = remaining + 1 cai no ramo else (come tudo que resta).

def test_r2_limite_need_uma_unidade_acima_de_remaining():
    # need = remaining + 1 -> else: total = number + remaining, restante = 0.
    assert eat(5, 7, 6) == [11, 0]


def test_r2_limite_need_uma_unidade_acima_de_remaining_zero_estoque():
    assert eat(3, 1, 0) == [3, 0]


# R2 — Caminho else (need > remaining): come todo o estoque, fica com fome e restante 0.

def test_r2_ramo_else_estoque_insuficiente():
    assert eat(2, 11, 5) == [7, 0]


def test_r2_ramo_else_estoque_zero():
    # remaining = 0 e need > 0 -> else: nada é comido, restante 0.
    assert eat(4, 5, 0) == [4, 0]


def test_r2_ramo_else_number_zero():
    assert eat(0, 9, 3) == [3, 0]


def test_r2_ramo_else_valores_maximos():
    # need > remaining com extremos do domínio.
    assert eat(1000, 1000, 999) == [1999, 0]


# R3 — Valores-limite do domínio (0 e 1000) nas três variáveis.

def test_r3_dominio_minimo_todos_zero():
    assert eat(0, 0, 0) == [0, 0]


def test_r3_dominio_maximo_need_igual_remaining():
    assert eat(1000, 1000, 1000) == [2000, 0]


def test_r3_dominio_maximo_need_maior_que_remaining():
    assert eat(1000, 1000, 0) == [1000, 0]


def test_r3_dominio_maximo_remaining_suficiente():
    assert eat(0, 0, 1000) == [0, 1000]


def test_r3_dominio_maximo_need_menor_que_remaining():
    assert eat(1000, 1, 1000) == [1001, 999]


def test_r3_dominio_maximo_number_alto_need_zero():
    assert eat(1000, 0, 1000) == [1000, 1000]


# R3 — Entradas fora do domínio declarado (comportamento atual, sem validação explícita).

def test_r3_entrada_negativa_need_cai_no_ramo_if():
    # need negativo satisfaz need <= remaining; o código não valida domínio.
    assert eat(5, -2, 10) == [3, 12]


def test_r3_entrada_negativa_remaining_cai_no_ramo_else():
    # need > remaining negativo -> else: total = number + remaining, restante 0.
    assert eat(5, 1, -3) == [2, 0]


def test_r3_entrada_fora_do_limite_superior_number():
    assert eat(1001, 1, 5) == [1002, 4]


def test_r3_entrada_fora_do_limite_superior_need_e_remaining():
    assert eat(0, 1001, 1000) == [1000, 0]


# R3 — Tipos não inteiros: o código apenas aplica os operadores aritméticos.

def test_r3_tipo_float_ramo_if():
    assert eat(1.5, 2.0, 3.0) == [3.5, 1.0]


def test_r3_tipo_float_ramo_else():
    assert eat(1.5, 4.0, 3.0) == [4.5, 0]
