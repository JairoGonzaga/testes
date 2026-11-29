import pytest

from alvo import next_smallest


# R1 — Retorna o 2º menor elemento distinto da lista; None se não existir.


# --- Exemplos da docstring ---

def test_r1_exemplo_docstring_ordenado():
    assert next_smallest([1, 2, 3, 4, 5]) == 2


def test_r1_exemplo_docstring_desordenado():
    assert next_smallest([5, 1, 4, 3, 2]) == 2


def test_r1_exemplo_docstring_lista_vazia_retorna_none():
    assert next_smallest([]) is None


def test_r1_exemplo_docstring_duplicados_retorna_none():
    assert next_smallest([1, 1]) is None


# --- Caminho: len(lst) < 2 (ramo None) ---

def test_r1_lista_vazia_retorna_none():
    assert next_smallest([]) is None


def test_r1_um_elemento_retorna_none():
    assert next_smallest([7]) is None


def test_r1_um_elemento_negativo_retorna_none():
    assert next_smallest([-3]) is None


def test_r1_um_elemento_zero_retorna_none():
    assert next_smallest([0]) is None


def test_r1_dois_elementos_iguais_retorna_none():
    # Limite: após set(), resta apenas 1 elemento distinto -> len < 2
    assert next_smallest([1, 1]) is None


def test_r1_muitos_elementos_iguais_retorna_none():
    assert next_smallest([4, 4, 4, 4, 4]) is None


def test_r1_zero_repetido_retorna_none():
    assert next_smallest([0, 0, 0]) is None


# --- Caminho: len(lst) >= 2 (ramo lst[1]) ---

def test_r1_limite_exatamente_dois_distintos():
    # Limite inferior do ramo não-None: exatamente 2 elementos distintos
    assert next_smallest([1, 2]) == 2


def test_r1_limite_dois_distintos_desordenados():
    assert next_smallest([2, 1]) == 2


def test_r1_dois_distintos_com_duplicata_retorna_segundo_distinto():
    # Duplicatas não contam como "2º menor" distinto
    assert next_smallest([1, 1, 2]) == 2


def test_r1_duplicatas_nao_deslocam_segundo_menor():
    assert next_smallest([3, 1, 1, 1, 2, 2]) == 2


def test_r1_menor_repetido_depois_do_segundo():
    assert next_smallest([1, 5, 1, 3, 3]) == 3


def test_r1_tres_distintos_retorna_segundo_menor():
    assert next_smallest([10, 20, 30]) == 20


def test_r1_tres_distintos_fora_de_ordem():
    assert next_smallest([30, 10, 20]) == 20


def test_r1_muitos_distintos_retorna_segundo_menor():
    assert next_smallest([9, 8, 7, 6, 5, 4, 3, 2, 1, 0]) == 1


# --- Valores negativos e misturados ---

def test_r1_negativos_retorna_segundo_menor():
    assert next_smallest([-1, -5, -3, 0]) == -3


def test_r1_todos_negativos():
    assert next_smallest([-10, -20, -30]) == -20


def test_r1_negativo_e_positivo_dois_distintos():
    assert next_smallest([-1, 1]) == 1


def test_r1_zero_como_segundo_menor():
    assert next_smallest([-2, 0, 5]) == 0


def test_r1_zero_como_menor_e_segundo_positivo():
    assert next_smallest([0, 3, 1]) == 1


def test_r1_zero_e_negativo_dois_distintos():
    assert next_smallest([0, -1]) == 0


# --- Ordem e posição não alteram o resultado ---

def test_r1_independe_da_ordem_de_entrada():
    assert next_smallest([4, 2, 9, 1, 7]) == 2
    assert next_smallest([1, 7, 9, 4, 2]) == 2


def test_r1_lista_crescente_e_decrescente_iguais():
    assert next_smallest([1, 2, 3, 4]) == next_smallest([4, 3, 2, 1]) == 2


# --- Valores grandes e limites numéricos ---

def test_r1_inteiros_grandes():
    assert next_smallest([10**12, 10**9, 10**15]) == 10**12


def test_r1_inteiros_grandes_negativos():
    assert next_smallest([-(10**12), -(10**9), -(10**15)]) == -(10**12)


# --- Entradas inválidas / tipos não inteiros ---

def test_r1_none_como_entrada_levanta_type_error():
    # sorted(set(None)) falha: comportamento atual é exceção
    with pytest.raises(TypeError):
        next_smallest(None)


def test_r1_inteiro_como_entrada_levanta_type_error():
    with pytest.raises(TypeError):
        next_smallest(5)


def test_r1_lista_com_none_levanta_type_error():
    # Comparação entre None e int no sorted levanta TypeError
    with pytest.raises(TypeError):
        next_smallest([1, None, 2])


def test_r1_lista_com_strings_levanta_type_error():
    with pytest.raises(TypeError):
        next_smallest(["a", 1, 2])


def test_r1_strings_puras_comparaveis_retorna_segundo_em_ordem_lexicografica():
    # Comportamento atual aceita strings (ordenação lexicográfica)
    assert next_smallest(["b", "a", "c"]) == "b"


def test_r1_float_misturado_com_int():
    # 1 == 1.0 no set, então apenas um distinto; 2.5 é o segundo
    assert next_smallest([1, 1.0, 2.5]) == 2.5


def test_r1_floats_retorna_segundo_menor():
    assert next_smallest([0.5, 0.1, 0.3]) == 0.3


def test_r1_tupla_como_entrada_funciona():
    # sorted aceita qualquer iterável; comportamento atual
    assert next_smallest((3, 1, 2)) == 2


def test_r1_generator_como_entrada_funciona():
    assert next_smallest(x for x in [5, 3, 4]) == 4
