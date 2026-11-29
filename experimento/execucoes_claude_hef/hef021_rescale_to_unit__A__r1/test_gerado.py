import math

import pytest

from alvo import rescale_to_unit


# R1 — Transformação linear: menor valor vira 0, maior vira 1.

def test_r1_exemplo_da_docstring():
    # Caso citado na docstring da especificação.
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == pytest.approx(
        [0.0, 0.25, 0.5, 0.75, 1.0]
    )


def test_r1_menor_vira_zero_e_maior_vira_um():
    resultado = rescale_to_unit([10.0, 20.0, 30.0])
    assert resultado[0] == pytest.approx(0.0)
    assert resultado[-1] == pytest.approx(1.0)


def test_r1_dois_elementos_minimo_permitido():
    # A regra exige pelo menos dois elementos: o menor vira 0 e o maior vira 1.
    assert rescale_to_unit([2.0, 6.0]) == pytest.approx([0.0, 1.0])


def test_r1_ordem_original_e_preservada():
    # Transformação linear monótona: a ordem relativa dos elementos é mantida.
    resultado = rescale_to_unit([5.0, 1.0, 3.0])
    assert resultado == pytest.approx([1.0, 0.0, 0.5])


def test_r1_valores_negativos():
    # Transformação linear vale para qualquer número real, inclusive negativos.
    assert rescale_to_unit([-3.0, -1.0, 1.0]) == pytest.approx([0.0, 0.5, 1.0])


def test_r1_valores_fracionarios():
    resultado = rescale_to_unit([0.1, 0.2, 0.3])
    assert resultado == pytest.approx([0.0, 0.5, 1.0])


def test_r1_resultado_tem_mesmo_tamanho_da_entrada():
    entrada = [4.0, 7.0, 1.0, 9.0, 2.0]
    resultado = rescale_to_unit(entrada)
    assert len(resultado) == len(entrada)


def test_r1_retorna_lista_de_floats():
    resultado = rescale_to_unit([1, 2, 3])
    assert isinstance(resultado, list)
    assert all(isinstance(x, float) for x in resultado)


def test_r1_elementos_repetidos_no_extremo():
    # Valores iguais ao mínimo devem virar 0; iguais ao máximo devem virar 1.
    resultado = rescale_to_unit([2.0, 2.0, 5.0, 5.0])
    assert resultado == pytest.approx([0.0, 0.0, 1.0, 1.0])


def test_r1_saida_dentro_do_intervalo_unitario():
    resultado = rescale_to_unit([-7.5, 0.0, 3.2, 11.9, 4.4])
    assert all(0.0 <= x <= 1.0 for x in resultado)


def test_r1_escala_invariante_a_deslocamento():
    # Somar a mesma constante a todos os elementos não altera o resultado.
    base = rescale_to_unit([1.0, 4.0, 2.0])
    deslocado = rescale_to_unit([101.0, 104.0, 102.0])
    assert deslocado == pytest.approx(base)


def test_r1_escala_invariante_a_multiplicacao_positiva():
    # Multiplicar todos os elementos por uma constante positiva não altera o resultado.
    base = rescale_to_unit([1.0, 4.0, 2.0])
    escalado = rescale_to_unit([3.0, 12.0, 6.0])
    assert escalado == pytest.approx(base)
