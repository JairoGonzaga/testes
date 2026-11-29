import pytest
from alvo import order_by_points


# R1 — Ordenação ascendente pela soma dos dígitos (com sinal do primeiro dígito),
#      empates preservam a ordem original (sorted é estável).

def test_r1_exemplo_da_docstring():
    assert order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert order_by_points([]) == []


def test_r1_lista_unitaria_positiva():
    assert order_by_points([5]) == [5]


def test_r1_lista_unitaria_negativa():
    assert order_by_points([-7]) == [-7]


def test_r1_lista_unitaria_zero():
    assert order_by_points([0]) == [0]


def test_r1_retorna_nova_lista_e_nao_altera_a_original():
    entrada = [3, 1, 2]
    saida = order_by_points(entrada)
    assert saida == [1, 2, 3]
    assert entrada == [3, 1, 2]
    assert saida is not entrada


def test_r1_ordena_positivos_pela_soma_dos_digitos():
    # somas: 9->9, 18->9, 12->3, 3->3
    assert order_by_points([9, 18, 12, 3]) == [12, 3, 9, 18]


def test_r1_ordena_ascendente_por_soma_simples():
    # somas: 30->3, 21->3, 111->3, 1->1 ; ordem esperada: 1 primeiro
    assert order_by_points([30, 21, 111, 1]) == [1, 30, 21, 111]


# R1 (empates) — itens com a mesma soma mantêm a ordem do índice original.

def test_r1_empate_mantem_ordem_original_positivos():
    # 12 -> 3, 21 -> 3, 3 -> 3 : empate total, ordem preservada
    assert order_by_points([21, 12, 3]) == [21, 12, 3]


def test_r1_empate_mantem_ordem_original_invertida():
    assert order_by_points([3, 12, 21]) == [3, 12, 21]


def test_r1_empate_entre_positivo_e_negativo_respeita_indice():
    # soma(-3) = -3 ; soma(3)=3 : não é empate. Testa empate real:
    # soma(-12) = -1 + 2 = 1 ; soma(1) = 1 -> empate, ordem original
    assert order_by_points([1, -12]) == [1, -12]
    assert order_by_points([-12, 1]) == [-12, 1]


# Caminho: `if n < 0:` — ramo verdadeiro (negativo) e falso (não negativo).

def test_r1_ramo_negativo_usa_sinal_no_primeiro_digito():
    # digits_sum(-1) = -1
    assert order_by_points([-1]) == [-1]
    # digits_sum(-12) = -1 + 2 = 1 ; digits_sum(-11) = -1 + 1 = 0
    assert order_by_points([-12, -11]) == [-11, -12]


def test_r1_ramo_nao_negativo_sem_inversao_de_sinal():
    # digits_sum(1) = 1 ; digits_sum(11) = 2
    assert order_by_points([11, 1]) == [1, 11]


# Valor-limite em zero: n = 0 não cai no ramo negativo (0 < 0 é falso).

def test_r1_limite_zero_nao_e_negativo():
    # digits_sum(0) = 0 ; digits_sum(-1) = -1 ; digits_sum(1) = 1
    assert order_by_points([1, 0, -1]) == [-1, 0, 1]


def test_r1_limite_menos_um_e_o_primeiro_negativo():
    # digits_sum(-1) = -1 ; digits_sum(0) = 0 -> -1 antes de 0
    assert order_by_points([0, -1]) == [-1, 0]


# Caminho: negativos de um dígito e multidígito (conversão para str/int).

def test_r1_negativos_multidigito_ordenados_pela_soma_assinada():
    # digits_sum(-19) = -1+9 = 8 ; digits_sum(-28) = -2+8 = 6 ; digits_sum(-37) = -3+7 = 4
    assert order_by_points([-19, -28, -37]) == [-37, -28, -19]


def test_r1_negativo_com_soma_negativa_vem_antes():
    # digits_sum(-9) = -9 ; digits_sum(1) = 1
    assert order_by_points([1, -9]) == [-9, 1]


# Entradas com valores grandes e repetidos.

def test_r1_valores_repetidos_mantem_ordem_relativa():
    assert order_by_points([5, 5, 5]) == [5, 5, 5]


def test_r1_valores_grandes():
    # digits_sum(999) = 27 ; digits_sum(100) = 1 ; digits_sum(10) = 1
    assert order_by_points([999, 100, 10]) == [100, 10, 999]


# Entradas inválidas: o código não as trata explicitamente; fixa o comportamento atual.

def test_r1_entrada_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        order_by_points(None)


def test_r1_entrada_com_float_levanta_valueerror_ou_typeerror():
    # str(1.5) -> '1.5' -> int('.') levanta ValueError
    with pytest.raises(ValueError):
        order_by_points([1.5])
