import pytest
from alvo import order_by_points


# R1 - Ordenação ascendente pela soma dos dígitos (com sinal tratado no primeiro dígito),
# empate preserva a ordem original (sorted é estável).

def test_r1_exemplo_da_docstring():
    assert order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert order_by_points([]) == []


def test_r1_lista_com_um_elemento():
    assert order_by_points([7]) == [7]


def test_r1_lista_com_um_elemento_negativo():
    assert order_by_points([-7]) == [-7]


def test_r1_ordenacao_por_soma_de_digitos_positivos():
    # somas: 123->6, 45->9, 9->9, 1000->1
    assert order_by_points([123, 45, 9, 1000]) == [1000, 123, 45, 9]


def test_r1_nao_modifica_lista_original():
    entrada = [3, 1, 2]
    order_by_points(entrada)
    assert entrada == [3, 1, 2]


def test_r1_retorna_nova_lista():
    entrada = [3, 1, 2]
    resultado = order_by_points(entrada)
    assert resultado is not entrada


# R1 - Empates: ordem original preservada (estabilidade)

def test_r1_empate_preserva_ordem_original():
    # 12 -> 3, 21 -> 3, 3 -> 3
    assert order_by_points([21, 12, 3]) == [21, 12, 3]


def test_r1_empate_preserva_ordem_original_inversa():
    assert order_by_points([3, 12, 21]) == [3, 12, 21]


def test_r1_elementos_iguais_mantidos():
    assert order_by_points([5, 5, 5]) == [5, 5, 5]


# Caminho: n < 0 (ramo do if que inverte o sinal e marca neg = -1)

def test_r1_negativo_usa_valor_absoluto_com_sinal_no_primeiro_digito():
    # -12: primeiro digito 1 -> -1, segundo 2 -> soma = 1
    # 11: soma 2 ; -1: soma -1 ; 1: soma 1
    assert order_by_points([11, -12]) == [-12, 11]


def test_r1_negativo_de_um_digito():
    # -1 -> soma -1 ; 1 -> soma 1
    assert order_by_points([1, -1]) == [-1, 1]


def test_r1_negativos_com_mesma_soma_preservam_ordem():
    # -1 e -10: somas -1 e -1 (primeiro digito negativo, segundo 0)
    assert order_by_points([-1, -10]) == [-1, -10]
    assert order_by_points([-10, -1]) == [-10, -1]


# Caminho: n >= 0 (ramo implícito do if, neg permanece 1)

def test_r1_zero_isolado():
    assert order_by_points([0]) == [0]


def test_r1_zero_no_meio_de_positivos():
    # soma de 0 é 0, menor que 1 e 2
    assert order_by_points([2, 0, 1]) == [0, 1, 2]


def test_r1_limite_entre_positivo_e_negativo_de_mesma_magnitude():
    # 1 -> soma 1 ; -1 -> soma -1 : negativo vem antes
    assert order_by_points([1, -1]) == [-1, 1]


# Caminho: conversão str/int de cada dígito (laço de compreensão)

def test_r1_numero_multidigito_soma_correta():
    # 999 -> 27 ; 19 -> 10 ; 100 -> 1
    assert order_by_points([999, 19, 100]) == [100, 19, 999]


def test_r1_numero_grande():
    # 9876543210 -> 45 ; 1000000000 -> 1
    assert order_by_points([9876543210, 1000000000]) == [1000000000, 9876543210]


# Caminho: n[0] * neg com neg = -1 e n[0] = 0 (zero como primeiro dígito de negativo)

def test_r1_negativo_com_primeiro_digito_zero_nao_ocorre_mas_zero_sozinho():
    # -0 em Python é 0; garante comportamento de zero puro
    assert order_by_points([0, 0]) == [0, 0]


# Entradas com tipos não inteiros: comportamento atual não é especificado,
# registrado aqui para fixar o comportamento observado em produção.

def test_r1_float_positivo_com_parte_fracionaria_levanta_value_error():
    # str(1.5) inclui '.', int('.') levanta ValueError
    with pytest.raises(ValueError):
        order_by_points([1.5])


def test_r1_float_inteiro_levanta_value_error():
    # str(2.0) = '2.0' -> int('.') falha
    with pytest.raises(ValueError):
        order_by_points([2.0])


def test_r1_string_numerica_levanta_type_error_no_if_de_comparacao():
    # '12' < 0 levanta TypeError em Python 3
    with pytest.raises(TypeError):
        order_by_points(["12"])


def test_r1_none_na_lista_levanta_type_error():
    with pytest.raises(TypeError):
        order_by_points([None])


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        order_by_points(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        order_by_points(123)
