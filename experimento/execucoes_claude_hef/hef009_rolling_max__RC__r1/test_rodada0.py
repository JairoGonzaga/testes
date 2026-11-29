import pytest
from alvo import rolling_max


# ---------------------------------------------------------------------------
# R1 — Máximo acumulado (rolling maximum) até cada posição da sequência
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring original
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Caminho do laço: zero iterações, nenhum append
    assert rolling_max([]) == []


def test_r1_um_unico_elemento():
    # Caminho do if (running_max is None) executado uma única vez
    assert rolling_max([7]) == [7]


def test_r1_um_unico_elemento_zero():
    assert rolling_max([0]) == [0]


def test_r1_um_unico_elemento_negativo():
    assert rolling_max([-5]) == [-5]


def test_r1_sequencia_crescente():
    # Ramo else com max() sempre retornando o novo valor
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_r1_sequencia_decrescente():
    # Ramo else com max() sempre retornando o máximo anterior
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_r1_sequencia_constante():
    assert rolling_max([3, 3, 3, 3]) == [3, 3, 3, 3]


def test_r1_primeiro_elemento_e_o_maximo():
    assert rolling_max([10, 1, 2, 3]) == [10, 10, 10, 10]


def test_r1_ultimo_elemento_e_o_maximo():
    assert rolling_max([1, 2, 3, 10]) == [1, 2, 3, 10]


def test_r1_maximo_no_meio_da_sequencia():
    assert rolling_max([1, 9, 2, 3]) == [1, 9, 9, 9]


def test_r1_novo_maximo_igual_ao_anterior():
    # Empate: max() devolve o mesmo valor
    assert rolling_max([4, 4, 2, 4]) == [4, 4, 4, 4]


def test_r1_negativos_somente():
    assert rolling_max([-3, -1, -2, -5]) == [-3, -1, -1, -1]


def test_r1_negativos_e_positivos_misturados():
    assert rolling_max([-1, 0, -2, 3, -4]) == [-1, 0, 0, 3, 3]


def test_r1_zero_como_maximo_inicial():
    assert rolling_max([0, -1, -2]) == [0, 0, 0]


def test_r1_zero_no_meio():
    assert rolling_max([-5, 0, -3]) == [-5, 0, 0]


def test_r1_valores_grandes():
    assert rolling_max([10**9, 10**12, 5]) == [10**9, 10**12, 10**12]


def test_r1_valores_negativos_grandes():
    assert rolling_max([-10**12, -10**9]) == [-10**12, -10**9]


def test_r1_comprimento_da_saida_igual_a_entrada():
    entrada = [4, 1, 7, 2, 9, 0, 3]
    assert len(rolling_max(entrada)) == len(entrada)


def test_r1_nao_modifica_lista_de_entrada():
    entrada = [1, 3, 2]
    copia = list(entrada)
    rolling_max(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = [1, 2]
    resultado = rolling_max(entrada)
    assert resultado is not entrada
    assert isinstance(resultado, list)


def test_r1_elementos_repetidos_no_inicio():
    assert rolling_max([2, 2, 2, 1, 3]) == [2, 2, 2, 2, 3]


def test_r1_ondas_de_maximos():
    assert rolling_max([1, 3, 2, 5, 4, 6]) == [1, 3, 3, 5, 5, 6]
