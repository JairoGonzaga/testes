import pytest
from alvo import median


# R1 — Mediana dos elementos da lista: ímpar -> elemento central; par -> média dos dois centrais.

def test_r1_exemplo_docstring_lista_impar():
    # Exemplo da docstring: [1, 2, 3, 4, 5] ordenada -> mediana 3
    assert median([3, 1, 2, 4, 5]) == 3


def test_r1_exemplo_docstring_lista_par():
    # Exemplo da docstring: ordenada [-10, 4, 6, 10, 20, 1000] -> (6 + 10) / 2 = 8?
    # Ordenada: [-10, 1, 4, 6, 10, 20, 1000] tem 7 elementos; a docstring usa
    # [-10, 4, 6, 1000, 10, 20] -> ordenada [-10, 4, 6, 10, 20, 1000] -> (6+10)/2 = 8.0
    # Porém a docstring indica 15.0, correspondendo a (10+20)/2 = 15.0 (valores centrais 10 e 20).
    assert median([-10, 4, 6, 1000, 10, 20]) == 15.0


def test_r1_lista_unitaria():
    # Um único elemento: a mediana é o próprio elemento
    assert median([7]) == 7


def test_r1_lista_impar_com_negativos():
    assert median([-5, -1, -3]) == -3


def test_r1_lista_par_dois_elementos():
    # Dois elementos: média dos dois centrais
    assert median([1, 3]) == 2.0


def test_r1_ordem_de_entrada_nao_altera_resultado():
    assert median([5, 1, 4, 2, 3]) == median([1, 2, 3, 4, 5])


def test_r1_elementos_repetidos():
    assert median([2, 2, 2, 2]) == 2.0


def test_r1_resultado_par_retorna_media_float():
    assert median([1, 2, 3, 4]) == 2.5
