import pytest

from alvo import monotonic


# R1 — A lista é monotonicamente crescente ou decrescente => True
# R1 — Caso contrário => False


def test_r1_exemplo_crescente_da_docstring():
    # Exemplo da docstring: lista estritamente crescente
    assert monotonic([1, 2, 4, 20]) is True


def test_r1_exemplo_nao_monotonico_da_docstring():
    # Exemplo da docstring: sobe, desce e sobe novamente
    assert monotonic([1, 20, 4, 10]) is False


def test_r1_exemplo_decrescente_da_docstring():
    # Exemplo da docstring: lista estritamente decrescente
    assert monotonic([4, 1, 0, -10]) is True


def test_r1_lista_crescente_simples():
    assert monotonic([1, 2, 3]) is True


def test_r1_lista_decrescente_simples():
    assert monotonic([3, 2, 1]) is True


def test_r1_lista_nao_monotonica_pico_no_meio():
    # Sobe e depois desce: não é monotônica
    assert monotonic([1, 3, 2]) is False


def test_r1_lista_nao_monotonica_vale_no_meio():
    # Desce e depois sobe: não é monotônica
    assert monotonic([3, 1, 2]) is False


def test_r1_lista_com_elementos_iguais_crescente():
    # Valores repetidos mantêm a monotonicidade (não-estritamente crescente)
    assert monotonic([1, 1, 2, 2, 3]) is True


def test_r1_lista_com_elementos_iguais_decrescente():
    assert monotonic([3, 3, 2, 2, 1]) is True


def test_r1_lista_todos_elementos_iguais():
    assert monotonic([5, 5, 5, 5]) is True


def test_r1_lista_vazia_e_trivialmente_monotonica():
    assert monotonic([]) is True


def test_r1_lista_com_um_elemento_e_monotonica():
    assert monotonic([42]) is True


def test_r1_lista_com_dois_elementos_crescente():
    assert monotonic([1, 2]) is True


def test_r1_lista_com_dois_elementos_decrescente():
    assert monotonic([2, 1]) is True


def test_r1_lista_com_negativos_crescente():
    assert monotonic([-10, -5, 0, 5]) is True


def test_r1_lista_com_negativos_nao_monotonica():
    assert monotonic([-10, 0, -5, 5]) is False


def test_r1_queda_no_ultimo_elemento_quebra_crescimento():
    # Crescente até o penúltimo, mas o último desce
    assert monotonic([1, 2, 3, 2]) is False


def test_r1_subida_no_ultimo_elemento_quebra_decrescimento():
    # Decrescente até o penúltimo, mas o último sobe
    assert monotonic([3, 2, 1, 2]) is False


def test_r1_variacao_minima_nao_monotonica():
    # Fronteira: uma única inversão basta para ser False
    assert monotonic([1, 2, 2, 1, 3]) is False


@pytest.mark.parametrize(
    "lista",
    [
        [0, 0, 0],
        [1, 2, 3, 4, 5, 6],
        [6, 5, 4, 3, 2, 1],
        [1.5, 2.5, 3.5],
        [3.5, 2.5, 1.5],
    ],
)
def test_r1_monotonicas_parametrizadas(lista):
    assert monotonic(lista) is True


@pytest.mark.parametrize(
    "lista",
    [
        [1, 3, 2, 4],
        [4, 2, 3, 1],
        [1, 2, 1, 2],
        [2, 1, 2, 1],
    ],
)
def test_r1_nao_monotonicas_parametrizadas(lista):
    assert monotonic(lista) is False
