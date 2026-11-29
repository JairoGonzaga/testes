import pytest
from alvo import remove_duplicates


# R1 — Remover todos os elementos que ocorrem mais de uma vez,
# mantendo a ordem original da entrada.


def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring
    assert remove_duplicates([1, 2, 3, 2, 4]) == [1, 3, 4]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Caminho: Counter vazio, comprehensão não itera
    assert remove_duplicates([]) == []


def test_r1_elemento_unico_e_mantido():
    # Caminho: c[n] == 1 (lado <= 1, verdadeiro)
    assert remove_duplicates([7]) == [7]


def test_r1_elemento_repetido_unico_e_removido():
    # Caminho: c[n] == 2 (lado <= 1, falso)
    assert remove_duplicates([7, 7]) == []


def test_r1_contagem_tres_e_removida():
    # Limite: c[n] == 3 > 1
    assert remove_duplicates([5, 5, 5]) == []


def test_r1_limite_contagem_um_versus_dois():
    # Fronteira do operador <=: contagem 1 mantida, contagem 2 removida
    assert remove_duplicates([1, 2, 2]) == [1]


def test_r1_todos_unicos_preserva_lista_inteira():
    assert remove_duplicates([4, 1, 9, 3]) == [4, 1, 9, 3]


def test_r1_todos_repetidos_resulta_em_vazio():
    assert remove_duplicates([1, 1, 2, 2, 3, 3]) == []


def test_r1_preserva_ordem_da_primeira_ocorrencia_de_unicos():
    # Ordem relativa dos únicos mantida conforme a entrada
    assert remove_duplicates([9, 8, 7, 8, 9, 6]) == [7, 6]


def test_r1_ordem_de_entrada_nao_e_reordenada():
    # Elementos únicos em ordem decrescente permanecem decrescentes
    assert remove_duplicates([5, 4, 3, 2, 1]) == [5, 4, 3, 2, 1]


def test_r1_inteiros_negativos_e_zero():
    assert remove_duplicates([0, -1, -1, 0, 2]) == [2]


def test_r1_negativos_unicos_mantidos():
    assert remove_duplicates([-3, -2, -1]) == [-3, -2, -1]


def test_r1_nao_modifica_lista_de_entrada():
    entrada = [1, 2, 3, 2, 4]
    copia = list(entrada)
    remove_duplicates(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = remove_duplicates(entrada)
    assert resultado is not entrada


def test_r1_repetido_no_inicio_e_no_fim():
    assert remove_duplicates([2, 1, 3, 2]) == [1, 3]


def test_r1_grande_volume_com_mistura():
    entrada = [1] * 5 + [2] + [3] * 2 + [4]
    assert remove_duplicates(entrada) == [2, 4]


def test_r1_entrada_invalida_nao_lista_levanta_erro():
    # O código usa collections.Counter e iteração; tipos não iteráveis falham
    with pytest.raises(TypeError):
        remove_duplicates(None)


def test_r1_entrada_invalida_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        remove_duplicates(5)


def test_r1_elementos_nao_hasheaveis_levantam_erro():
    # Counter exige elementos hasheáveis
    with pytest.raises(TypeError):
        remove_duplicates([[1], [1], [2]])
