import math
import pytest

from alvo import sum_squares


# ---------------------------------------------------------------------------
# R1 — Soma dos quadrados após arredondar cada elemento para cima (ceil)
# ---------------------------------------------------------------------------

def test_r1_exemplo_inteiros_1_2_3_resulta_14():
    # Exemplo da docstring: 1^2 + 2^2 + 3^2 = 14
    assert sum_squares([1, 2, 3]) == 14


def test_r1_exemplo_inteiros_1_4_9_resulta_98():
    # Exemplo da docstring: 1 + 16 + 81 = 98
    assert sum_squares([1, 4, 9]) == 98


def test_r1_exemplo_inteiros_1_3_5_7_resulta_84():
    # Exemplo da docstring: 1 + 9 + 25 + 49 = 84
    assert sum_squares([1, 3, 5, 7]) == 84


def test_r1_exemplo_decimais_1_4_4_2_0_resulta_29():
    # Exemplo da docstring: ceil -> [2, 5, 0] -> 4 + 25 + 0 = 29
    assert sum_squares([1.4, 4.2, 0]) == 29


def test_r1_exemplo_negativo_menos_2_4_1_1_resulta_6():
    # Exemplo da docstring: ceil(-2.4) = -2 -> 4 + 1 + 1 = 6
    assert sum_squares([-2.4, 1, 1]) == 6


# ---------------------------------------------------------------------------
# R1 — Caminhos e valores-limite do laço e do arredondamento
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_resulta_0():
    # Laço não executa; retorno é o valor inicial 0
    assert sum_squares([]) == 0


def test_r1_um_unico_elemento_inteiro():
    assert sum_squares([5]) == 25


def test_r1_um_unico_elemento_decimal_positivo():
    # ceil(0.5) = 1 -> 1
    assert sum_squares([0.5]) == 1


def test_r1_zero_inteiro_resulta_0():
    assert sum_squares([0]) == 0


def test_r1_zero_float_resulta_0():
    assert sum_squares([0.0]) == 0


def test_r1_ceil_de_inteiro_exato_nao_altera_valor():
    # Limite: valor já inteiro não deve ser incrementado
    assert sum_squares([2.0]) == 4


def test_r1_ceil_logo_acima_de_inteiro_arredonda_para_cima():
    # Limite: 2.000001 -> ceil = 3 -> 9
    assert sum_squares([2.000001]) == 9


def test_r1_ceil_logo_abaixo_de_inteiro_arredonda_para_cima():
    # Limite: 1.999999 -> ceil = 2 -> 4
    assert sum_squares([1.999999]) == 4


def test_r1_valor_pequeno_positivo_arredonda_para_1():
    # Limite inferior de positivos não-nulos: ceil(1e-9) = 1
    assert sum_squares([1e-9]) == 1


def test_r1_valor_pequeno_negativo_arredonda_para_zero():
    # ceil(-1e-9) = -0 -> quadrado 0
    assert sum_squares([-1e-9]) == 0


def test_r1_negativo_inteiro_mantem_valor():
    # ceil(-3) = -3 -> 9
    assert sum_squares([-3]) == 9


def test_r1_negativo_fracionario_arredonda_em_direcao_a_zero():
    # ceil(-1.5) = -1 -> 1
    assert sum_squares([-1.5]) == 1


def test_r1_negativo_limite_menos_1_5_e_menos_1():
    assert sum_squares([-1.0]) == 1


def test_r1_somente_negativos():
    # ceil(-2.4)=-2, ceil(-3.7)=-3 -> 4 + 9 = 13
    assert sum_squares([-2.4, -3.7]) == 13


def test_r1_mistura_positivos_e_negativos_com_cancelamento_de_sinal():
    # Quadrados eliminam o sinal: ceil(-2.2)=-2 -> 4; ceil(2.2)=3 -> 9
    assert sum_squares([-2.2, 2.2]) == 13


def test_r1_lista_com_duplicatas_soma_todas_as_ocorrencias():
    assert sum_squares([2, 2, 2]) == 12


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert sum_squares([3, 1, 2]) == sum_squares([1, 2, 3]) == 14


def test_r1_lista_grande_de_inteiros():
    lst = list(range(1, 101))
    assert sum_squares(lst) == sum(i * i for i in lst)


def test_r1_resultado_com_valores_grandes():
    assert sum_squares([1000]) == 1_000_000


# ---------------------------------------------------------------------------
# R1 — Tipos de entrada (comportamento atual com tipos numéricos variados)
# ---------------------------------------------------------------------------

def test_r1_tupla_como_iteravel_funciona():
    # O código itera sobre qualquer iterável
    assert sum_squares((1, 2, 3)) == 14


def test_r1_gerador_como_iteravel_funciona():
    assert sum_squares(x for x in [1, 2, 3]) == 14


def test_r1_booleanos_sao_tratados_como_inteiros():
    # math.ceil(True) = 1 -> 1; math.ceil(False) = 0 -> 0
    assert sum_squares([True, False, True]) == 2


def test_r1_fracao_de_numerador_zero():
    # Tipo Fraction também é suportado por math.ceil
    from fractions import Fraction
    assert sum_squares([Fraction(3, 2)]) == 4  # ceil(1.5)=2 -> 4


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: exceções propagadas)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares([1, "2", 3])


def test_r1_elemento_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares([1, None])


def test_r1_nan_levanta_value_error():
    # math.ceil(float('nan')) levanta ValueError
    with pytest.raises(ValueError):
        sum_squares([float("nan")])


def test_r1_infinito_positivo_levanta_overflow_error():
    # math.ceil(float('inf')) levanta OverflowError
    with pytest.raises(OverflowError):
        sum_squares([float("inf")])


def test_r1_infinito_negativo_levanta_overflow_error():
    with pytest.raises(OverflowError):
        sum_squares([float("-inf")])


def test_r1_numero_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares(5)
