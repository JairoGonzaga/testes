import pytest
from alvo import remove_duplicates


# R1: remove todos os elementos que ocorrem mais de uma vez e
# mantém a ordem relativa dos elementos restantes.


def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring
    assert remove_duplicates([1, 2, 3, 2, 4]) == [1, 3, 4]


def test_r1_lista_vazia():
    # Caminho: laço não executa, retorna lista vazia
    assert remove_duplicates([]) == []


def test_r1_um_unico_elemento():
    # Limite inferior: frequência 1 é mantida (c[n] <= 1)
    assert remove_duplicates([7]) == [7]


def test_r1_sem_duplicatas_mantem_tudo_na_ordem():
    # Todos com frequência 1: nada é removido
    assert remove_duplicates([5, 1, 9, 3]) == [5, 1, 9, 3]


def test_r1_todos_iguais_sao_removidos():
    # Frequência 2 (limite logo acima de <= 1): removido
    assert remove_duplicates([4, 4]) == []


def test_r1_frequencia_dois_e_removida():
    assert remove_duplicates([1, 1, 2]) == [2]


def test_r1_frequencia_tres_e_removida():
    assert remove_duplicates([8, 8, 8, 9]) == [9]


def test_r1_elementos_com_frequencia_dois_e_um_misturados():
    assert remove_duplicates([1, 2, 3, 2, 4, 1]) == [3, 4]


def test_r1_ordem_preservada_com_remocao_no_meio():
    assert remove_duplicates([10, 20, 30, 20, 40, 50, 30]) == [10, 40, 50]


def test_r1_duplicata_nas_extremidades():
    assert remove_duplicates([1, 2, 3, 1]) == [2, 3]


def test_r1_nao_remove_um_elemento_com_frequencia_um_entre_repetidos():
    assert remove_duplicates([2, 2, 5, 2]) == [5]


def test_r1_inteiros_negativos_e_zero():
    assert remove_duplicates([0, -1, 0, -1, -2]) == [-2]


def test_r1_inteiros_grandes():
    big = 10**18
    assert remove_duplicates([big, big + 1, big]) == [big + 1]


def test_r1_nao_modifica_lista_de_entrada():
    entrada = [1, 2, 3, 2, 4]
    copia = list(entrada)
    remove_duplicates(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = remove_duplicates(entrada)
    assert resultado is not entrada


def test_r1_entrada_invalida_none_levanta_erro():
    # Comportamento atual: Counter(None) falha com TypeError
    with pytest.raises(TypeError):
        remove_duplicates(None)


def test_r1_entrada_invalida_nao_iteravel_levanta_erro():
    with pytest.raises(TypeError):
        remove_duplicates(42)
