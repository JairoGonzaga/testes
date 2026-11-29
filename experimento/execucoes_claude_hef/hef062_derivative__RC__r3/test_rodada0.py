"""Testes de regressão para derivative (HumanEval/62 / HumanEvalFix Python/62).

Fixam o comportamento atual: a derivada de um polinômio dado por seus
coeficientes, retornando os coeficientes da derivada (sem o termo constante).
"""
import pytest

from alvo import derivative


# R1 — Exemplos da docstring


def test_r1_exemplo_docstring_polinomio_de_quatro_termos():
    assert derivative([3, 1, 2, 4, 5]) == [1, 4, 12, 20]


def test_r1_exemplo_docstring_polinomio_de_tres_termos():
    assert derivative([1, 2, 3]) == [2, 6]


# R1 — Caminho do laço: lista vazia


def test_r1_lista_vazia_retorna_lista_vazia():
    assert derivative([]) == []


# R1 — Caminho com um único elemento (apenas termo constante)


def test_r1_um_elemento_retorna_lista_vazia():
    assert derivative([7]) == []


def test_r1_um_elemento_zero_retorna_lista_vazia():
    assert derivative([0]) == []


# R1 — Dois elementos (menor caso com termo de grau 1)


def test_r1_dois_elementos_retorna_coeficiente_linear():
    assert derivative([5, 3]) == [3]


def test_r1_dois_elementos_com_zero_no_termo_linear():
    assert derivative([5, 0]) == [0]


# R1 — Termo constante é descartado independentemente do seu valor


def test_r1_termo_constante_nao_aparece_no_resultado():
    assert derivative([100, 1, 1]) == [1, 2]


def test_r1_termo_constante_negativo_descartado():
    assert derivative([-9, 4, 5]) == [4, 10]


def test_r1_termo_constante_zero_descartado():
    assert derivative([0, 2, 3]) == [2, 6]


# R1 — Coeficientes zero e multiplicação por zero no índice


def test_r1_coeficientes_todos_zero_retornam_zeros():
    assert derivative([0, 0, 0, 0]) == [0, 0, 0]


def test_r1_coeficiente_zero_no_meio_gera_zero_no_resultado():
    assert derivative([1, 0, 3]) == [0, 6]


def test_r1_coeficiente_zero_no_grau_maior():
    assert derivative([1, 2, 0, 4]) == [2, 0, 12]


# R1 — Coeficientes negativos


def test_r1_coeficientes_negativos_sao_preservados_com_sinal():
    assert derivative([1, -2, -3]) == [-2, -6]


def test_r1_todos_coeficientes_negativos():
    assert derivative([-1, -2, -3, -4]) == [-2, -6, -12]


def test_r1_coeficiente_linear_negativo_gera_resultado_negativo():
    assert derivative([0, -1]) == [-1]


# R1 — Valores de ponto flutuante


def test_r1_floats_sao_multiplicados_pelo_indice():
    assert derivative([1.5, 2.5, 3.0]) == [2.5, 6.0]


def test_r1_float_no_termo_constante_descartado():
    assert derivative([9.9, 0.5]) == [0.5]


# R1 — Grau alto (laço com mais iterações)


def test_r1_polinomio_de_grau_alto():
    xs = [1, 1, 1, 1, 1, 1]
    assert derivative(xs) == [1, 2, 3, 4, 5]


def test_r1_resultado_tem_um_elemento_a_menos_que_a_entrada():
    xs = [4, 3, 2, 1]
    assert len(derivative(xs)) == len(xs) - 1


# R1 — Índices grandes multiplicam corretamente


def test_r1_indices_grandes_multiplicam_corretamente():
    xs = [0] * 10 + [1]
    resultado = derivative(xs)
    assert resultado[-1] == 10
    assert len(resultado) == 10


# R1 — Tipos de entrada: tupla é iterável e funciona com enumerate


def test_r1_tupla_de_entrada_produz_mesma_saida_que_lista():
    assert derivative((3, 1, 2, 4, 5)) == [1, 4, 12, 20]


# R1 — Entradas inválidas: None levanta TypeError (enumerate não aceita None)


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        derivative(None)


# R1 — Entradas inválidas: inteiro não é iterável


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        derivative(5)


# R1 — Entradas inválidas: elementos não numéricos




# R1 — Imutabilidade: a entrada não é modificada


def test_r1_lista_de_entrada_nao_e_modificada():
    xs = [3, 1, 2, 4, 5]
    derivative(xs)
    assert xs == [3, 1, 2, 4, 5]
