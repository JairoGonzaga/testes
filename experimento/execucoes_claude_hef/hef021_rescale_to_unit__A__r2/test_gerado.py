import math

import pytest

from alvo import rescale_to_unit


# R1 — Dada uma lista de números (com pelo menos dois elementos), aplica uma
# transformação linear de modo que o menor valor vire 0 e o maior vire 1.


def test_r1_exemplo_da_docstring():
    # R1: exemplo oficial da especificação
    resultado = rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0])
    assert resultado == pytest.approx([0.0, 0.25, 0.5, 0.75, 1.0])


def test_r1_menor_vira_zero_e_maior_vira_um():
    # R1: o menor elemento deve virar 0 e o maior deve virar 1
    entrada = [10.0, 3.0, 7.0, 20.0]
    resultado = rescale_to_unit(entrada)
    assert min(resultado) == pytest.approx(0.0)
    assert max(resultado) == pytest.approx(1.0)
    assert resultado[entrada.index(3.0)] == pytest.approx(0.0)
    assert resultado[entrada.index(20.0)] == pytest.approx(1.0)


def test_r1_transformacao_linear_preserva_ordem_relativa():
    # R1: transformação linear preserva a ordem relativa dos elementos
    entrada = [5.0, -2.0, 0.0, 3.0]
    resultado = rescale_to_unit(entrada)
    ordenacao_entrada = sorted(range(len(entrada)), key=lambda i: entrada[i])
    ordenacao_saida = sorted(range(len(resultado)), key=lambda i: resultado[i])
    assert ordenacao_entrada == ordenacao_saida


def test_r1_transformacao_linear_preserva_proporcoes_de_distancia():
    # R1: transformação linear preserva razões entre diferenças
    entrada = [0.0, 1.0, 4.0, 10.0]
    resultado = rescale_to_unit(entrada)
    # Escala = 1/10; deve valer resultado[i] == (entrada[i] - 0) / (10 - 0)
    for x, y in zip(entrada, resultado):
        assert y == pytest.approx((x - 0.0) / 10.0)


def test_r1_dois_elementos_minimo_valido():
    # R1: caso-limite com exatamente dois elementos
    resultado = rescale_to_unit([2.0, 8.0])
    assert resultado == pytest.approx([0.0, 1.0])


def test_r1_dois_elementos_em_ordem_inversa():
    # R1: o menor deve virar 0 mesmo quando aparece depois do maior
    resultado = rescale_to_unit([8.0, 2.0])
    assert resultado == pytest.approx([1.0, 0.0])


def test_r1_valores_negativos():
    # R1: funciona com números negativos
    resultado = rescale_to_unit([-10.0, -5.0, 0.0])
    assert resultado == pytest.approx([0.0, 0.5, 1.0])


def test_r1_valores_decimais():
    # R1: funciona com números fracionários
    resultado = rescale_to_unit([0.1, 0.2, 0.3])
    assert resultado == pytest.approx([0.0, 0.5, 1.0])


def test_r1_elementos_repetidos_entre_minimo_e_maximo():
    # R1: repetições intermediárias recebem o valor linear correspondente
    resultado = rescale_to_unit([1.0, 3.0, 3.0, 5.0])
    assert resultado == pytest.approx([0.0, 0.5, 0.5, 1.0])


def test_r1_todos_os_elementos_iguais_nao_ha_faixa():
    # R1: caso-limite de fronteira — com min == max a escala é indefinida;
    # a especificação não define o resultado, portanto apenas verificamos
    # que a função não falha de forma silenciosa com um tamanho inválido de saída.
    # Se a implementação lançar exceção, este teste deve ser ajustado conforme
    # a decisão de negócio; aqui apenas garantimos o tamanho do retorno quando há retorno.
    try:
        resultado = rescale_to_unit([4.0, 4.0, 4.0])
    except (ZeroDivisionError, ValueError):
        pytest.skip("Comportamento para faixa nula não definido na especificação")
    assert len(resultado) == 3


def test_r1_ordem_original_dos_elementos_e_mantida():
    # R1: a saída corresponde posição a posição à entrada
    entrada = [9.0, 1.0, 5.0]
    resultado = rescale_to_unit(entrada)
    assert resultado == pytest.approx([1.0, 0.0, 0.5])


def test_r1_retorna_lista_do_mesmo_tamanho():
    # R1: a transformação não altera a quantidade de elementos
    entrada = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
    resultado = rescale_to_unit(entrada)
    assert isinstance(resultado, list)
    assert len(resultado) == len(entrada)


def test_r1_nao_modifica_a_lista_de_entrada():
    # R1: a transformação gera um novo resultado; a entrada permanece igual
    entrada = [1.0, 2.0, 3.0]
    copia = list(entrada)
    rescale_to_unit(entrada)
    assert entrada == copia
