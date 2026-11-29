import math

import pytest

from alvo import sum_squares


# ---------------------------------------------------------------------------
# R1 - Soma dos quadrados após arredondar cada elemento para cima (ceil)
# ---------------------------------------------------------------------------

# Exemplos da docstring (valores de referência do comportamento atual)

def test_r1_exemplo_inteiros_1_2_3():
    # 1^2 + 2^2 + 3^2 = 14
    assert sum_squares([1, 2, 3]) == 14


def test_r1_exemplo_inteiros_1_4_9():
    # 1 + 16 + 81 = 98
    assert sum_squares([1, 4, 9]) == 98


def test_r1_exemplo_inteiros_1_3_5_7():
    # 1 + 9 + 25 + 49 = 84
    assert sum_squares([1, 3, 5, 7]) == 84


def test_r1_exemplo_decimais_positivos_com_zero():
    # ceil(1.4)=2 -> 4; ceil(4.2)=5 -> 25; ceil(0)=0 -> 0; total 29
    assert sum_squares([1.4, 4.2, 0]) == 29


def test_r1_exemplo_negativo_com_decimal():
    # ceil(-2.4)=-2 -> 4; ceil(1)=1 -> 1; ceil(1)=1 -> 1; total 6
    assert sum_squares([-2.4, 1, 1]) == 6


# Caminhos e valores-limite do laço e do arredondamento

def test_r1_lista_vazia_retorna_zero():
    # Laço não executa: o acumulador permanece 0 (int)
    assert sum_squares([]) == 0


def test_r1_lista_vazia_retorna_inteiro_zero():
    result = sum_squares([])
    assert result == 0
    assert isinstance(result, int)


def test_r1_um_unico_elemento_inteiro():
    assert sum_squares([5]) == 25


def test_r1_um_unico_elemento_zero():
    assert sum_squares([0]) == 0


def test_r1_elemento_zero_contribui_zero():
    assert sum_squares([0, 0, 0]) == 0


def test_r1_arredondamento_limite_inferior_inteiro_exato():
    # ceil(2.0) == 2 -> 4 (inteiro exato não é arredondado para cima)
    assert sum_squares([2.0]) == 4


def test_r1_arredondamento_logo_acima_de_inteiro():
    # ceil(2.000001) == 3 -> 9
    assert sum_squares([2.000001]) == 9


def test_r1_arredondamento_fracao_pequena_positiva():
    # ceil(0.1) == 1 -> 1
    assert sum_squares([0.1]) == 1


def test_r1_arredondamento_fracao_pequena_negativa():
    # ceil(-0.1) == 0 -> 0 (arredonda em direção a zero para negativos)
    assert sum_squares([-0.1]) == 0


def test_r1_arredondamento_negativo_inteiro_exato():
    # ceil(-2.0) == -2 -> 4
    assert sum_squares([-2.0]) == 4


def test_r1_arredondamento_negativo_fracionario():
    # ceil(-2.5) == -2 -> 4
    assert sum_squares([-2.5]) == 4


def test_r1_negativos_e_positivos_misturados():
    # ceil(-1.5)=-1 -> 1; ceil(1.5)=2 -> 4; total 5
    assert sum_squares([-1.5, 1.5]) == 5


def test_r1_somente_negativos():
    # ceil(-3)=-3 -> 9; ceil(-1.2)=-1 -> 1; total 10
    assert sum_squares([-3, -1.2]) == 10


def test_r1_valores_repetidos_sao_somados():
    assert sum_squares([2, 2, 2]) == 12


def test_r1_ordem_nao_altera_resultado():
    assert sum_squares([3, 1, 2]) == sum_squares([1, 2, 3]) == 14


def test_r1_grande_quantidade_de_elementos():
    # 100 vezes o valor 1 -> 100
    assert sum_squares([1] * 100) == 100


def test_r1_valores_grandes_inteiros():
    assert sum_squares([1000]) == 1_000_000


def test_r1_float_pequeno_positivo_muito_perto_de_zero():
    # ceil(1e-9) == 1 -> 1
    assert sum_squares([1e-9]) == 1


# Tipos de entrada

def test_r1_aceita_tupla_iteravel():
    # Código itera sobre qualquer iterável numérico
    assert sum_squares((1, 2, 3)) == 14


def test_r1_aceita_gerador():
    assert sum_squares(x for x in [1, 2, 3]) == 14


def test_r1_retorno_para_lista_com_floats_e_inteiros():
    result = sum_squares([1.4, 4.2, 0])
    assert result == 29


# Entradas inválidas (comportamento atual: propaga exceção nativa)

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares([1, "2", 3])


def test_r1_elemento_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares([1, None])


def test_r1_entrada_inteiro_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares(5)


def test_r1_elemento_nan_propaga_para_resultado():
    # math.ceil(nan) levanta ValueError
    with pytest.raises(ValueError):
        sum_squares([float("nan")])


def test_r1_elemento_infinito_levanta_overflow_error():
    # math.ceil(inf) levanta OverflowError
    with pytest.raises(OverflowError):
        sum_squares([float("inf")])
