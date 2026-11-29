import pytest
from alvo import strange_sort_list


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1_2_3_4():
    assert strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]


def test_r1_exemplo_docstring_todos_iguais():
    assert strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_r1_exemplo_docstring_lista_vazia():
    assert strange_sort_list([]) == []


# ---------------------------------------------------------------------------
# R1 — Caminho do laço e da alternância (switch) com diferentes tamanhos
# ---------------------------------------------------------------------------

def test_r1_lista_com_um_elemento():
    # Entra no laço uma vez, switch=True -> min
    assert strange_sort_list([7]) == [7]


def test_r1_lista_com_dois_elementos():
    # min, depois max do restante
    assert strange_sort_list([2, 9]) == [2, 9]


def test_r1_lista_com_dois_elementos_invertidos():
    assert strange_sort_list([9, 2]) == [2, 9]


def test_r1_lista_com_tres_elementos():
    assert strange_sort_list([3, 1, 2]) == [1, 3, 2]


def test_r1_lista_impar_termina_com_min():
    # 5 elementos: min, max, min, max, min(último restante)
    assert strange_sort_list([5, 1, 4, 2, 3]) == [1, 5, 2, 4, 3]


def test_r1_lista_par_termina_com_max():
    # 4 elementos: min, max, min, max(último restante)
    assert strange_sort_list([4, 1, 3, 2]) == [1, 4, 2, 3]


def test_r1_lista_grande_ordenada_crescente():
    assert strange_sort_list([1, 2, 3, 4, 5, 6, 7]) == [1, 7, 2, 6, 3, 5, 4]


def test_r1_lista_grande_ordenada_decrescente():
    assert strange_sort_list([7, 6, 5, 4, 3, 2, 1]) == [1, 7, 2, 6, 3, 5, 4]


# ---------------------------------------------------------------------------
# R1 — Valores repetidos (comparações com igualdade em min/max e remove)
# ---------------------------------------------------------------------------

def test_r1_valores_repetidos_mistos():
    assert strange_sort_list([1, 1, 2, 2]) == [1, 2, 1, 2]


def test_r1_valores_repetidos_min_e_max_duplicados():
    assert strange_sort_list([3, 3, 1, 1, 9, 9]) == [1, 9, 1, 9, 3, 3]


def test_r1_dois_iguais_mais_um_diferente():
    assert strange_sort_list([4, 4, 1]) == [1, 4, 4]


def test_r1_todos_iguais_tamanho_impar():
    assert strange_sort_list([0, 0, 0]) == [0, 0, 0]


# ---------------------------------------------------------------------------
# R1 — Valores-limite numéricos
# ---------------------------------------------------------------------------

def test_r1_valores_negativos():
    assert strange_sort_list([-1, -5, 3, 0]) == [-5, 3, -1, 0]


def test_r1_apenas_negativos():
    assert strange_sort_list([-3, -1, -2]) == [-3, -1, -2]


def test_r1_zero_como_limite():
    assert strange_sort_list([0, -1, 1]) == [-1, 1, 0]


def test_r1_inteiros_grandes():
    assert strange_sort_list([10**12, -10**12, 0]) == [-10**12, 10**12, 0]


# ---------------------------------------------------------------------------
# R1 — Entradas não inteiras (código não valida; comportamento atual é
#      apenas ordenação por min/max nativo)
# ---------------------------------------------------------------------------

def test_r1_floats_sao_aceitos():
    assert strange_sort_list([1.5, 0.5, 2.5]) == [0.5, 2.5, 1.5]


def test_r1_strings_sao_aceitas_por_comparacao_lexicografica():
    assert strange_sort_list(["b", "a", "c"]) == ["a", "c", "b"]


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: propaga exceção do Python)
# ---------------------------------------------------------------------------



def test_r1_tipos_mistos_levanta_type_error():
    # min() entre int e str não é comparável
    with pytest.raises(TypeError):
        strange_sort_list([1, "a"])


# ---------------------------------------------------------------------------
# R1 — Efeito colateral: a função remove elementos da lista de entrada
# (o código atual usa lst.remove, então a entrada é esvaziada)
# ---------------------------------------------------------------------------

def test_r1_lista_original_e_esvaziada_pelo_algoritmo():
    entrada = [1, 2, 3, 4]
    strange_sort_list(entrada)
    assert entrada == []


def test_r1_retorno_e_nova_lista_objeto_distinto():
    entrada = [2, 1]
    resultado = strange_sort_list(entrada)
    assert resultado is not entrada
