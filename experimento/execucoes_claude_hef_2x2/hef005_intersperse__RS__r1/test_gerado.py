import pytest
from alvo import intersperse


# R1 — Inserir 'delimeter' entre cada dois elementos consecutivos da lista.

# Caminho: if not numbers (lista vazia) -> retorna []
def test_r1_lista_vazia_retorna_lista_vazia():
    assert intersperse([], 4) == []


def test_r1_lista_vazia_com_delimitador_negativo():
    assert intersperse([], -1) == []


def test_r1_lista_vazia_com_delimitador_zero():
    assert intersperse([], 0) == []


# Caminho: lista com um único elemento -> laço não executa, apenas o último é anexado
def test_r1_um_elemento_sem_delimitador():
    assert intersperse([7], 4) == [7]


def test_r1_um_elemento_com_delimitador_zero():
    assert intersperse([0], 0) == [0]


def test_r1_um_elemento_negativo():
    assert intersperse([-5], 3) == [-5]


# Caminho: lista com dois elementos -> laço executa uma vez
def test_r1_dois_elementos():
    assert intersperse([1, 2], 4) == [1, 4, 2]


# Caminho: lista com três ou mais elementos (exemplo da docstring)
def test_r1_exemplo_da_docstring():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_r1_quatro_elementos():
    assert intersperse([1, 2, 3, 4], 9) == [1, 9, 2, 9, 3, 9, 4]


def test_r1_cinco_elementos_com_delimitador_zero():
    assert intersperse([5, 6, 7, 8, 9], 0) == [5, 0, 6, 0, 7, 0, 8, 0, 9]


# Valores-limite do delimitador
def test_r1_delimitador_negativo():
    assert intersperse([1, 2, 3], -1) == [1, -1, 2, -1, 3]


def test_r1_delimitador_zero():
    assert intersperse([1, 2, 3], 0) == [1, 0, 2, 0, 3]


def test_r1_delimitador_igual_a_elemento():
    assert intersperse([4, 4, 4], 4) == [4, 4, 4, 4, 4]


# Valores-limite dos elementos
def test_r1_elementos_negativos():
    assert intersperse([-1, -2, -3], 0) == [-1, 0, -2, 0, -3]


def test_r1_elementos_zero():
    assert intersperse([0, 0, 0], 1) == [0, 1, 0, 1, 0]


def test_r1_elementos_grandes():
    assert intersperse([10**9, 10**12], 7) == [10**9, 7, 10**12]


# Comportamento de não-mutação da entrada (fixa o comportamento atual)
def test_r1_nao_altera_lista_original():
    entrada = [1, 2, 3]
    intersperse(entrada, 4)
    assert entrada == [1, 2, 3]


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = intersperse(entrada, 4)
    assert resultado is not entrada


# Tamanho do resultado: 2n - 1 para n >= 1
@pytest.mark.parametrize("n", [1, 2, 3, 5, 10])
def test_r1_tamanho_do_resultado_2n_menos_1(n):
    resultado = intersperse(list(range(n)), 99)
    assert len(resultado) == 2 * n - 1


# Entradas inválidas: o código não as trata explicitamente; o comportamento
# atual com tipos não inteiros é fixado como está.
def test_r1_lista_de_strings_passa_adiante_os_valores():
    assert intersperse(["a", "b"], "-") == ["a", "-", "b"]


def test_r1_elementos_none_passam_adiante():
    assert intersperse([None, None], 0) == [None, 0, None]
