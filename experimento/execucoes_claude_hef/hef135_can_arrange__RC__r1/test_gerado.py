import pytest
from alvo import can_arrange


# ---------------------------------------------------------------------------
# R1 — Retorna o maior índice i tal que arr[i] < arr[i-1]; senão -1.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_retorna_indice_3():
    assert can_arrange([1, 2, 4, 3, 5]) == 3


def test_r1_exemplo_docstring_sem_descida_retorna_menos_1():
    assert can_arrange([1, 2, 3]) == -1


# Caminho: laço não executa (lista vazia ou um elemento)
def test_r1_lista_vazia_retorna_menos_1():
    assert can_arrange([]) == -1


def test_r1_um_elemento_retorna_menos_1():
    assert can_arrange([7]) == -1


# Caminho: if nunca verdadeiro (crescente estrito)
def test_r1_dois_elementos_crescentes_retorna_menos_1():
    assert can_arrange([1, 2]) == -1


def test_r1_crescente_longo_retorna_menos_1():
    assert can_arrange([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == -1


# Caminho: if verdadeiro uma única vez
def test_r1_dois_elementos_decrescentes_retorna_1():
    assert can_arrange([2, 1]) == 1


def test_r1_descida_no_inicio_retorna_1():
    assert can_arrange([3, 1, 2]) == 1


def test_r1_descida_no_fim_retorna_ultimo_indice():
    assert can_arrange([1, 2, 3, 0]) == 3


def test_r1_descida_no_meio_retorna_indice_do_meio():
    assert can_arrange([1, 3, 2, 4]) == 2


# Caminho: if verdadeiro várias vezes -> retorna o MAIOR índice


def test_r1_duas_descidas_retorna_a_segunda():
    assert can_arrange([1, 0, 2, 1]) == 3


def test_r1_descidas_consecutivas_retorna_ultimo_indice():
    assert can_arrange([4, 3, 2, 1]) == 3


# Valores-limite da comparação arr[i] < arr[i-1]
def test_r1_limite_menor_por_um_dispara_condicao():
    # arr[1]=4 < arr[0]=5 -> índice 1
    assert can_arrange([5, 4]) == 1


def test_r1_limite_igual_nao_dispara_condicao():
    # Valores duplicados: arr[1] == arr[0] não é menor -> -1
    assert can_arrange([5, 5]) == -1


def test_r1_limite_maior_por_um_nao_dispara_condicao():
    assert can_arrange([5, 6]) == -1


def test_r1_limite_negativos_descida_retorna_indice():
    assert can_arrange([-1, -2]) == 1


def test_r1_limite_negativos_crescentes_retorna_menos_1():
    assert can_arrange([-3, -2, -1]) == -1


def test_r1_limite_zero_descida_retorna_indice():
    assert can_arrange([0, -1]) == 1


def test_r1_floats_com_descida_retorna_indice():
    assert can_arrange([1.5, 2.5, 2.0]) == 2


def test_r1_floats_crescentes_retorna_menos_1():
    assert can_arrange([1.0, 1.5, 2.0]) == -1


# Comparação de strings (ordem lexicográfica, comportamento atual)
def test_r1_strings_com_descida_lexicografica_retorna_indice():
    assert can_arrange(["b", "a"]) == 1


def test_r1_strings_crescentes_retorna_menos_1():
    assert can_arrange(["a", "b", "c"]) == -1


# Entradas inválidas: o código não as trata explicitamente
def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        can_arrange(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        can_arrange(5)


def test_r1_elementos_incomparaveis_levantam_type_error():
    with pytest.raises(TypeError):
        can_arrange([1, "a"])


# Duplicatas (fora do contrato da docstring, mas comportamento atual fixado)
def test_r1_duplicatas_com_descida_depois_retorna_indice():
    assert can_arrange([1, 1, 0]) == 2


def test_r1_duplicatas_sem_descida_retorna_menos_1():
    assert can_arrange([1, 1, 1]) == -1


# Entrada com tupla (sequência indexável)
def test_r1_tupla_com_descida_retorna_indice():
    assert can_arrange((1, 3, 2)) == 2


def test_r1_tupla_crescente_retorna_menos_1():
    assert can_arrange((1, 2, 3)) == -1
