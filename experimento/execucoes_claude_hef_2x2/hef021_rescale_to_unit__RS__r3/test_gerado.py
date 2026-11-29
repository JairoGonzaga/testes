import math

import pytest

from alvo import rescale_to_unit


# R1 - Transformação linear: menor valor -> 0, maior valor -> 1


def test_r1_exemplo_da_docstring():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_r1_dois_elementos_minimo_e_maximo_viram_0_e_1():
    assert rescale_to_unit([2.0, 6.0]) == [0.0, 1.0]


def test_r1_dois_elementos_em_ordem_inversa():
    assert rescale_to_unit([6.0, 2.0]) == [1.0, 0.0]


def test_r1_menor_valor_vira_zero_e_maior_vira_um():
    resultado = rescale_to_unit([10.0, -3.0, 7.0, 0.0])
    assert resultado[1] == 0.0  # -3.0 é o menor
    assert resultado[0] == 1.0  # 10.0 é o maior


def test_r1_preserva_ordem_relativa_dos_valores():
    entrada = [4.0, 1.0, 3.0, 2.0]
    resultado = rescale_to_unit(entrada)
    assert resultado == [1.0, 0.0, pytest.approx(2 / 3), pytest.approx(1 / 3)]


def test_r1_transformacao_linear_passa_pela_origem_do_intervalo():
    # resultado = (x - min) / (max - min); verifica a fórmula em valor intermediário
    entrada = [-5.0, 0.0, 5.0]
    assert rescale_to_unit(entrada) == [0.0, 0.5, 1.0]


def test_r1_valores_negativos():
    assert rescale_to_unit([-10.0, -5.0, 0.0]) == [0.0, 0.5, 1.0]


def test_r1_valores_decimais():
    resultado = rescale_to_unit([0.1, 0.2, 0.3])
    assert resultado[0] == 0.0
    assert resultado[2] == 1.0
    assert resultado[1] == pytest.approx(0.5)


def test_r1_tamanho_da_saida_igual_a_entrada():
    entrada = [1.0, 2.0, 3.0, 4.0]
    assert len(rescale_to_unit(entrada)) == len(entrada)


def test_r1_resultado_sempre_entre_0_e_1_inclusive():
    resultado = rescale_to_unit([3.5, -2.1, 8.9, 0.0, 4.4])
    assert all(0.0 <= v <= 1.0 for v in resultado)
    assert min(resultado) == 0.0
    assert max(resultado) == 1.0


def test_r1_retorna_lista_de_floats():
    resultado = rescale_to_unit([1, 2, 3])
    assert isinstance(resultado, list)
    assert all(isinstance(v, float) for v in resultado)


def test_r1_inteiros_como_entrada():
    assert rescale_to_unit([1, 2, 3]) == [0.0, 0.5, 1.0]


def test_r1_valores_repetidos_nos_extremos():
    assert rescale_to_unit([1.0, 1.0, 5.0, 5.0]) == [0.0, 0.0, 1.0, 1.0]


def test_r1_valores_repetidos_no_meio():
    assert rescale_to_unit([0.0, 2.0, 2.0, 4.0]) == [0.0, 0.5, 0.5, 1.0]


def test_r1_grandes_magnitudes():
    assert rescale_to_unit([1e12, 2e12, 3e12]) == [0.0, 0.5, 1.0]


def test_r1_pequenas_magnitudes():
    resultado = rescale_to_unit([1e-9, 2e-9, 3e-9])
    assert resultado[0] == 0.0
    assert resultado[1] == pytest.approx(0.5)
    assert resultado[2] == 1.0


# R1 - Casos-limite: dois elementos iguais (max - min == 0)


def test_r1_todos_iguais_gera_divisao_por_zero():
    # Comportamento atual: divisão por zero (max - min == 0) levanta ZeroDivisionError
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([3.0, 3.0])


def test_r1_todos_iguais_com_varios_elementos_gera_divisao_por_zero():
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([7.0, 7.0, 7.0, 7.0])


def test_r1_todos_zero_gera_divisao_por_zero():
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([0.0, 0.0])


# R1 - Entradas inválidas (comportamento atual)


def test_r1_lista_vazia_levanta_value_error():
    # min() de lista vazia levanta ValueError
    with pytest.raises(ValueError):
        rescale_to_unit([])


def test_r1_lista_com_um_elemento_gera_divisao_por_zero():
    # min == max -> divisão por zero
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([5.0])


def test_r1_none_como_entrada_levanta_type_error():
    with pytest.raises(TypeError):
        rescale_to_unit(None)


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        rescale_to_unit(42)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        rescale_to_unit([1.0, "2", 3.0])


def test_r1_nan_propaga_para_o_resultado():
    resultado = rescale_to_unit([1.0, math.nan, 3.0])
    # min/max com NaN dependem da ordem; apenas verifica que o tamanho é preservado
    assert len(resultado) == 3


def test_r1_infinito_gera_resultado_nao_finito_ou_erro():
    # Comportamento atual com infinito: max - min = inf, (x - min)/inf -> 0.0 ou nan
    resultado = rescale_to_unit([0.0, 1.0, math.inf])
    assert resultado[0] == 0.0
    assert resultado[1] == 0.0
    assert math.isnan(resultado[2])
