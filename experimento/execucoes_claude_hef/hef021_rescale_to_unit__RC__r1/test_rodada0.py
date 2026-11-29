import math

import pytest

from alvo import rescale_to_unit


# R1 — Reescala linear: menor valor vira 0.0, maior vira 1.0.


def test_r1_exemplo_da_docstring():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_r1_retorna_lista_nova_de_mesmo_tamanho():
    entrada = [1.0, 2.0, 3.0]
    saida = rescale_to_unit(entrada)
    assert isinstance(saida, list)
    assert len(saida) == len(entrada)
    assert saida is not entrada


def test_r1_nao_modifica_lista_de_entrada():
    entrada = [3.0, 1.0, 2.0]
    copia = list(entrada)
    rescale_to_unit(entrada)
    assert entrada == copia


def test_r1_minimo_vira_zero_e_maximo_vira_um():
    saida = rescale_to_unit([10.0, 20.0, 30.0])
    assert saida[0] == 0.0
    assert saida[-1] == 1.0


def test_r1_dois_elementos_minimo_e_maximo():
    assert rescale_to_unit([2.0, 5.0]) == [0.0, 1.0]


def test_r1_dois_elementos_ordem_invertida():
    assert rescale_to_unit([5.0, 2.0]) == [1.0, 0.0]


def test_r1_ordem_preservada_nas_posicoes():
    # Posições relativas são mantidas: o maior permanece no mesmo índice.
    saida = rescale_to_unit([4.0, 1.0, 3.0, 2.0])
    assert saida == [1.0, 0.0, 2.0 / 3.0, 1.0 / 3.0]


def test_r1_maximo_no_inicio_e_minimo_no_fim():
    assert rescale_to_unit([9.0, 5.0, 1.0]) == [1.0, 0.5, 0.0]


def test_r1_valores_repetidos_no_minimo_e_maximo():
    # Mínimo e máximo aparecem mais de uma vez: todos os repetidos seguem a regra.
    assert rescale_to_unit([1.0, 3.0, 1.0, 3.0]) == [0.0, 1.0, 0.0, 1.0]


def test_r1_valores_intermediarios_repetidos():
    assert rescale_to_unit([0.0, 2.0, 2.0, 4.0]) == [0.0, 0.5, 0.5, 1.0]


def test_r1_numeros_negativos():
    assert rescale_to_unit([-3.0, -1.0, 1.0]) == [0.0, 0.5, 1.0]


def test_r1_faixa_totalmente_negativa():
    assert rescale_to_unit([-10.0, -5.0, -2.0]) == [0.0, 0.625, 1.0]


def test_r1_faixa_cruzando_zero():
    assert rescale_to_unit([-2.0, 0.0, 2.0]) == [0.0, 0.5, 1.0]


def test_r1_inteiros_sao_aceitos_e_convertidos_para_float():
    saida = rescale_to_unit([1, 2, 3])
    assert saida == [0.0, 0.5, 1.0]
    assert all(isinstance(x, float) for x in saida)


def test_r1_mistura_de_inteiros_e_floats():
    assert rescale_to_unit([1, 2.5, 4]) == [0.0, 0.5, 1.0]


def test_r1_escala_grande():
    saida = rescale_to_unit([0.0, 1e6, 2e6])
    assert saida == [0.0, 0.5, 1.0]


def test_r1_escala_pequena():
    saida = rescale_to_unit([1e-6, 2e-6, 3e-6])
    assert saida[0] == 0.0
    assert saida[-1] == 1.0
    assert math.isclose(saida[1], 0.5, rel_tol=1e-9)


def test_r1_valores_intermediarios_proporcionais():
    saida = rescale_to_unit([0.0, 1.0, 4.0, 10.0])
    assert saida == [0.0, 0.1, 0.4, 1.0]


# R2 — Lista com ao menos dois elementos (pré-condição da especificação).
# Com um único elemento, máximo == mínimo e a divisão por zero é levantada.


def test_r2_lista_vazia_levanta_erro_em_min():
    with pytest.raises(ValueError):
        rescale_to_unit([])


def test_r2_um_elemento_levanta_divisao_por_zero():
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([5.0])


def test_r2_todos_iguais_levanta_divisao_por_zero():
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([2.0, 2.0, 2.0])


def test_r2_dois_elementos_iguais_levanta_divisao_por_zero():
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([7.0, 7.0])


def test_r2_limite_minimo_de_dois_elementos_distintos_funciona():
    # Limite inferior válido: exatamente dois elementos distintos.
    assert rescale_to_unit([0.0, 1.0]) == [0.0, 1.0]


def test_r2_limite_logo_acima_de_iguais_funciona():
    # Um elemento diferente dos demais já basta para não haver divisão por zero.
    assert rescale_to_unit([2.0, 2.0, 2.0 + 1e-9]) == [0.0, 0.0, 1.0]


# R3 — Entradas não numéricas e tipos inválidos.


def test_r3_string_em_vez_de_lista_levanta_erro_de_tipo():
    with pytest.raises(TypeError):
        rescale_to_unit("abc")


def test_r3_none_levanta_erro_de_tipo():
    with pytest.raises(TypeError):
        rescale_to_unit(None)


def test_r3_elemento_nao_numerico_levanta_erro_de_tipo():
    with pytest.raises(TypeError):
        rescale_to_unit([1.0, "2", 3.0])


def test_r3_elemento_none_levanta_erro_de_tipo():
    with pytest.raises(TypeError):
        rescale_to_unit([1.0, None, 3.0])


# R4 — Valores não finitos.


def test_r4_nan_propaga_para_o_resultado():
    saida = rescale_to_unit([1.0, float("nan"), 3.0])
    assert math.isnan(saida[1])
    assert saida[0] == 0.0 or math.isnan(saida[0])
