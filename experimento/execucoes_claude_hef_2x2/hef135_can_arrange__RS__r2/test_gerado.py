import pytest
from alvo import can_arrange


# R1 — Retorna o maior índice i tal que arr[i] < arr[i-1]; senão -1.

# --- Exemplos da docstring ---

def test_r1_exemplo_docstring_retorna_indice_3():
    assert can_arrange([1, 2, 4, 3, 5]) == 3


def test_r1_exemplo_docstring_sem_descida_retorna_menos_1():
    assert can_arrange([1, 2, 3]) == -1


# --- Caminho: lista vazia (laço não executa) ---

def test_r1_lista_vazia_retorna_menos_1():
    assert can_arrange([]) == -1


# --- Caminho: lista com um elemento (laço não executa) ---

def test_r1_um_elemento_retorna_menos_1():
    assert can_arrange([7]) == -1


def test_r1_um_elemento_zero_retorna_menos_1():
    assert can_arrange([0]) == -1


def test_r1_um_elemento_negativo_retorna_menos_1():
    assert can_arrange([-5]) == -1


# --- Caminho: dois elementos ---

def test_r1_dois_crescentes_retorna_menos_1():
    assert can_arrange([1, 2]) == -1


def test_r1_dois_decrescentes_retorna_indice_1():
    assert can_arrange([2, 1]) == 1


def test_r1_dois_elementos_negativos_decrescentes_retorna_1():
    assert can_arrange([-1, -2]) == 1


# --- Caminho: if nunca verdadeiro (ordem estritamente crescente) ---

def test_r1_crescente_longa_retorna_menos_1():
    assert can_arrange([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == -1


def test_r1_crescente_com_negativos_retorna_menos_1():
    assert can_arrange([-10, -5, -1, 0, 3, 8]) == -1


# --- Caminho: if verdadeiro ao menos uma vez; ind guarda o último ---

def test_r1_unica_descida_no_inicio_retorna_indice_1():
    assert can_arrange([3, 1, 2, 4]) == 1


def test_r1_unica_descida_no_fim_retorna_ultimo_indice():
    assert can_arrange([1, 2, 3, 0]) == 3


def test_r1_descida_no_meio_retorna_indice_da_descida():
    assert can_arrange([1, 3, 2, 4, 5]) == 2


def test_r1_multiplas_descidas_retorna_maior_indice():
    # descidas em i=1 (2<3... 1<3) e i=3 (2<4)
    assert can_arrange([3, 1, 4, 2, 5]) == 3


def test_r1_multiplas_descidas_consecutivas_retorna_ultimo():
    # arr[1]<arr[0], arr[2]<arr[1], arr[3]<arr[2]
    assert can_arrange([5, 4, 3, 2]) == 3


def test_r1_descidas_em_todas_as_posicoes_retorna_ultimo_indice():
    assert can_arrange([9, 8, 7, 6, 5, 4]) == 5


# --- Valores-limite da comparação arr[i] < arr[i-1] ---

def test_r1_limite_igualdade_nao_conta_como_descida():
    # Código usa '<' estrito: valor igual ao anterior não gera índice
    # (a regra da docstring assume ausência de duplicatas; aqui fixamos o comportamento atual)
    assert can_arrange([1, 1]) == -1


def test_r1_limite_igualdade_no_meio_nao_altera_resultado():
    assert can_arrange([1, 1, 2, 3]) == -1


def test_r1_limite_diferenca_minima_descida_conta():
    assert can_arrange([1, 0]) == 1


def test_r1_limite_diferenca_minima_subida_nao_conta():
    assert can_arrange([0, 1]) == -1


def test_r1_limite_igualdade_seguida_de_descida_retorna_indice_da_descida():
    assert can_arrange([2, 2, 1]) == 2


def test_r1_limite_descida_seguida_de_igualdade_retorna_indice_da_descida():
    assert can_arrange([2, 1, 1]) == 1


def test_r1_limite_igualdade_em_todas_posicoes_retorna_menos_1():
    assert can_arrange([4, 4, 4, 4]) == -1


# --- Tipos de entrada e valores especiais ---

def test_r1_valores_negativos_e_positivos_misturados():
    assert can_arrange([-3, -1, -2, 0]) == 2


def test_r1_valores_float_descida_detectada():
    assert can_arrange([1.5, 2.5, 2.0, 3.0]) == 2


def test_r1_valores_float_crescente_retorna_menos_1():
    assert can_arrange([0.1, 0.2, 0.3]) == -1


def test_r1_tupla_como_entrada_funciona_com_indexacao():
    assert can_arrange((1, 2, 4, 3, 5)) == 3


def test_r1_tupla_crescente_retorna_menos_1():
    assert can_arrange((1, 2, 3)) == -1


def test_r1_string_ordenada_lexicograficamente_comparada_por_caractere():
    # Comparação de str com '<' segue ordem lexicográfica
    assert can_arrange(["a", "c", "b"]) == 2


def test_r1_lista_de_strings_crescente_retorna_menos_1():
    assert can_arrange(["a", "b", "c"]) == -1


# --- Entradas inválidas (comportamento atual: propaga exceções nativas) ---

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        can_arrange(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        can_arrange(5)


def test_r1_lista_com_tipos_incomparaveis_levanta_type_error():
    with pytest.raises(TypeError):
        can_arrange([1, "a", 2])


def test_r1_lista_com_none_levanta_type_error():
    with pytest.raises(TypeError):
        can_arrange([1, None, 3])
