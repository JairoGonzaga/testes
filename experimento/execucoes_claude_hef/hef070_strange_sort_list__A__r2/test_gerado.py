import pytest
from alvo import strange_sort_list


# R1 — Ordenação "estranha": alterna mínimo e máximo dos restantes,
#      começando pelo mínimo.

def test_r1_exemplo_docstring_quatro_elementos():
    # Exemplo explícito da docstring
    assert strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]


def test_r1_todos_iguais_permanece_igual():
    # Exemplo explícito da docstring
    assert strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_r1_lista_vazia_retorna_vazia():
    # Exemplo explícito da docstring
    assert strange_sort_list([]) == []


def test_r1_inicia_com_minimo_e_depois_maximo():
    # Deriva da regra: primeiro elemento é o mínimo, segundo é o máximo dos restantes
    result = strange_sort_list([7, 3, 9, 1, 5])
    assert result[0] == 1
    assert result[1] == 9


def test_r1_alterna_minimo_e_maximo_dos_restantes():
    # Deriva da regra: após cada passo, o próximo mínimo e máximo dos restantes
    # Entrada [3, 1, 4, 2] -> min 1, max 4, min 2, max 3
    assert strange_sort_list([3, 1, 4, 2]) == [1, 4, 2, 3]


def test_r1_lista_impar_termina_com_elemento_central():
    # Deriva da regra: com número ímpar de elementos, o último é o único restante
    # Entrada [1, 2, 3, 4, 5] -> min 1, max 5, min 2, max 4, restante 3
    assert strange_sort_list([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]


def test_r1_um_elemento_retorna_o_mesmo_elemento():
    # Valor-limite: lista de tamanho mínimo não vazio
    assert strange_sort_list([42]) == [42]


def test_r1_dois_elementos_minimo_depois_maximo():
    # Valor-limite: dois elementos -> mínimo e depois máximo
    assert strange_sort_list([9, 2]) == [2, 9]


def test_r1_valores_negativos():
    # Deriva da regra: a ordenação vale para inteiros em geral, inclusive negativos
    assert strange_sort_list([-1, -5, 0, 3]) == [-5, 3, -1, 0]


def test_r1_elementos_repetidos_com_extremos_distintos():
    # Deriva da regra: duplicatas são tratadas como elementos individuais
    # Entrada [2, 2, 1, 1] -> min 1, max 2, min 1, max 2
    assert strange_sort_list([2, 2, 1, 1]) == [1, 2, 1, 2]


def test_r1_preserva_todos_os_elementos_da_entrada():
    # Deriva da regra: a saída é uma reordenação da entrada (mesmos elementos)
    entrada = [10, -3, 7, 7, 0, 22]
    resultado = strange_sort_list(entrada)
    assert sorted(resultado) == sorted(entrada)
    assert len(resultado) == len(entrada)
