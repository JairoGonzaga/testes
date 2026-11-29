import pytest
from alvo import remove_duplicates


# R1 — Remove todos os elementos que ocorrem mais de uma vez,
# preservando a ordem original da entrada.


def test_r1_exemplo_da_docstring():
    # Caso exato do exemplo da especificação.
    assert remove_duplicates([1, 2, 3, 2, 4]) == [1, 3, 4]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Caminho: laço não executa, Counter vazio.
    assert remove_duplicates([]) == []


def test_r1_elemento_unico_e_mantido():
    # Caminho: c[n] == 1 satisfaz c[n] <= 1 (limite inferior do filtro).
    assert remove_duplicates([7]) == [7]


def test_r1_elemento_repetido_duas_vezes_e_removido():
    # Caminho: c[n] == 2 viola c[n] <= 1 (limite superior do filtro).
    assert remove_duplicates([5, 5]) == []


def test_r1_elemento_repetido_tres_vezes_e_removido():
    assert remove_duplicates([4, 4, 4]) == []


def test_r1_todos_os_elementos_distintos_sao_mantidos():
    assert remove_duplicates([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_r1_todos_os_elementos_iguais_resultam_vazio():
    assert remove_duplicates([9, 9, 9, 9]) == []


def test_r1_preserva_ordem_da_primeira_ocorrencia_de_unicos():
    # Ordem dos elementos únicos deve seguir a ordem da entrada.
    assert remove_duplicates([10, 30, 20, 40]) == [10, 30, 20, 40]


def test_r1_ordem_invertida_dos_unicos_e_preservada():
    assert remove_duplicates([5, 4, 3, 2, 1]) == [5, 4, 3, 2, 1]


def test_r1_remove_duplicado_no_inicio():
    assert remove_duplicates([1, 1, 2, 3]) == [2, 3]


def test_r1_remove_duplicado_no_fim():
    assert remove_duplicates([2, 3, 3]) == [2]


def test_r1_remove_duplicado_no_meio():
    assert remove_duplicates([1, 2, 2, 3]) == [1, 3]


def test_r1_mistura_de_unicos_e_duplicados_intercalados():
    assert remove_duplicates([1, 2, 1, 3, 2, 4]) == [3, 4]


def test_r1_duplicados_nao_adjacentes_sao_removidos():
    assert remove_duplicates([1, 2, 3, 1, 4, 3]) == [2, 4]


def test_r1_numeros_negativos_tratados_como_inteiros():
    assert remove_duplicates([-1, -2, -1, 0, 3]) == [-2, 0, 3]


def test_r1_zero_repetido_e_removido():
    assert remove_duplicates([0, 0, 1]) == [1]


def test_r1_zero_unico_e_mantido():
    assert remove_duplicates([0, 1, 2]) == [0, 1, 2]


def test_r1_inteiros_grandes():
    big = 10**18
    assert remove_duplicates([big, big + 1, big]) == [big + 1]


def test_r1_lista_com_um_unico_elemento_repetido_muitas_vezes():
    assert remove_duplicates([8] * 100) == []


def test_r1_nao_modifica_lista_original():
    # Comportamento atual: a entrada não é alterada (apenas lida).
    entrada = [1, 2, 2, 3]
    remove_duplicates(entrada)
    assert entrada == [1, 2, 2, 3]


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = remove_duplicates(entrada)
    assert resultado is not entrada
    assert resultado == [1, 2, 3]


def test_r1_retorno_e_do_tipo_list():
    assert isinstance(remove_duplicates([1, 2, 2]), list)


def test_r1_tipo_de_entrada_invalido_none_levanta_erro():
    # O código atual não trata None: Counter(None) gera TypeError.
    with pytest.raises(TypeError):
        remove_duplicates(None)


def test_r1_entrada_nao_iteravel_levanta_erro():
    with pytest.raises(TypeError):
        remove_duplicates(5)


def test_r1_elementos_nao_hashaveis_levantam_erro():
    # Counter exige elementos hashable; listas aninhadas falham.
    with pytest.raises(TypeError):
        remove_duplicates([[1], [1]])
