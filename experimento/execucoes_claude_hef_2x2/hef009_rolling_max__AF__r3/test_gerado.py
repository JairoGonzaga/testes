import pytest
from alvo import rolling_max


# R1 — Máximo acumulado até cada posição da sequência (exemplo da docstring)

def test_r1_exemplo_da_docstring():
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert rolling_max([]) == []


def test_r1_um_unico_elemento_retorna_o_proprio_elemento():
    assert rolling_max([5]) == [5]


def test_r1_sequencia_crescente_retorna_a_propria_sequencia():
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_r1_sequencia_decrescente_mantem_o_primeiro_maximo():
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_r1_elementos_iguais_retornam_o_mesmo_valor():
    assert rolling_max([7, 7, 7, 7]) == [7, 7, 7, 7]


def test_r1_maximo_nao_diminui_ao_longo_da_lista():
    resultado = rolling_max([3, 1, 4, 1, 5, 9, 2, 6])
    assert all(resultado[i] <= resultado[i + 1] for i in range(len(resultado) - 1))


def test_r1_tamanho_do_resultado_igual_ao_da_entrada():
    entrada = [10, -3, 0, 8, 2]
    assert len(rolling_max(entrada)) == len(entrada)


def test_r1_primeiro_elemento_do_resultado_e_o_primeiro_da_entrada():
    assert rolling_max([4, 9, 1])[0] == 4


def test_r1_ultimo_elemento_do_resultado_e_o_maximo_global():
    entrada = [2, 8, 3, 9, 1]
    assert rolling_max(entrada)[-1] == max(entrada)


def test_r1_valores_negativos():
    assert rolling_max([-5, -3, -4, -1, -2]) == [-5, -3, -3, -1, -1]


def test_r1_zeros_e_negativos_misturados():
    assert rolling_max([0, -1, 0, -2, 3]) == [0, 0, 0, 0, 3]


def test_r1_maximo_global_no_inicio():
    assert rolling_max([10, 1, 2, 3]) == [10, 10, 10, 10]


def test_r1_maximo_global_no_fim():
    assert rolling_max([1, 2, 3, 10]) == [1, 2, 3, 10]
