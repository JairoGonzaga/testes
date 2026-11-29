import pytest

from alvo import sort_even


# R1 — Pares (índices pares) são ordenados; ímpares permanecem nas mesmas posições.

def test_r1_exemplo_da_docstring_lista_curta_sem_mudanca():
    # Exemplo 1 da docstring: [1, 2, 3] -> [1, 2, 3]
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_r1_exemplo_da_docstring_lista_par_com_reordenacao():
    # Exemplo 2 da docstring: [5, 6, 3, 4] -> [3, 6, 5, 4]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_r1_indices_impares_permanecem_inalterados():
    entrada = [9, 1, 7, 2, 5, 3]
    resultado = sort_even(entrada)
    assert resultado[1::2] == entrada[1::2]


def test_r1_valores_pares_ordenados_crescentemente():
    entrada = [9, 1, 7, 2, 5, 3]
    resultado = sort_even(entrada)
    assert resultado[::2] == sorted(entrada[::2])


def test_r1_preserva_multiconjunto_de_valores():
    entrada = [9, 1, 7, 2, 5, 3, 0]
    resultado = sort_even(entrada)
    assert sorted(resultado) == sorted(entrada)


# R1 — Caminho: lista vazia (laço não executa, sem cauda).

def test_r1_lista_vazia_retorna_lista_vazia():
    assert sort_even([]) == []


# R1 — Caminho: um único elemento (evens com 1, odds vazia, cauda anexada).

def test_r1_um_elemento_retorna_o_proprio_elemento():
    assert sort_even([42]) == [42]


# R1 — Caminho: dois elementos (evens == odds em tamanho, sem cauda).

def test_r1_dois_elementos_ordenacao_do_indice_par():
    assert sort_even([2, 1]) == [2, 1]


def test_r1_dois_elementos_ja_ordenados_pelo_indice_par():
    assert sort_even([1, 2]) == [1, 2]


# R1 — Caminho: len(evens) > len(odds) (cauda com evens[-1]) e igual (sem cauda).

def test_r1_tamanho_impar_anexa_ultimo_par_ordenado():
    # evens = [5, 3, 1] -> ordenado [1, 3, 5]; odds = [6, 4]
    assert sort_even([5, 6, 3, 4, 1]) == [1, 6, 3, 4, 5]


def test_r1_tamanho_par_nao_anexa_cauda():
    resultado = sort_even([5, 6, 3, 4])
    assert len(resultado) == 4


def test_r1_tamanho_impar_resultado_tem_mesmo_tamanho_da_entrada():
    entrada = [5, 6, 3, 4, 1]
    assert len(sort_even(entrada)) == len(entrada)


def test_r1_tamanho_impar_maior_que_um_usa_ultimo_par_ordenado():
    entrada = [4, 0, 3, 0, 2, 0, 1]
    resultado = sort_even(entrada)
    assert resultado == [1, 0, 2, 0, 3, 0, 4]


# R1 — Valores-limite do laço / zip: 3 elementos (evens 2, odds 1).

def test_r1_tres_elementos_cauda_com_maior_par_ordenado_no_fim():
    assert sort_even([3, 0, 1]) == [1, 0, 3]


# R1 — Duplicatas e valores negativos/zero.

def test_r1_valores_repetidos_em_indices_pares():
    entrada = [2, 9, 2, 9, 1]
    assert sort_even(entrada) == [1, 9, 2, 9, 2]


def test_r1_valores_negativos_e_zero_nos_pares():
    entrada = [0, -1, -5, 2, -3, 4]
    assert sort_even(entrada) == [-5, -1, -3, 2, 0, 4]


# R1 — Tipos de elementos: strings e floats (comparáveis entre si).

def test_r1_strings_nos_indices_pares_sao_ordenadas():
    entrada = ["c", "x", "a", "y", "b"]
    assert sort_even(entrada) == ["a", "x", "b", "y", "c"]


def test_r1_floats_nos_indices_pares_sao_ordenados():
    entrada = [2.5, 1.0, 0.5, 9.0]
    assert sort_even(entrada) == [0.5, 1.0, 2.5, 9.0]


# R1 — Não modifica a lista de entrada (evens = l[::2] é cópia).

def test_r1_nao_altera_lista_original():
    entrada = [5, 6, 3, 4]
    copia = list(entrada)
    sort_even(entrada)
    assert entrada == copia


# R1 — Entradas inválidas: tipos não suportados levantam erro.

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_even(None)




def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        sort_even(5)
