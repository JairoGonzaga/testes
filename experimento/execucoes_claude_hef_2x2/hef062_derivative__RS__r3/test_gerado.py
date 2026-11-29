"""Testes de regressão para derivative (fixam o comportamento atual)."""

import pytest

from alvo import derivative


# R1 — exemplos da docstring

def test_r1_exemplo_docstring_grau_4():
    assert derivative([3, 1, 2, 4, 5]) == [1, 4, 12, 20]


def test_r1_exemplo_docstring_grau_2():
    assert derivative([1, 2, 3]) == [2, 6]


# R1 — caminho: lista com um único elemento (enumerate gera só índice 0, fatia [1:] vazia)

def test_r1_lista_um_elemento_retorna_lista_vazia():
    assert derivative([5]) == []


# R1 — caminho: lista vazia

def test_r1_lista_vazia_retorna_lista_vazia():
    assert derivative([]) == []


# R1 — caminho: dois elementos (menor caso não trivial)

def test_r1_dois_elementos_retorna_um_elemento():
    assert derivative([7, 3]) == [3]


# R1 — termo constante é descartado independentemente do valor

@pytest.mark.parametrize("constante", [0, 1, -1, 42, 10**6])
def test_r1_termo_constante_descartado(constante):
    assert derivative([constante, 2, 3]) == [2, 6]


# R1 — coeficientes zero produzem zero na derivada

def test_r1_todos_coeficientes_zero():
    assert derivative([0, 0, 0, 0]) == [0, 0, 0]


def test_r1_coeficientes_zero_intercalados():
    assert derivative([1, 0, 3, 0, 5]) == [0, 6, 0, 20]


# R1 — coeficientes negativos

def test_r1_coeficientes_negativos():
    assert derivative([-1, -2, -3]) == [-2, -6]


def test_r1_coeficientes_mistos_sinal():
    assert derivative([4, -3, 2, -1]) == [-3, 4, -3]


# R1 — valores grandes (sem overflow em inteiros Python)

def test_r1_coeficientes_grandes():
    assert derivative([0, 10**12, 10**12]) == [10**12, 2 * 10**12]


# R1 — ordem preservada: índice i de saída corresponde a i+1 de entrada

def test_r1_ordem_dos_termos_preservada():
    assert derivative([0, 1, 2, 3, 4, 5]) == [1, 4, 9, 16, 25]


# R1 — tipos de retorno: lista de inteiros quando a entrada é de inteiros

def test_r1_retorno_e_lista():
    resultado = derivative([1, 2, 3])
    assert isinstance(resultado, list)


def test_r1_elementos_do_retorno_sao_inteiros():
    resultado = derivative([1, 2, 3])
    assert all(isinstance(v, int) for v in resultado)


# R1 — coeficientes de ponto flutuante (multiplicação i * x preserva float)

def test_r1_coeficientes_float():
    assert derivative([1.5, 2.0, 3.0]) == [2.0, 6.0]


# R1 — entrada não sequenciável: não é lista, enumerate aceita tupla e o retorno continua lista

def test_r1_tupla_de_entrada_retorna_lista():
    assert derivative((3, 1, 2)) == [1, 4]


# R1 — entrada inválida: None não é iterável

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        derivative(None)


# R1 — entrada inválida: inteiro não é iterável

def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        derivative(5)


# R1 — entrada inválida: elemento não numérico causa TypeError na multiplicação

def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        derivative([1, "a", 3])


# R1 — a entrada original não é mutada

def test_r1_entrada_nao_e_mutada():
    entrada = [3, 1, 2, 4, 5]
    derivative(entrada)
    assert entrada == [3, 1, 2, 4, 5]
