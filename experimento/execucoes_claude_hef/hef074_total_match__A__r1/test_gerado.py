import pytest
from alvo import total_match


# R1 — Retorna a lista cuja soma total de caracteres é menor que a da outra.
# Em caso de empate, retorna a primeira lista.

def test_r1_listas_vazias_retornam_lista_vazia():
    # Exemplo: total_match([], []) ➞ []
    assert total_match([], []) == []


def test_r1_empate_retorna_primeira_lista():
    # Exemplo: ['hi', 'admin'] (7 chars) vs ['hI', 'Hi'] (4 chars) -> não é empate.
    # Empate real: 'hi'+'admin' = 7 chars; ['abcdefg'] = 7 chars -> retorna a primeira.
    lst1 = ['hi', 'admin']
    lst2 = ['abcdefg']
    assert total_match(lst1, lst2) == lst1


def test_r1_empate_com_listas_de_tamanhos_diferentes_retorna_primeira():
    lst1 = ['ab', 'cd']          # 4 chars
    lst2 = ['a', 'b', 'c', 'd']  # 4 chars
    assert total_match(lst1, lst2) == lst1


def test_r1_empate_com_mesma_lista_retorna_primeira():
    lst1 = ['xyz']
    lst2 = ['xyz']
    assert total_match(lst1, lst2) is lst1 or total_match(lst1, lst2) == lst1


def test_r1_retorna_segunda_quando_tem_menos_caracteres():
    # Exemplo: ['hi', 'admin'] (7) vs ['hI', 'hi', 'hi'] (6) -> retorna a segunda.
    lst1 = ['hi', 'admin']
    lst2 = ['hI', 'hi', 'hi']
    assert total_match(lst1, lst2) == lst2


def test_r1_retorna_primeira_quando_tem_menos_caracteres():
    # Exemplo: ['hi', 'admin'] (7) vs ['hi', 'hi', 'admin', 'project'] (16) -> primeira.
    lst1 = ['hi', 'admin']
    lst2 = ['hi', 'hi', 'admin', 'project']
    assert total_match(lst1, lst2) == lst1


def test_r1_exemplo_hi_admin_vs_hI_Hi():
    # Exemplo: total_match(['hi', 'admin'], ['hI', 'Hi']) ➞ ['hI', 'Hi']
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_r1_exemplo_um_caractere_vs_cinco():
    # Exemplo: total_match(['4'], ['1', '2', '3', '4', '5']) ➞ ['4']
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


def test_r1_lista_vazia_contra_nao_vazia_retorna_vazia():
    # Lista vazia tem 0 caracteres, menor que qualquer lista não vazia de strings com chars.
    assert total_match([], ['a']) == []


def test_r1_nao_vazia_contra_vazia_retorna_vazia():
    assert total_match(['a'], []) == []


def test_r1_strings_vazias_contam_zero_caracteres():
    # Lista com strings vazias tem total 0, portanto menor que ['a'] (1).
    assert total_match([''], ['a']) == ['']


def test_r1_strings_vazias_empatam_com_lista_vazia_retorna_primeira():
    lst1 = ['', '']
    lst2 = []
    assert total_match(lst1, lst2) == lst1


def test_r1_comparacao_considera_caracteres_nao_quantidade_de_strings():
    # ['abc'] (3) vs ['a', 'b'] (2): a segunda tem menos caracteres.
    assert total_match(['abc'], ['a', 'b']) == ['a', 'b']
