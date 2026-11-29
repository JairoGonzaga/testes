import pytest

from alvo import strange_sort_list


# R1 — Ordenação "estranha": alterna mínimo e máximo dos restantes,
# começando pelo mínimo.

def test_r1_exemplo_da_docstring_quatro_elementos():
    # R1: exemplo explícito da especificação
    assert strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]


def test_r1_todos_valores_iguais():
    # R1: exemplo explícito da especificação
    assert strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_r1_lista_vazia():
    # R1: exemplo explícito da especificação (valor-limite)
    assert strange_sort_list([]) == []


def test_r1_um_unico_elemento():
    # R1: valor-limite — mínimo e máximo coincidem
    assert strange_sort_list([7]) == [7]


def test_r1_dois_elementos_comeca_pelo_minimo():
    # R1: com dois elementos, primeiro o mínimo e depois o máximo restante
    assert strange_sort_list([2, 1]) == [1, 2]


def test_r1_lista_ja_ordenada_crescente():
    # R1: a regra independe da ordem original da entrada
    assert strange_sort_list([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]


def test_r1_lista_ordenada_decrescente():
    # R1: a regra independe da ordem original da entrada
    assert strange_sort_list([5, 4, 3, 2, 1]) == [1, 5, 2, 4, 3]


def test_r1_numero_impar_de_elementos():
    # R1: alternância continua válida com quantidade ímpar
    assert strange_sort_list([9, 1, 8, 2, 7]) == [1, 9, 2, 8, 7]


def test_r1_valores_negativos():
    # R1: mínimo e máximo são determinados pelo valor, inclusive negativos
    assert strange_sort_list([-3, 0, 4, -1]) == [-3, 4, -1, 0]


def test_r1_valores_repetidos_misturados():
    # R1: duplicatas são tratadas como valores normais na alternância
    assert strange_sort_list([3, 1, 3, 1]) == [1, 3, 1, 3]


def test_r1_nao_modifica_lista_original():
    # R1: a função retorna uma nova ordenação; a entrada não deve ser alterada
    entrada = [4, 1, 3, 2]
    strange_sort_list(entrada)
    assert entrada == [4, 1, 3, 2]
