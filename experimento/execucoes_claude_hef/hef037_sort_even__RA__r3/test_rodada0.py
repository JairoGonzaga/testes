import pytest
from alvo import sort_even


# ---------------------------------------------------------------------------
# R1 — Índices ímpares mantêm valores; índices pares são ordenados entre si.
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_tres_elementos():
    # Exemplo da docstring: [1, 2, 3] permanece igual
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_r1_exemplo_docstring_quatro_elementos():
    # Exemplo da docstring: pares [5, 3] -> [3, 5]; ímpares 6 e 4 preservados
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


# ---------------------------------------------------------------------------
# Caminho: lista vazia (evens e odds vazios, laço não executa, sem append)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_lista_vazia():
    assert sort_even([]) == []


# ---------------------------------------------------------------------------
# Caminho: um único elemento (evens = [x], odds = [], laço não executa,
# len(evens) > len(odds) -> append do último par)
# ---------------------------------------------------------------------------

def test_r1_um_elemento_retorna_mesmo_elemento():
    assert sort_even([7]) == [7]


def test_r1_um_elemento_negativo():
    assert sort_even([-3]) == [-3]


# ---------------------------------------------------------------------------
# Caminho: dois elementos (len(evens) == len(odds) -> sem append extra)
# ---------------------------------------------------------------------------

def test_r1_dois_elementos_em_ordem_crescente():
    assert sort_even([1, 2]) == [1, 2]


def test_r1_dois_elementos_em_ordem_decrescente_nao_troca_ímpar():
    # Pares: [4] (índice 0); ímpares: [2] (índice 1). Apenas pares são ordenados.
    assert sort_even([4, 2]) == [4, 2]


# ---------------------------------------------------------------------------
# Caminho: len(evens) == len(odds) (lista de tamanho par) e
# len(evens) > len(odds) (lista de tamanho ímpar) — limite da comparação
# ---------------------------------------------------------------------------

def test_r1_tamanho_par_nao_adiciona_elemento_extra():
    resultado = sort_even([9, 1, 8, 2])
    assert len(resultado) == 4
    assert resultado == [8, 1, 9, 2]


def test_r1_tamanho_impar_adiciona_ultimo_par_no_fim():
    resultado = sort_even([9, 1, 8, 2, 7])
    assert len(resultado) == 5
    assert resultado == [7, 1, 8, 2, 9]


def test_r1_tamanho_tres_limite_superior_da_comparacao():
    # len(evens)=2 > len(odds)=1 -> entra no if
    assert sort_even([3, 1, 2]) == [2, 1, 3]


def test_r1_tamanho_cinco_limite_superior_da_comparacao():
    # len(evens)=3 > len(odds)=2 -> entra no if
    assert sort_even([5, 0, 4, 0, 3]) == [3, 0, 4, 0, 5]


# ---------------------------------------------------------------------------
# Ordenação dos pares: já ordenados, invertidos, repetidos, negativos
# ---------------------------------------------------------------------------

def test_r1_pares_ja_ordenados_permanecem():
    assert sort_even([1, 0, 2, 0, 3, 0]) == [1, 0, 2, 0, 3, 0]


def test_r1_pares_invertidos_sao_ordenados():
    assert sort_even([6, 1, 5, 2, 4, 3]) == [4, 1, 5, 2, 6, 3]


def test_r1_pares_com_valores_repetidos():
    assert sort_even([2, 9, 2, 8, 1, 7]) == [1, 9, 2, 8, 2, 7]


def test_r1_pares_com_negativos():
    assert sort_even([0, 5, -1, 6, -3, 7]) == [-3, 5, -1, 6, 0, 7]


def test_r1_valores_iguais_em_todas_posicoes():
    assert sort_even([4, 4, 4, 4]) == [4, 4, 4, 4]


# ---------------------------------------------------------------------------
# Índices ímpares são preservados exatamente (não ordenados)
# ---------------------------------------------------------------------------

def test_r1_indices_impares_nao_sao_ordenados():
    # Ímpares [9, 1, 5] não devem ser reordenados
    assert sort_even([3, 9, 2, 1, 1, 5]) == [1, 9, 2, 1, 3, 5]


def test_r1_ímpares_nao_mudam_com_pares_ordenados():
    entrada = [10, 20, 30, 40, 50, 60, 70]
    resultado = sort_even(entrada)
    assert resultado[1::2] == entrada[1::2]


# ---------------------------------------------------------------------------
# Tipos de elementos: floats, strings, misto (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_floats_sao_ordenados_nos_pares():
    assert sort_even([2.5, 1.0, 0.5, 2.0]) == [0.5, 1.0, 2.5, 2.0]


def test_r1_strings_sao_ordenadas_nos_pares():
    assert sort_even(["c", "x", "a", "y"]) == ["a", "x", "c", "y"]


# ---------------------------------------------------------------------------
# Entradas inválidas: comportamento atual ao receber tipos não-lista
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_even(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        sort_even(5)


def test_r1_pares_com_tipos_incomparaveis_levanta_type_error():
    # Mistura de int e str nos índices pares não é ordenável
    with pytest.raises(TypeError):
        sort_even([1, 0, "a", 0])


def test_r1_tupla_retorna_lista():
    # Fatiamento de tupla gera tupla; evens.sort() falha em tupla
    with pytest.raises(AttributeError):
        sort_even((3, 1, 2, 0))
