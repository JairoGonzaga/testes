import pytest
from alvo import truncate_number


# R1 — Retorna a parte decimal de um número de ponto flutuante positivo
# (a diferença entre o número e sua parte inteira, sempre menor que 1).

def test_r1_exemplo_da_docstring():
    # Verifica o exemplo fornecido na docstring: 3.5 -> 0.5
    assert truncate_number(3.5) == pytest.approx(0.5)


def test_r1_parte_decimal_simples():
    # Verifica que a parte decimal de 1.25 é 0.25
    assert truncate_number(1.25) == pytest.approx(0.25)


def test_r1_parte_decimal_maior_que_meio():
    # Verifica a extração correta da parte decimal quando ela é maior que 0.5
    assert truncate_number(7.875) == pytest.approx(0.875)


def test_r1_resultado_sempre_menor_que_1():
    # Verifica que a parte decimal retornada é sempre menor que 1
    for value in [0.9, 12.99, 100.999, 5.123456]:
        assert truncate_number(value) < 1


def test_r1_resultado_nao_negativo_para_positivos():
    # Verifica que, para entradas positivas, o resultado é não negativo
    for value in [0.0, 0.1, 2.5, 99.75]:
        assert truncate_number(value) >= 0


def test_r1_resultado_e_a_parte_decimal_exata():
    # Verifica que o resultado mais a parte inteira reconstitui o número original
    value = 42.625
    integer_part = int(value)
    assert integer_part + truncate_number(value) == pytest.approx(value)


# R1 — valores-limite da regra de decomposição

def test_r1_limite_zero():
    # Limite inferior: 0.0 tem parte inteira 0 e parte decimal 0.0
    assert truncate_number(0.0) == pytest.approx(0.0)


def test_r1_limite_inteiro_exato_sem_parte_decimal():
    # Número inteiro (sem parte decimal) deve retornar 0.0
    assert truncate_number(5.0) == pytest.approx(0.0)


def test_r1_limite_proximo_de_um():
    # Valor imediatamente abaixo de 1: parte decimal deve ser o próprio valor
    assert truncate_number(0.999) == pytest.approx(0.999)
