import pytest
from alvo import intersperse


# R1 — Inserir 'delimeter' entre cada dois elementos consecutivos da lista.

def test_r1_lista_vazia_retorna_lista_vazia():
    # Caminho: if not numbers -> return []
    assert intersperse([], 4) == []


def test_r1_exemplo_da_docstring():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_r1_elemento_unico_nao_recebe_delimitador():
    # Caminho: numbers[:-1] vazio, apenas result.append(numbers[-1])
    assert intersperse([7], 4) == [7]


def test_r1_dois_elementos_um_delimitador():
    # Limite: menor lista com pelo menos duas posicoes consecutivas
    assert intersperse([1, 2], 9) == [1, 9, 2]


def test_r1_delimitador_nao_aparece_no_inicio_nem_no_fim():
    resultado = intersperse([5, 6, 7, 8], 0)
    assert resultado[0] == 5
    assert resultado[-1] == 8
    assert resultado == [5, 0, 6, 0, 7, 0, 8]


def test_r1_delimitador_igual_a_elemento_da_lista():
    # Garante que o valor do delimitador e tratado independentemente dos elementos
    assert intersperse([4, 4, 4], 4) == [4, 4, 4, 4, 4]


def test_r1_delimitador_negativo():
    assert intersperse([1, 2, 3], -1) == [1, -1, 2, -1, 3]


def test_r1_numeros_negativos_na_lista():
    assert intersperse([-1, -2, -3], 0) == [-1, 0, -2, 0, -3]


def test_r1_lista_com_muitos_elementos_tamanho_correto():
    # Para n elementos, o resultado tem 2n - 1 itens
    entrada = list(range(1, 11))
    resultado = intersperse(entrada, 0)
    assert len(resultado) == 2 * len(entrada) - 1
    assert resultado == [1, 0, 2, 0, 3, 0, 4, 0, 5, 0, 6, 0, 7, 0, 8, 0, 9, 0, 10]


def test_r1_nao_modifica_lista_original():
    entrada = [1, 2, 3]
    intersperse(entrada, 4)
    assert entrada == [1, 2, 3]


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = intersperse(entrada, 4)
    assert resultado is not entrada


def test_r1_lista_vazia_retorna_novo_objeto_lista():
    resultado = intersperse([], 4)
    assert isinstance(resultado, list)
    assert resultado == []


def test_r1_entrada_com_zeros():
    assert intersperse([0, 0], 0) == [0, 0, 0]


def test_r1_valores_grandes():
    grande = 10**12
    assert intersperse([grande, -grande], grande) == [grande, grande, -grande]
