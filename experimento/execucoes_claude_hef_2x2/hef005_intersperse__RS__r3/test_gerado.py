import pytest
from alvo import intersperse


# R1 — Inserir 'delimeter' entre cada dois elementos consecutivos da lista `numbers`.

def test_r1_lista_vazia_retorna_lista_vazia():
    # Caminho: `if not numbers` verdadeiro
    assert intersperse([], 4) == []


def test_r1_exemplo_da_docstring():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_r1_elemento_unico_nao_recebe_delimitador():
    # Caminho: `if not numbers` falso; laço `numbers[:-1]` vazio
    assert intersperse([7], 4) == [7]


def test_r1_dois_elementos_um_delimitador():
    # Limite: menor lista não vazia com mais de um elemento
    assert intersperse([1, 2], 4) == [1, 4, 2]


def test_r1_delimitador_zero():
    assert intersperse([1, 2, 3], 0) == [1, 0, 2, 0, 3]


def test_r1_delimitador_negativo():
    assert intersperse([1, 2, 3], -5) == [1, -5, 2, -5, 3]


def test_r1_elementos_negativos_preservados():
    assert intersperse([-1, -2, -3], 9) == [-1, 9, -2, 9, -3]


def test_r1_delimitador_igual_a_elemento_da_lista():
    # Garante que o delimitador é inserido independentemente do valor
    assert intersperse([4, 4, 4], 4) == [4, 4, 4, 4, 4]


def test_r1_elementos_repetidos():
    assert intersperse([1, 1, 1, 1], 0) == [1, 0, 1, 0, 1, 0, 1]


def test_r1_lista_longa():
    entrada = list(range(1, 11))
    esperado = []
    for i, n in enumerate(entrada):
        esperado.append(n)
        if i < len(entrada) - 1:
            esperado.append(-1)
    assert intersperse(entrada, -1) == esperado
    assert len(intersperse(entrada, -1)) == 2 * len(entrada) - 1


def test_r1_ultimo_elemento_nao_seguido_de_delimitador():
    # Caminho: `result.append(numbers[-1])` sem delimitador final
    resultado = intersperse([5, 6, 7], 0)
    assert resultado[-1] == 7
    assert resultado[-2] == 0


def test_r1_primeiro_elemento_sem_delimitador_antes():
    resultado = intersperse([5, 6, 7], 0)
    assert resultado[0] == 5


def test_r1_nao_modifica_lista_original():
    entrada = [1, 2, 3]
    intersperse(entrada, 4)
    assert entrada == [1, 2, 3]


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = intersperse(entrada, 4)
    assert resultado is not entrada


def test_r1_lista_vazia_retorna_nova_instancia():
    entrada = []
    resultado = intersperse(entrada, 4)
    assert resultado == []
    assert resultado is not entrada


@pytest.mark.parametrize(
    "numbers, delimeter, esperado",
    [
        ([], 0, []),
        ([0], 0, [0]),
        ([0, 0], 0, [0, 0, 0]),
        ([1, 2, 3], 4, [1, 4, 2, 4, 3]),
        ([10, 20], -1, [10, -1, 20]),
    ],
)
def test_r1_parametrizado_casos_de_fronteira(numbers, delimeter, esperado):
    assert intersperse(numbers, delimeter) == esperado
