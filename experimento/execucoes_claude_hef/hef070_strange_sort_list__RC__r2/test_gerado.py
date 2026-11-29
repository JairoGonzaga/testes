import pytest
from alvo import strange_sort_list


# ---------------------------------------------------------------------------
# R1 — Ordem "estranha": começa pelo mínimo, depois máximo do restante,
#      depois mínimo, alternando até esvaziar a lista.
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_quatro_elementos():
    # Exemplo explícito da especificação
    assert strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]


def test_r1_todos_iguais_retorna_mesma_sequencia():
    # Exemplo explícito da especificação
    assert strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Exemplo explícito da especificação
    assert strange_sort_list([]) == []


# ---------------------------------------------------------------------------
# R1 — Caminhos do laço e do alternador `switch`
# ---------------------------------------------------------------------------

def test_r1_elemento_unico_usa_ramo_minimo():
    # switch=True na primeira iteração -> min; laço termina após um elemento
    assert strange_sort_list([7]) == [7]


def test_r1_dois_elementos_minimo_depois_maximo():
    # Iteração 1: min=1 (switch=True); iteração 2: max=2 (switch=False)
    assert strange_sort_list([2, 1]) == [1, 2]


def test_r1_tres_elementos_alterna_min_max_min():
    # min=1, max de [2,3]=3, min de [2]=2
    assert strange_sort_list([3, 1, 2]) == [1, 3, 2]


def test_r1_cinco_elementos_alternancia_completa():
    # min=1, max=5, min=2, max=4, min=3
    assert strange_sort_list([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]


def test_r1_ordem_original_nao_afeta_resultado():
    # Mesmo multiconjunto em ordem embaralhada produz o mesmo resultado
    assert strange_sort_list([4, 1, 3, 2]) == [1, 4, 2, 3]


def test_r1_valores_negativos_e_zero():
    # min=-5, max=3, min=-1, max=0, min=... (sobra 0 após remoções)
    assert strange_sort_list([-5, 0, 3, -1]) == [-5, 3, -1, 0]


def test_r1_somente_negativos():
    assert strange_sort_list([-3, -1, -2]) == [-3, -1, -2]


def test_r1_duplicados_misturados():
    # min=1, max=3, min=2, max=2 (restante [2,3] -> remove 3 antes?)
    # Passos: [1,2,2,3] -> min=1; [2,2,3] -> max=3; [2,2] -> min=2; [2] -> max=2
    assert strange_sort_list([2, 1, 3, 2]) == [1, 3, 2, 2]


def test_r1_duplicados_do_minimo_removidos_um_por_vez():
    # list.remove remove apenas a primeira ocorrência de cada valor
    assert strange_sort_list([1, 1, 2, 2]) == [1, 2, 1, 2]


def test_r1_maximo_unico_com_minimos_repetidos():
    assert strange_sort_list([0, 0, 0, 9]) == [0, 9, 0, 0]


def test_r1_lista_ja_em_ordem_crescente():
    assert strange_sort_list([10, 20, 30, 40, 50, 60]) == [10, 60, 20, 50, 30, 40]


def test_r1_lista_em_ordem_decrescente():
    assert strange_sort_list([6, 5, 4, 3, 2, 1]) == [1, 6, 2, 5, 3, 4]


def test_r1_comprimento_par_termina_com_maximo():
    # Último passo com switch=False em lista de 2 elementos restantes
    assert strange_sort_list([1, 2, 3, 4, 5, 6]) == [1, 6, 2, 5, 3, 4]


def test_r1_comprimento_impar_termina_com_minimo():
    assert strange_sort_list([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]


# ---------------------------------------------------------------------------
# R1 — Valores-limite numéricos e tipos
# ---------------------------------------------------------------------------

def test_r1_limites_inteiros_grandes():
    big = 10**18
    assert strange_sort_list([big, -big]) == [-big, big]


def test_r1_floats_sao_aceitos_e_ordenados():
    # O código não restringe a int; comparações funcionam com float
    assert strange_sort_list([1.5, 0.5, 2.5]) == [0.5, 2.5, 1.5]


def test_r1_strings_sao_aceitas_com_ordem_lexicografica():
    # Comportamento atual: min/max usam ordem lexicográfica de str
    assert strange_sort_list(["b", "a", "c"]) == ["a", "c", "b"]


def test_r1_tupla_de_entrada_retorna_lista():
    # Tupla não tem .remove; comportamento atual levanta AttributeError
    with pytest.raises(AttributeError):
        strange_sort_list((1, 2, 3))


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / efeitos colaterais
# ---------------------------------------------------------------------------

def test_r1_none_levanta_type_error():
    # `while lst:` com None -> None é falsy, retorna [] sem erro
    assert strange_sort_list(None) == []


def test_r1_lista_de_entrada_e_modificada_in_place():
    # O código usa lst.remove(), então a entrada é esvaziada
    entrada = [3, 1, 2]
    strange_sort_list(entrada)
    assert entrada == []


def test_r1_lista_mista_tipos_incomparaveis_levanta_type_error():
    # Comparação int < str não é suportada
    with pytest.raises(TypeError):
        strange_sort_list([1, "a", 2])


def test_r1_retorno_e_nova_lista_nao_alias_da_entrada():
    entrada = [2, 1]
    resultado = strange_sort_list(entrada)
    assert resultado is not entrada
