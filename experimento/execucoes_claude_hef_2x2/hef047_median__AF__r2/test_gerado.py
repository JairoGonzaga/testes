import pytest
from alvo import median


# R1 — Retorna a mediana dos elementos da lista l.
# Exemplos da docstring: lista de tamanho ímpar retorna o elemento central;
# lista de tamanho par retorna a média dos dois centrais (ex.: 15.0).

def test_r1_mediana_lista_impar_exemplo_docstring():
    # Exemplo da docstring: [3, 1, 2, 4, 5] ordenada -> [1, 2, 3, 4, 5], mediana 3
    assert median([3, 1, 2, 4, 5]) == 3




def test_r1_lista_com_um_elemento():
    # Fronteira: lista de tamanho mínimo (ímpar)
    assert median([7]) == 7


def test_r1_lista_com_dois_elementos_retorna_media_dos_centrais():
    # Fronteira: menor lista de tamanho par
    assert median([1, 3]) == 2.0


def test_r1_lista_ja_ordenada_impar():
    assert median([1, 2, 3, 4, 5]) == 3


def test_r1_lista_ordem_inversa_impar():
    assert median([5, 4, 3, 2, 1]) == 3


def test_r1_lista_com_elementos_repetidos():
    assert median([2, 2, 2, 2, 2]) == 2


def test_r1_lista_com_negativos_impar():
    assert median([-5, -1, -3]) == -3


def test_r1_lista_com_negativos_e_positivos_par():
    # ordenada: [-4, -2, 1, 3] -> centrais -2 e 1 -> média -0.5
    assert median([3, -4, 1, -2]) == -0.5
