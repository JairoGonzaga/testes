import pytest
from alvo import strange_sort_list


# R1 — Ordenação "estranha": alterna mínimo e máximo dos restantes,
# começando pelo mínimo.

def test_r1_exemplo_docstring_quatro_elementos():
    # R1: exemplo explícito da docstring
    assert strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]


def test_r1_todos_valores_iguais():
    # R1: exemplo explícito da docstring
    assert strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_r1_lista_vazia():
    # R1: exemplo explícito da docstring
    assert strange_sort_list([]) == []


def test_r1_um_unico_elemento():
    # R1: fronteira — mínimo e máximo coincidem
    assert strange_sort_list([7]) == [7]


def test_r1_dois_elementos_comeca_pelo_minimo():
    # R1: fronteira — com dois elementos, mínimo primeiro e depois o máximo restante
    assert strange_sort_list([9, 3]) == [3, 9]


def test_r1_tres_elementos_alterna_min_max():
    # R1: mínimo, máximo dos restantes, depois o último
    assert strange_sort_list([3, 1, 2]) == [1, 3, 2]


def test_r1_ordem_original_nao_afeta_resultado():
    # R1: o resultado depende apenas dos valores, não da ordem de entrada
    assert strange_sort_list([4, 3, 2, 1]) == [1, 4, 2, 3]


def test_r1_valores_negativos():
    # R1: a regra vale para inteiros em geral, inclusive negativos
    assert strange_sort_list([-1, -5, 0, 3]) == [-5, 3, -1, 0]


def test_r1_valores_repetidos_misturados():
    # R1: duplicatas são tratadas como elementos distintos na alternância
    assert strange_sort_list([2, 2, 1, 1]) == [1, 2, 1, 2]


def test_r1_nao_modifica_lista_original():
    # R1: a saída é uma nova lista ordenada conforme a regra
    entrada = [1, 2, 3, 4]
    strange_sort_list(entrada)
    assert entrada == [1, 2, 3, 4]


def test_r1_resultado_contem_mesmos_elementos():
    # R1: a reordenação não cria nem remove elementos
    entrada = [10, -2, 7, 7, 0]
    resultado = strange_sort_list(entrada)
    assert sorted(resultado) == sorted(entrada)
    assert len(resultado) == len(entrada)
