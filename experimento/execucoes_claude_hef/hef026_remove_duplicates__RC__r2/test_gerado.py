import pytest
from alvo import remove_duplicates


# R1 — Remover todos os elementos que ocorrem mais de uma vez,
# preservando a ordem original da entrada.


def test_r1_exemplo_da_docstring():
    # Caso documentado: 2 aparece duas vezes e deve ser removido.
    assert remove_duplicates([1, 2, 3, 2, 4]) == [1, 3, 4]


def test_r1_lista_vazia():
    # Caminho: laço e list comprehension sem iterações.
    assert remove_duplicates([]) == []


def test_r1_um_unico_elemento():
    # Limite inferior não vazio: contagem == 1 deve manter o elemento.
    assert remove_duplicates([7]) == [7]


def test_r1_sem_duplicatas_mantem_tudo_e_ordem():
    # Contagem <= 1 para todos os elementos: nada é removido.
    assert remove_duplicates([5, 1, 4, 2, 3]) == [5, 1, 4, 2, 3]


def test_r1_todos_iguais_remove_tudo():
    # Contagem > 1 para o único valor: tudo é removido.
    assert remove_duplicates([9, 9, 9, 9]) == []


def test_r1_dois_iguais_sao_removidos():
    # Limite da condição c[n] > 1: exatamente duas ocorrências são removidas.
    assert remove_duplicates([4, 4]) == []


def test_r1_par_com_valores_distintos_mantido():
    # Limite da condição c[n] <= 1 com dois elementos distintos.
    assert remove_duplicates([4, 5]) == [4, 5]


def test_r1_duplicata_apenas_no_inicio():
    assert remove_duplicates([1, 1, 2, 3]) == [2, 3]


def test_r1_duplicata_apenas_no_fim():
    assert remove_duplicates([1, 2, 3, 3]) == [1, 2]


def test_r1_duplicatas_intercaladas_preservam_ordem_dos_unicos():
    assert remove_duplicates([3, 1, 3, 2, 1, 4]) == [2, 4]


def test_r1_multiplos_valores_duplicados():
    assert remove_duplicates([1, 2, 1, 2, 3, 4, 4]) == [3]


def test_r1_negativos_e_zero():
    # Inteiros negativos e zero tratados como quaisquer outros inteiros.
    assert remove_duplicates([0, -1, 0, -2, -1, 5]) == [-2, 5]


def test_r1_ocorrencia_tripla_removida():
    # Mais de duas ocorrências também devem ser removidas.
    assert remove_duplicates([1, 2, 1, 1, 3]) == [2, 3]


def test_r1_nao_modifica_lista_original():
    # Comportamento atual: a entrada não é alterada (retorno é nova lista).
    entrada = [1, 2, 3, 2, 4]
    copia = list(entrada)
    remove_duplicates(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = remove_duplicates(entrada)
    assert resultado == entrada
    assert resultado is not entrada


def test_r1_entrada_invalida_none_levanta_erro():
    # Entrada inválida: o código atual não trata None e falha ao iterar.
    with pytest.raises(TypeError):
        remove_duplicates(None)
