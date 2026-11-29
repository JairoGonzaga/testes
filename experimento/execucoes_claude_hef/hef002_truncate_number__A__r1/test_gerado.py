import math

import pytest

from alvo import truncate_number


# R1 — Retorna a parte decimal de um número de ponto flutuante positivo,
# ou seja, a diferença entre o número e sua parte inteira (maior inteiro
# menor que o número), com a parte decimal sempre menor que 1.


def test_r1_exemplo_da_docstring_3_5_retorna_0_5():
    # R1: exemplo explícito da docstring
    assert truncate_number(3.5) == pytest.approx(0.5)


def test_r1_parte_decimal_de_numero_com_varias_casas():
    # R1: a parte decimal é o restante após remover a parte inteira
    assert truncate_number(1.25) == pytest.approx(0.25)


def test_r1_parte_decimal_de_numero_com_decimal_pequeno():
    # R1: parte decimal pequena deve ser preservada
    assert truncate_number(7.125) == pytest.approx(0.125)


def test_r1_resultado_sempre_menor_que_1_para_numero_positivo():
    # R1: a parte decimal é sempre menor que 1
    for numero in [0.9, 2.99, 10.999, 123.456, 1000.001]:
        assert truncate_number(numero) < 1


def test_r1_resultado_e_nao_negativo_para_numero_positivo():
    # R1: para números positivos, a parte decimal está em [0, 1)
    for numero in [0.1, 2.5, 99.99]:
        resultado = truncate_number(numero)
        assert 0 <= resultado < 1


def test_r1_numero_inteiro_positivo_tem_parte_decimal_zero():
    # R1: "maior inteiro menor que o número" — para inteiros exatos,
    # a parte decimal restante é zero
    assert truncate_number(5.0) == pytest.approx(0.0)


def test_r1_zero_tem_parte_decimal_zero():
    # R1 (fronteira): o menor valor da faixa positiva/não negativa
    assert truncate_number(0.0) == pytest.approx(0.0)


def test_r1_fronteira_numero_proximo_de_zero_positivo():
    # R1 (fronteira): número muito pequeno positivo mantém a própria magnitude
    assert truncate_number(0.001) == pytest.approx(0.001)


def test_r1_fronteira_numero_logo_abaixo_de_inteiro():
    # R1 (fronteira): valores imediatamente abaixo de um inteiro
    # têm parte decimal próxima de 1, mas estritamente menor que 1
    resultado = truncate_number(4.999)
    assert resultado == pytest.approx(0.999)
    assert resultado < 1


def test_r1_resultado_mais_numero_inteiro_reconstroi_original():
    # R1: parte inteira + parte decimal == número original
    for numero in [3.5, 12.75, 0.3, 45.001]:
        parte_inteira = math.floor(numero)
        assert parte_inteira + truncate_number(numero) == pytest.approx(numero)


def test_r1_resultado_retorna_float():
    # R1: a saída é uma parte decimal de ponto flutuante
    assert isinstance(truncate_number(3.5), float)
