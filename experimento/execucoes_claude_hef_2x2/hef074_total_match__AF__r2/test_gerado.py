import pytest
from alvo import total_match


# R1 — Retorna a lista cujo total de caracteres é menor; em empate, retorna lst1.

def test_r1_listas_vazias_retornam_lista_vazia():
    # R1: ambas as listas têm 0 caracteres (empate) -> retorna a primeira (vazia)
    assert total_match([], []) == []


def test_r1_exemplo_lst2_com_menos_caracteres_totais():
    # R1: lst1 = 'hi'+'admin' = 7 chars; lst2 = 'hI'+'Hi' = 4 chars -> retorna lst2
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_r1_exemplo_lst1_com_menos_caracteres_totais():
    # R1: lst1 = 7 chars; lst2 = 'hi'+'hi'+'admin'+'project' = 2+2+5+7 = 16 -> retorna lst1
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_r1_exemplo_lst2_com_mais_elementos_mas_menos_caracteres():
    # R1: lst1 = 7 chars; lst2 = 'hI'+'hi'+'hi' = 6 chars -> retorna lst2
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_r1_exemplo_lst1_com_menos_caracteres_lista_unitaria():
    # R1: lst1 = 1 char; lst2 = 5 chars -> retorna lst1
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


# R1 — Regra de desempate: quando o total de caracteres é igual, retorna lst1.

def test_r1_empate_com_mesmo_total_retorna_primeira_lista():
    # R1: ambas têm 2 caracteres no total -> empate -> retorna lst1
    lst1 = ['ab']
    lst2 = ['cd']
    assert total_match(lst1, lst2) == ['ab']


def test_r1_empate_com_elementos_diferentes_retorna_primeira_lista():
    # R1: lst1 = 3 chars ('a','bc'); lst2 = 3 chars ('def') -> empate -> retorna lst1
    lst1 = ['a', 'bc']
    lst2 = ['def']
    assert total_match(lst1, lst2) == ['a', 'bc']


def test_r1_empate_com_lista_vazia_de_um_lado_e_nao_vazia_do_outro():
    # Caso de fronteira: lst1 vazia (0 chars) vs lst2 com strings vazias (0 chars) -> empate -> retorna lst1
    assert total_match([], ['']) == []


def test_r1_empate_retorna_lst1_mesmo_que_lst2_seja_identica_em_conteudo():
    # R1: mesmo total de caracteres -> retorna lst1 (não lst2), mesmo com conteúdo idêntico
    lst1 = ['xy']
    lst2 = ['xy']
    resultado = total_match(lst1, lst2)
    assert resultado == lst1


# R1 — Fronteiras de contagem de caracteres.

def test_r1_fronteira_lst1_com_um_caractere_a_menos_que_lst2():
    # R1: lst1 = 2 chars, lst2 = 3 chars -> lst1 tem menos -> retorna lst1
    assert total_match(['ab'], ['abc']) == ['ab']


def test_r1_fronteira_lst2_com_um_caractere_a_menos_que_lst1():
    # R1: lst1 = 3 chars, lst2 = 2 chars -> lst2 tem menos -> retorna lst2
    assert total_match(['abc'], ['ab']) == ['ab']


def test_r1_fronteira_strings_vazias_contam_zero_caracteres():
    # R1: lst1 = ['', ''] (0 chars); lst2 = ['a'] (1 char) -> lst1 tem menos -> retorna lst1
    assert total_match(['', ''], ['a']) == ['', '']
