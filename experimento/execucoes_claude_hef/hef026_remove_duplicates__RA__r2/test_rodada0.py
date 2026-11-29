import pytest
from alvo import remove_duplicates


# R1: remove todos os elementos que ocorrem mais de uma vez,
# preservando a ordem de entrada.


def test_r1_exemplo_da_docstring():
    assert remove_duplicates([1, 2, 3, 2, 4]) == [1, 3, 4]


def test_r1_lista_vazia():
    assert remove_duplicates([]) == []


def test_r1_um_unico_elemento():
    assert remove_duplicates([7]) == [7]


def test_r1_sem_duplicatas_retorna_todos_na_mesma_ordem():
    assert remove_duplicates([5, 1, 4, 2, 3]) == [5, 1, 4, 2, 3]


def test_r1_todos_os_elementos_duplicados_resulta_em_lista_vazia():
    assert remove_duplicates([1, 1, 2, 2, 3, 3]) == []


def test_r1_elemento_aparece_exatamente_duas_vezes_e_e_removido():
    assert remove_duplicates([9, 1, 9]) == [1]


def test_r1_elemento_aparece_tres_vezes_e_e_removido():
    assert remove_duplicates([4, 4, 4, 5]) == [5]


def test_r1_elemento_unico_no_inicio_e_no_fim_e_mantido():
    assert remove_duplicates([1, 2, 2, 3]) == [1, 3]


def test_r1_duplicata_nao_consecutiva_e_removida():
    assert remove_duplicates([1, 2, 1, 3, 2, 4]) == [3, 4]


def test_r1_preserva_ordem_relativa_dos_unicos():
    assert remove_duplicates([10, 30, 20, 40, 30, 10, 50]) == [20, 40, 50]


def test_r1_zero_e_negativos_tratados_como_inteiros_comuns():
    assert remove_duplicates([0, -1, 0, -2, -1, 3]) == [-2, 3]


def test_r1_nao_modifica_lista_de_entrada():
    entrada = [1, 2, 3, 2, 4]
    copia = list(entrada)
    remove_duplicates(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = remove_duplicates(entrada)
    assert resultado is not entrada


def test_r1_inteiros_grandes():
    assert remove_duplicates([10**12, 10**12, 10**15]) == [10**15]


def test_r1_lista_grande_com_muitos_duplicados():
    entrada = list(range(1000)) + list(range(500))
    esperado = list(range(500, 1000))
    assert remove_duplicates(entrada) == esperado


# Entradas inválidas: a implementação não faz validação explícita de tipo.
# Fixa-se o comportamento atual, que é levantar TypeError para entradas
# que não são iteráveis.


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        remove_duplicates(None)


def test_r1_entrada_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        remove_duplicates(5)
