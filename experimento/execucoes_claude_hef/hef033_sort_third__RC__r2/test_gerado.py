import pytest
from alvo import sort_third


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_1_lista_ja_ordenada():
    assert sort_third([1, 2, 3]) == [1, 2, 3]


def test_r1_docstring_exemplo_2_ordena_apenas_posicoes_multiplas_de_3():
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


# ---------------------------------------------------------------------------
# R1 — Posições não divisíveis por 3 permanecem inalteradas
# ---------------------------------------------------------------------------

def test_r1_posicoes_nao_divisiveis_por_3_sao_preservadas():
    entrada = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    saida = sort_third(entrada)
    for i in range(len(entrada)):
        if i % 3 != 0:
            assert saida[i] == entrada[i]


def test_r1_posicoes_divisiveis_por_3_contem_os_mesmos_valores_ordenados():
    entrada = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    saida = sort_third(entrada)
    assert saida[::3] == sorted(entrada[::3])


# ---------------------------------------------------------------------------
# R1 — Caminhos de borda do slicing [::3]
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_lista_vazia():
    assert sort_third([]) == []


def test_r1_lista_com_um_elemento_retorna_igual():
    assert sort_third([42]) == [42]


def test_r1_lista_com_dois_elementos_nao_altera_ordem_das_posicoes_fora_do_slice():
    # Índice 0 é divisível por 3; índice 1 não é.
    assert sort_third([2, 1]) == [2, 1]


def test_r1_lista_com_tres_elementos_ordena_somente_indice_zero():
    # Só o índice 0 pertence ao slice [::3] para len == 3.
    assert sort_third([3, 2, 1]) == [3, 2, 1]


def test_r1_lista_com_quatro_elementos_ordena_indices_0_e_3():
    assert sort_third([4, 2, 3, 1]) == [1, 2, 3, 4]


def test_r1_lista_com_quatro_elementos_ja_ordenados_no_slice_nao_muda():
    assert sort_third([1, 9, 9, 2]) == [1, 9, 9, 2]


def test_r1_lista_com_cinco_elementos_nao_divisiveis_preservados():
    entrada = [5, 4, 3, 2, 1]
    # Slice [::3] -> índices 0 e 3: valores 5 e 2 -> ordenados 2 e 5.
    assert sort_third(entrada) == [2, 4, 3, 5, 1]


# ---------------------------------------------------------------------------
# R1 — Valores repetidos e negativos
# ---------------------------------------------------------------------------



def test_r1_valores_negativos_sao_ordenados_no_slice():
    assert sort_third([0, 0, 0, -1, 0, 0, -5]) == [-5, 0, 0, -1, 0, 0, 0]


def test_r1_lista_de_negativos_e_positivos_mistos():
    assert sort_third([-3, 10, -1, 2, 7, 0, 4]) == [-3, 10, -1, 2, 7, 0, 4]


# ---------------------------------------------------------------------------
# R1 — Não modifica a lista de entrada (código copia com list(l))
# ---------------------------------------------------------------------------

def test_r1_nao_modifica_lista_original():
    entrada = [5, 6, 3, 4, 8, 9, 2]
    copia = list(entrada)
    sort_third(entrada)
    assert entrada == copia


def test_r1_retorna_nova_instancia_de_lista():
    entrada = [1, 2, 3]
    saida = sort_third(entrada)
    assert saida is not entrada


# ---------------------------------------------------------------------------
# R1 — Aceita outros iteráveis que list() converte (tuple)
# ---------------------------------------------------------------------------

def test_r1_aceita_tupla_e_retorna_lista():
    saida = sort_third((5, 6, 3, 4, 8, 9, 2))
    assert saida == [2, 6, 3, 4, 8, 9, 5]
    assert isinstance(saida, list)


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: TypeError)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_third(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        sort_third(5)
