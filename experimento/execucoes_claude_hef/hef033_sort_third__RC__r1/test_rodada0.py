import pytest
from alvo import sort_third


# R1: indices divisíveis por 3 são ordenados entre si; demais permanecem iguais.

def test_r1_docstring_exemplo_1():
    # Exemplo da docstring: lista de tamanho 3
    assert sort_third([1, 2, 3]) == [1, 2, 3]


def test_r1_docstring_exemplo_2():
    # Exemplo da docstring: índices 0, 3, 6 = [5, 4, 2] -> [2, 4, 5]
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


def test_r1_lista_vazia():
    # Caminho com laço/fatiamento vazio
    assert sort_third([]) == []


def test_r1_um_elemento():
    # Apenas o índice 0 (divisível por 3)
    assert sort_third([7]) == [7]


def test_r1_dois_elementos_nao_sao_alterados_fora_do_indice_zero():
    # Índice 0 é o único divisível por 3 entre 0 e 1: ordenar um elemento não muda nada
    assert sort_third([9, 1]) == [9, 1]


def test_r1_indices_divisiveis_por_3_sao_ordenados_entre_si():
    # Índices 0, 3 -> valores [4, 1] -> [1, 4]
    assert sort_third([4, 2, 3, 1]) == [1, 2, 3, 4]


def test_r1_indices_nao_divisiveis_permanecem_identicos():
    entrada = [10, 20, 30, 40, 50, 60, 70, 80]
    saida = sort_third(entrada)
    for i in range(len(entrada)):
        if i % 3 != 0:
            assert saida[i] == entrada[i], f"índice {i} deveria ser preservado"


def test_r1_indices_divisiveis_por_3_contem_mesmos_valores_ordenados():
    entrada = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    saida = sort_third(entrada)
    assert saida[::3] == sorted(entrada[::3])


def test_r1_indices_divisiveis_por_3_ja_ordenados_nao_mudam():
    assert sort_third([1, 9, 9, 2, 9, 9, 3, 9, 9]) == [1, 9, 9, 2, 9, 9, 3, 9, 9]


def test_r1_valores_duplicados_nos_indices_divisiveis():
    # Índices 0, 3, 6 = [3, 3, 1] -> [1, 3, 3]
    assert sort_third([3, 0, 0, 3, 0, 0, 1]) == [1, 0, 0, 3, 0, 0, 3]


def test_r1_valores_negativos_e_zero():
    # Índices 0, 3 = [-1, -5] -> [-5, -1]
    assert sort_third([-1, 0, 2, -5]) == [-5, 0, 2, -1]


def test_r1_nao_modifica_lista_original():
    # O código copia a entrada com list(l); a original não pode mudar
    entrada = [5, 6, 3, 4, 8, 9, 2]
    copia = list(entrada)
    sort_third(entrada)
    assert entrada == copia


def test_r1_retorna_nova_instancia():
    entrada = [1, 2, 3]
    saida = sort_third(entrada)
    assert saida is not entrada


def test_r1_preserva_tamanho_da_lista():
    entrada = list(range(20, 0, -1))
    assert len(sort_third(entrada)) == len(entrada)


def test_r1_tupla_de_entrada_retorna_lista():
    # list(l) converte qualquer iterável; a saída é sempre list
    saida = sort_third((5, 6, 3, 4, 8, 9, 2))
    assert saida == [2, 6, 3, 4, 8, 9, 5]
    assert isinstance(saida, list)


def test_r1_iteravel_nao_lista_range():
    assert sort_third(range(6)) == [0, 1, 2, 3, 4, 5]


def test_r1_string_como_iteravel():
    # list("cba...") produz lista de caracteres; índices 0 e 3 são ordenados
    assert sort_third("dbcaef") == ["a", "b", "c", "d", "e", "f"]


def test_r1_entrada_invalida_none_levanta_typeerror():
    with pytest.raises(TypeError):
        sort_third(None)


def test_r1_entrada_invalida_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        sort_third(5)


def test_r1_tipos_mistos_levantam_typeerror_na_ordenacao():
    # sorted() com tipos incomparáveis nos índices divisíveis por 3
    with pytest.raises(TypeError):
        sort_third(["a", 1, 2, 3])


def test_r1_tipos_mistos_fora_dos_indices_divisiveis_nao_falham():
    # Elementos fora dos índices divisíveis por 3 não são comparados
    assert sort_third([3, "x", "y", 1]) == [1, "x", "y", 3]


def test_r1_comprimento_dois_limite_inferior_do_laco():
    assert sort_third([2, 1]) == [2, 1]


def test_r1_comprimento_quatro_limite_com_quarto_indice_fora():
    assert sort_third([3, 9, 9, 1]) == [1, 9, 9, 3]
