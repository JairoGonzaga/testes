import pytest
from alvo import sort_even


# ---------------------------------------------------------------------------
# R1 — Índices ímpares permanecem iguais; índices pares são ordenados
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_tres_elementos():
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_r1_exemplo_docstring_quatro_elementos():
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_r1_ordena_pares_mantendo_impares_fixos():
    # pares: [9, 1, 4] -> [1, 4, 9]; ímpares fixos: 8, 7
    assert sort_even([9, 8, 1, 7, 4]) == [1, 8, 4, 7, 9]


def test_r1_lista_ja_ordenada_nos_pares_nao_muda():
    assert sort_even([1, 10, 2, 20, 3, 30]) == [1, 10, 2, 20, 3, 30]


def test_r1_pares_em_ordem_decrescente_sao_ordenados():
    assert sort_even([6, 5, 4, 3, 2, 1]) == [2, 5, 4, 3, 6, 1]


def test_r1_valores_repetidos_nos_pares():
    assert sort_even([3, 0, 3, 0, 1, 0]) == [1, 0, 3, 0, 3, 0]


def test_r1_numeros_negativos_nos_pares():
    assert sort_even([0, 1, -5, 2, -10, 3]) == [-10, 1, -5, 2, 0, 3]


def test_r1_valores_float_misturados_com_int():
    assert sort_even([2.5, 1, 1.5, 2]) == [1.5, 1, 2.5, 2]


def test_r1_strings_sao_ordenadas_lexicograficamente_nos_pares():
    assert sort_even(["c", "x", "a", "y", "b"]) == ["a", "x", "b", "y", "c"]


def test_r1_nao_modifica_lista_original():
    original = [5, 6, 3, 4]
    copia = list(original)
    sort_even(original)
    assert original == copia


# ---------------------------------------------------------------------------
# R1 — Caminho: lista vazia (laço não executa, sem sobra)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_lista_vazia():
    assert sort_even([]) == []


# ---------------------------------------------------------------------------
# R1 — Caminho: um único elemento (evens com 1, odds vazio, sobra)
# ---------------------------------------------------------------------------

def test_r1_um_elemento_retorna_o_mesmo_elemento():
    assert sort_even([7]) == [7]


# ---------------------------------------------------------------------------
# R1 — Caminho: dois elementos (len(evens) == len(odds), sem sobra)
# ---------------------------------------------------------------------------

def test_r1_dois_elementos_ordenados_nao_trocam():
    assert sort_even([1, 2]) == [1, 2]


def test_r1_dois_elementos_com_pares_fora_de_ordem():
    # pares: [4] (único), ímpares: [2] -> sem troca de pares
    assert sort_even([4, 2]) == [4, 2]


# ---------------------------------------------------------------------------
# R1 — Caminho: comprimento par (len(evens) == len(odds), sem sobra)
# ---------------------------------------------------------------------------

def test_r1_comprimento_par_sem_sobra_de_pares():
    assert sort_even([4, 3, 2, 1]) == [2, 3, 4, 1]


def test_r1_comprimento_par_seis_elementos():
    assert sort_even([8, 7, 6, 5, 4, 3]) == [4, 7, 6, 5, 8, 3]


# ---------------------------------------------------------------------------
# R1 — Caminho: comprimento ímpar (len(evens) > len(odds), sobra de par)
# ---------------------------------------------------------------------------

def test_r1_comprimento_impar_sobra_um_par_no_fim():
    # pares: [3, 1, 2] -> [1, 2, 3]; ímpares: [9, 8]
    assert sort_even([3, 9, 1, 8, 2]) == [1, 9, 2, 8, 3]


def test_r1_comprimento_tres_sobra_par_ordenado():
    assert sort_even([3, 2, 1]) == [1, 2, 3]


def test_r1_comprimento_cinco_sobra_par_maior_ao_final():
    assert sort_even([9, 1, 5, 2, 7]) == [5, 1, 7, 2, 9]


def test_r1_sobra_usa_ultimo_par_apos_ordenacao():
    # pares ordenados: [1, 2, 9]; ímpares: [0, 0]; sobra deve ser 9
    assert sort_even([9, 0, 1, 0, 2]) == [1, 0, 2, 0, 9]


# ---------------------------------------------------------------------------
# R1 — Caminho: entrada inválida / não-lista
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_even(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        sort_even(5)




def test_r1_string_nao_e_lista_e_levanta_erro_na_ordenacao():
    # strings são sequências: fatiamento funciona, mas .sort() não existe em str
    with pytest.raises(AttributeError):
        sort_even("abcd")


def test_r1_tupla_levanta_attribute_error():
    # tupla não possui .sort()
    with pytest.raises(AttributeError):
        sort_even((3, 2, 1))
