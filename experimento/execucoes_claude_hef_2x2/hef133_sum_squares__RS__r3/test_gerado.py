import math

import pytest

from alvo import sum_squares


# ---------------------------------------------------------------------------
# R1 — Soma dos quadrados após arredondar cada elemento para cima (ceil).
# ---------------------------------------------------------------------------

# Exemplos da docstring (valores esperados conforme o código atual)

def test_r1_exemplo_inteiros_1_2_3():
    # ceil(1)^2 + ceil(2)^2 + ceil(3)^2 = 1 + 4 + 9 = 14
    assert sum_squares([1, 2, 3]) == 14


def test_r1_exemplo_inteiros_1_4_9():
    # 1 + 16 + 81 = 98
    assert sum_squares([1, 4, 9]) == 98


def test_r1_exemplo_inteiros_1_3_5_7():
    # 1 + 9 + 25 + 49 = 84
    assert sum_squares([1, 3, 5, 7]) == 84


def test_r1_exemplo_decimais_positivos_e_zero():
    # ceil(1.4)=2 -> 4; ceil(4.2)=5 -> 25; ceil(0)=0 -> 0; total 29
    assert sum_squares([1.4, 4.2, 0]) == 29


def test_r1_exemplo_negativo_fracionario():
    # ceil(-2.4) = -2 -> 4; ceil(1)=1 -> 1; ceil(1)=1 -> 1; total 6
    assert sum_squares([-2.4, 1, 1]) == 6


# ---------------------------------------------------------------------------
# R1 — Caminhos e valores-limite do arredondamento para cima
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    # Laço não executa: o acumulador permanece 0 (inteiro)
    assert sum_squares([]) == 0


def test_r1_lista_com_um_inteiro_positivo():
    assert sum_squares([5]) == 25


def test_r1_lista_com_um_inteiro_negativo():
    # ceil(-3) = -3; (-3)^2 = 9
    assert sum_squares([-3]) == 9


def test_r1_zero_isolado():
    assert sum_squares([0]) == 0


def test_r1_lista_so_com_zeros():
    assert sum_squares([0, 0, 0]) == 0


def test_r1_fracao_pequena_positiva_arredonda_para_cima():
    # ceil(0.1) = 1 -> 1
    assert sum_squares([0.1]) == 1


def test_r1_fracao_pequena_negativa_arredonda_para_cima_em_direcao_a_zero():
    # ceil(-0.1) = 0 (ceil vai em direção a +inf) -> 0
    assert sum_squares([-0.1]) == 0


def test_r1_valor_inteiro_exato_nao_e_alterado_pelo_ceil():
    # ceil(2.0) = 2 -> 4
    assert sum_squares([2.0]) == 4


def test_r1_inteiro_menos_epsilon_arredonda_para_o_inteiro():
    # ceil(2.999999) = 3 -> 9
    assert sum_squares([2.999999]) == 9


def test_r1_inteiro_mais_epsilon_arredonda_para_o_proximo():
    # ceil(3.000001) = 4 -> 16
    assert sum_squares([3.000001]) == 16


def test_r1_negativo_inteiro_exato():
    # ceil(-2.0) = -2 -> 4
    assert sum_squares([-2.0]) == 4


def test_r1_negativo_logo_abaixo_de_inteiro():
    # ceil(-2.999) = -2 -> 4
    assert sum_squares([-2.999]) == 4


def test_r1_negativo_logo_acima_de_inteiro():
    # ceil(-2.001) = -2 -> 4
    assert sum_squares([-2.001]) == 4


def test_r1_mistura_de_sinais_e_fracoes():
    # ceil(-1.5)=-1 ->1; ceil(1.5)=2 ->4; ceil(-0.5)=0 ->0; ceil(0.5)=1 ->1; total 6
    assert sum_squares([-1.5, 1.5, -0.5, 0.5]) == 6


def test_r1_elementos_repetidos_sao_somados_cada_um():
    # ceil(1.2)=2 -> 4, somado 3 vezes = 12
    assert sum_squares([1.2, 1.2, 1.2]) == 12


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert sum_squares([3, 1, 2]) == sum_squares([1, 2, 3]) == 14


def test_r1_lista_grande_de_inteiros():
    # soma de k^2 para k=1..10 = 385
    assert sum_squares(list(range(1, 11))) == 385


def test_r1_valor_grande_inteiro():
    assert sum_squares([1000]) == 1_000_000


def test_r1_resultado_do_tipo_numerico_com_entrada_inteira():
    result = sum_squares([1, 2])
    assert result == 5
    assert isinstance(result, int)


def test_r1_resultado_com_decimais_coincide_com_ceil_manual():
    values = [1.1, -2.7, 0.0, 3.5]
    expected = sum(math.ceil(v) ** 2 for v in values)
    assert sum_squares(values) == expected


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: propagação de exceções)
# ---------------------------------------------------------------------------

def test_r1_none_levanta_type_error():
    # Iterar sobre None levanta TypeError
    with pytest.raises(TypeError):
        sum_squares(None)


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares(5)


def test_r1_elemento_nao_numerico_levanta_type_error():
    # math.ceil('a') levanta TypeError
    with pytest.raises(TypeError):
        sum_squares(["a"])


def test_r1_elemento_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares([1, None, 2])


def test_r1_nan_levanta_value_error():
    # math.ceil(float('nan')) levanta ValueError
    with pytest.raises(ValueError):
        sum_squares([float("nan")])


def test_r1_infinito_levanta_overflow_error():
    # math.ceil(float('inf')) levanta OverflowError
    with pytest.raises(OverflowError):
        sum_squares([float("inf")])


def test_r1_infinito_negativo_levanta_overflow_error():
    with pytest.raises(OverflowError):
        sum_squares([float("-inf")])


def test_r1_string_como_entrada_levanta_type_error():
    # Itera caractere a caractere; math.ceil('a') -> TypeError
    with pytest.raises(TypeError):
        sum_squares("abc")
