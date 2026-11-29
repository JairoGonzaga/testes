import math
import pytest

from alvo import sum_squares


# R1 — soma dos quadrados após arredondar cada elemento para cima (ceil)

# --- Exemplos da docstring ---

def test_r1_exemplo_inteiros_1_2_3():
    # 1 + 4 + 9 = 14
    assert sum_squares([1, 2, 3]) == 14


def test_r1_exemplo_inteiros_1_4_9():
    # 1 + 16 + 81 = 98
    assert sum_squares([1, 4, 9]) == 98


def test_r1_exemplo_inteiros_1_3_5_7():
    # 1 + 9 + 25 + 49 = 84
    assert sum_squares([1, 3, 5, 7]) == 84


def test_r1_exemplo_floats_com_zero():
    # ceil(1.4)=2 -> 4; ceil(4.2)=5 -> 25; ceil(0)=0 -> 0; total 29
    assert sum_squares([1.4, 4.2, 0]) == 29


def test_r1_exemplo_negativo_arredondado_para_cima():
    # ceil(-2.4)=-2 -> 4; ceil(1)=1 -> 1; ceil(1)=1 -> 1; total 6
    assert sum_squares([-2.4, 1, 1]) == 6


# --- Caminhos e valores-limite ---

def test_r1_lista_vazia_retorna_zero():
    # Laço não executa; retorno é o acumulador inicial 0
    assert sum_squares([]) == 0


def test_r1_um_unico_elemento_inteiro():
    assert sum_squares([5]) == 25


def test_r1_um_unico_elemento_zero():
    assert sum_squares([0]) == 0


def test_r1_um_unico_elemento_float_positivo_fracionario():
    # ceil(0.1)=1 -> 1
    assert sum_squares([0.1]) == 1


def test_r1_float_exatamente_inteiro_nao_sobe():
    # ceil(3.0)=3 -> 9 (limite: valor inteiro não é incrementado)
    assert sum_squares([3.0]) == 9


def test_r1_float_logo_acima_de_inteiro_sobe_um():
    # ceil(3.000001)=4 -> 16
    assert sum_squares([3.000001]) == 16


def test_r1_float_logo_abaixo_de_inteiro_arredonda_para_ele():
    # ceil(2.999999)=3 -> 9
    assert sum_squares([2.999999]) == 9


def test_r1_negativo_fracionario_arredonda_em_direcao_a_zero():
    # ceil(-0.5)=0 -> 0 (limite entre negativo e zero)
    assert sum_squares([-0.5]) == 0


def test_r1_negativo_inteiro_nao_muda():
    # ceil(-3)=-3 -> 9
    assert sum_squares([-3]) == 9


def test_r1_negativo_logo_abaixo_de_zero():
    # ceil(-0.0000001)=0 -> 0 (limite: -epsilon vira 0)
    assert sum_squares([-0.0000001]) == 0


def test_r1_negativo_logo_acima_de_menos_um():
    # ceil(-1.5)=-1 -> 1
    assert sum_squares([-1.5]) == 1


def test_r1_todos_negativos():
    # ceil(-1.2)=-1 -> 1; ceil(-2.7)=-2 -> 4; ceil(-3)=-3 -> 9; total 14
    assert sum_squares([-1.2, -2.7, -3]) == 14


def test_r1_mistura_positivos_negativos_e_zero():
    # ceil(2.1)=3 -> 9; ceil(-2.1)=-2 -> 4; ceil(0)=0 -> 0; total 13
    assert sum_squares([2.1, -2.1, 0]) == 13


def test_r1_lista_com_repeticoes_soma_todas():
    # 4 + 4 + 4 = 12
    assert sum_squares([2, 2, 2]) == 12


def test_r1_ordem_nao_altera_resultado():
    assert sum_squares([1, 2, 3]) == sum_squares([3, 2, 1])


def test_r1_valores_grandes_inteiros():
    # 1000^2 = 1000000
    assert sum_squares([1000]) == 1000000


def test_r1_float_grande_fracionario():
    # ceil(999.5)=1000 -> 1000000
    assert sum_squares([999.5]) == 1000000


def test_r1_resultado_e_inteiro_para_entradas_floats():
    # math.ceil retorna int; o acumulador resulta em int
    resultado = sum_squares([1.5, 2.5])
    assert isinstance(resultado, int)
    assert resultado == 4 + 9


def test_r1_tupla_como_iteravel_funciona():
    # O código itera sobre qualquer iterável numérico
    assert sum_squares((1, 2, 3)) == 14


def test_r1_gerador_como_iteravel_funciona():
    assert sum_squares(x for x in [1, 2, 3]) == 14


# --- Entradas inválidas ---

def test_r1_none_levanta_type_error():
    # iterar sobre None não é suportado
    with pytest.raises(TypeError):
        sum_squares(None)


def test_r1_escalar_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares(5)


def test_r1_elemento_nao_numerico_levanta_type_error():
    # math.ceil("a") -> TypeError
    with pytest.raises(TypeError):
        sum_squares([1, "a", 3])


def test_r1_elemento_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares([1, None])


def test_r1_nan_levanta_value_error():
    # math.ceil(float('nan')) -> ValueError
    with pytest.raises(ValueError):
        sum_squares([float("nan")])


def test_r1_infinito_levanta_overflow_error():
    # math.ceil(float('inf')) -> OverflowError
    with pytest.raises(OverflowError):
        sum_squares([float("inf")])


def test_r1_infinito_negativo_levanta_overflow_error():
    with pytest.raises(OverflowError):
        sum_squares([float("-inf")])
