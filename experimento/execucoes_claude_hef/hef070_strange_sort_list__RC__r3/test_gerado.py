import pytest
from alvo import strange_sort_list


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_quatro_elementos():
    assert strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]


def test_r1_exemplo_docstring_todos_iguais():
    assert strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_r1_exemplo_docstring_lista_vazia():
    assert strange_sort_list([]) == []


# ---------------------------------------------------------------------------
# R1 - Alternancia min/max (caminho do switch True e False)
# ---------------------------------------------------------------------------

def test_r1_inicia_com_minimo_e_alterna_para_maximo():
    # switch=True -> min, switch=False -> max, alternando
    assert strange_sort_list([3, 1, 2]) == [1, 3, 2]


def test_r1_seis_elementos_alternancia_completa():
    assert strange_sort_list([6, 1, 5, 2, 4, 3]) == [1, 6, 2, 5, 3, 4]


def test_r1_cinco_elementos_termina_com_minimo():
    # Numero impar de elementos: a ultima escolha e minimo
    assert strange_sort_list([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]


def test_r1_ordem_reversa_entrada():
    assert strange_sort_list([4, 3, 2, 1]) == [1, 4, 2, 3]


# ---------------------------------------------------------------------------
# R1 - Um unico elemento (valor-limite do laco)
# ---------------------------------------------------------------------------

def test_r1_um_elemento_retorna_o_proprio():
    assert strange_sort_list([7]) == [7]


def test_r1_dois_elementos_minimo_depois_maximo():
    assert strange_sort_list([9, 2]) == [2, 9]


def test_r1_dois_elementos_ordenados():
    assert strange_sort_list([1, 2]) == [1, 2]


# ---------------------------------------------------------------------------
# R1 - Duplicatas (remove remove apenas a primeira ocorrencia)
# ---------------------------------------------------------------------------

def test_r1_duplicatas_mistas():
    assert strange_sort_list([1, 1, 2, 2]) == [1, 2, 1, 2]


def test_r1_duplicatas_minimo_repetido():
    assert strange_sort_list([2, 1, 1]) == [1, 2, 1]


def test_r1_duplicatas_maximo_repetido():
    assert strange_sort_list([3, 3, 1]) == [1, 3, 3]


def test_r1_muitas_duplicatas_com_negativos():
    assert strange_sort_list([-1, 0, -1, 0, 5]) == [-1, 5, -1, 0, 0]


# ---------------------------------------------------------------------------
# R1 - Valores negativos, zero e limites numericos
# ---------------------------------------------------------------------------

def test_r1_inteiros_negativos():
    assert strange_sort_list([-3, -1, -2]) == [-3, -1, -2]


def test_r1_misto_negativos_positivos_e_zero():
    assert strange_sort_list([0, -5, 10, -1, 3]) == [-5, 10, -1, 3, 0]


def test_r1_zero_como_unico_valor():
    assert strange_sort_list([0]) == [0]


def test_r1_valores_grandes():
    assert strange_sort_list([10**12, -10**12, 0]) == [-10**12, 10**12, 0]


# ---------------------------------------------------------------------------
# R1 - Efeito colateral: a lista de entrada e esvaziada pelo laco
# ---------------------------------------------------------------------------

def test_r1_lista_de_entrada_e_consumida():
    entrada = [1, 2, 3, 4]
    strange_sort_list(entrada)
    assert entrada == []


def test_r1_retorno_e_nova_lista_objeto_distinto():
    entrada = [1, 2, 3]
    resultado = strange_sort_list(entrada)
    assert resultado is not entrada


def test_r1_lista_vazia_nao_altera_entrada():
    entrada = []
    assert strange_sort_list(entrada) == []
    assert entrada == []


# ---------------------------------------------------------------------------
# R1 - Entradas invalidas (comportamento atual: propagacao de excecao)
# ---------------------------------------------------------------------------



def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        strange_sort_list(5)


def test_r1_lista_com_tipos_misturados_levanta_type_error():
    with pytest.raises(TypeError):
        strange_sort_list([1, "a", 2])


def test_r1_tupla_levanta_attribute_error():
    # tuplas nao possuem .remove(); o codigo falha ao chamar lst.remove
    with pytest.raises(AttributeError):
        strange_sort_list((1, 2, 3))
