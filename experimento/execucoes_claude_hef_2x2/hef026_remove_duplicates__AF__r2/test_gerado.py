import pytest
from alvo import remove_duplicates


# R1 — Remover todos os elementos que ocorrem mais de uma vez,
# mantendo a ordem original dos elementos restantes.

def test_r1_exemplo_da_docstring():
    # Caso do exemplo: 2 aparece duas vezes e é removido por completo.
    assert remove_duplicates([1, 2, 3, 2, 4]) == [1, 3, 4]


def test_r1_remove_todas_as_ocorrencias_de_um_repetido():
    # Um elemento que ocorre mais de duas vezes deve sumir inteiramente.
    assert remove_duplicates([5, 5, 5, 1]) == [1]


def test_r1_remove_repetidos_em_qualquer_posicao():
    # Repetidos no início, meio e fim devem ser todos removidos.
    assert remove_duplicates([1, 1, 2, 3, 3, 4, 5, 5]) == [2, 4]


def test_r1_mantem_ordem_original_dos_unicos():
    # A ordem relativa dos elementos que sobram deve ser preservada.
    assert remove_duplicates([4, 3, 2, 1, 3]) == [4, 2, 1]


def test_r1_lista_sem_repeticoes_permanece_igual():
    # Se nada se repete, a saída deve ter os mesmos elementos na mesma ordem.
    assert remove_duplicates([7, 1, 9, 3]) == [7, 1, 9, 3]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Fronteira: entrada vazia não tem elementos a remover.
    assert remove_duplicates([]) == []


def test_r1_lista_com_um_elemento_permanece():
    # Fronteira: um único elemento não ocorre mais de uma vez.
    assert remove_duplicates([42]) == [42]


def test_r1_todos_os_elementos_repetidos_resulta_em_lista_vazia():
    # Fronteira: quando todos ocorrem mais de uma vez, nada sobra.
    assert remove_duplicates([1, 1, 2, 2, 3, 3]) == []


def test_r1_numeros_negativos_e_zero_tratados_como_inteiros():
    # Inteiros negativos e zero seguem a mesma regra de contagem.
    assert remove_duplicates([-1, 0, -1, 0, 2]) == [2]


def test_r1_nao_modifica_a_lista_de_entrada():
    # A entrada não deve ser alterada pela função (ordem e conteúdo preservados).
    entrada = [1, 2, 3, 2, 4]
    remove_duplicates(entrada)
    assert entrada == [1, 2, 3, 2, 4]
