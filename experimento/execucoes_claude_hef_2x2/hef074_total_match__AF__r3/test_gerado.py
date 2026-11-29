import pytest
from alvo import total_match


# R1 — Retorna a lista cuja soma total de caracteres é menor que a da outra.
# Em caso de empate, retorna a primeira lista.

def test_r1_listas_vazias_retornam_lista_vazia():
    # Exemplo: total_match([], []) ➞ []
    # Ambas somam 0 caracteres: empate, retorna a primeira (vazia).
    assert total_match([], []) == []


def test_r1_empate_retorna_primeira_lista():
    # Exemplo: total_match(['hi', 'admin'], ['hI', 'Hi']) ➞ ['hI', 'Hi']
    # lst1 soma 2+5=7; lst2 soma 2+2=4 -> lst2 tem menos caracteres.
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_r1_lista2_com_menos_caracteres_e_retornada():
    # Exemplo: total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project'])
    # lst1 soma 7; lst2 soma 2+2+5+7=16 -> lst1 tem menos caracteres.
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_r1_lista1_com_menos_caracteres_e_retornada_quando_lista2_maior():
    # Exemplo: total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) ➞ ['hI', 'hi', 'hi']
    # lst1 soma 7; lst2 soma 2+2+2=6 -> lst2 tem menos caracteres.
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_r1_string_unica_com_menos_caracteres_vence_lista_maior():
    # Exemplo: total_match(['4'], ['1', '2', '3', '4', '5']) ➞ ['4']
    # lst1 soma 1; lst2 soma 5 -> lst1 tem menos caracteres.
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


# R1 — Fronteiras de empate e comparação

def test_r1_empate_com_listas_de_tamanhos_diferentes_retorna_primeira():
    # lst1 soma 3 ('abc'); lst2 soma 1+2=3 ('a', 'bb') -> empate, retorna lst1.
    assert total_match(['abc'], ['a', 'bb']) == ['abc']


def test_r1_empate_com_lista2_vazia_e_lista1_vazia_retorna_primeira():
    # Ambas com 0 caracteres: empate, retorna a primeira.
    assert total_match([''], []) == ['']


def test_r1_lista1_vazia_vence_lista2_nao_vazia():
    # lst1 soma 0; lst2 soma 1 -> lst1 tem menos caracteres.
    assert total_match([], ['a']) == []


def test_r1_lista2_vazia_vence_lista1_nao_vazia():
    # lst1 soma 1; lst2 soma 0 -> lst2 tem menos caracteres.
    assert total_match(['a'], []) == []


def test_r1_strings_vazias_contam_zero_caracteres():
    # lst1 soma 0 (strings vazias); lst2 soma 1 -> lst1 vence.
    assert total_match(['', ''], ['a']) == ['', '']


def test_r1_diferenca_de_um_caractere_define_vencedor():
    # lst1 soma 3; lst2 soma 4 -> lst1 vence por um caractere.
    assert total_match(['abc'], ['abcd']) == ['abc']


def test_r1_diferenca_de_um_caractere_invertida():
    # lst1 soma 4; lst2 soma 3 -> lst2 vence por um caractere.
    assert total_match(['abcd'], ['abc']) == ['abc']


# R1 — Preservação de conteúdo e identidade da lista retornada

def test_r1_retorna_a_lista_original_sem_alteracoes():
    lst1 = ['hi', 'admin']
    lst2 = ['hI', 'hi', 'hi']
    resultado = total_match(lst1, lst2)
    assert resultado == ['hI', 'hi', 'hi']
    assert resultado is lst2 or resultado == lst2


def test_r1_diferencia_maiusculas_e_minusculas_nao_altera_contagem():
    # 'Hi' e 'hi' têm o mesmo número de caracteres: ambas as listas somam 4.
    # Empate -> retorna a primeira.
    assert total_match(['Hi', 'Hi'], ['hi', 'hi']) == ['Hi', 'Hi']


def test_r1_contagem_considera_todos_os_caracteres_inclusive_espacos():
    # lst1 soma 3 ('a b' tem 3 caracteres); lst2 soma 2 ('ab') -> lst2 vence.
    assert total_match(['a b'], ['ab']) == ['ab']
