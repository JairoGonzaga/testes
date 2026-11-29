import pytest
from alvo import total_match


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_listas_vazias_retorna_primeira():
    # l1 == l2 == 0 -> cai no ramo "<=" e retorna lst1
    assert total_match([], []) == []


def test_r1_exemplo_mesmo_total_retorna_primeira():
    # l1 = 2+5 = 7, l2 = 2+2 = 4 -> l1 > l2 -> retorna lst2
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_r1_exemplo_lista_segunda_com_mais_chars_retorna_primeira():
    # l1 = 7, l2 = 2+2+5+7 = 16 -> l1 <= l2 -> retorna lst1
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_r1_exemplo_segunda_menor_retorna_segunda():
    # l1 = 7, l2 = 2+2+2 = 6 -> l1 > l2 -> retorna lst2
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_r1_exemplo_unico_elemento_retorna_primeira():
    # l1 = 1, l2 = 5 -> l1 <= l2 -> retorna lst1
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


# ---------------------------------------------------------------------------
# R1 — Caminho do "if l1 <= l2" (ramo verdadeiro e falso, valores-limite)
# ---------------------------------------------------------------------------

def test_r1_ramo_verdadeiro_l1_menor_que_l2():
    lst1, lst2 = ['a'], ['bb']
    assert total_match(lst1, lst2) is lst1


def test_r1_ramo_falso_l1_maior_que_l2():
    lst1, lst2 = ['aaa'], ['b']
    assert total_match(lst1, lst2) is lst2


def test_r1_limite_igualdade_retorna_primeira():
    # l1 == l2 == 2 -> o "<=" faz retornar lst1
    lst1, lst2 = ['ab'], ['cd']
    assert total_match(lst1, lst2) is lst1


def test_r1_limite_diferenca_de_um_char_lado_primeira():
    # l1 = 2, l2 = 3 -> retorna lst1
    lst1, lst2 = ['ab'], ['abc']
    assert total_match(lst1, lst2) is lst1


def test_r1_limite_diferenca_de_um_char_lado_segunda():
    # l1 = 3, l2 = 2 -> retorna lst2
    lst1, lst2 = ['abc'], ['ab']
    assert total_match(lst1, lst2) is lst2


# ---------------------------------------------------------------------------
# R1 — Laços de soma (for) e contagem de caracteres
# ---------------------------------------------------------------------------

def test_r1_primeira_lista_vazia_segunda_vazia_retorna_primeira():
    assert total_match([], []) == []


def test_r1_primeira_lista_vazia_segunda_com_chars_retorna_primeira():
    # l1 = 0, l2 > 0 -> retorna lst1 (vazia)
    assert total_match([], ['abc']) == []


def test_r1_segunda_lista_vazia_primeira_com_chars_retorna_segunda():
    # l1 > 0, l2 = 0 -> retorna lst2 (vazia)
    assert total_match(['abc'], []) == []


def test_r1_soma_considera_todos_os_elementos_da_primeira():
    # l1 = 1+1+1 = 3, l2 = 4 -> retorna lst1
    lst1, lst2 = ['a', 'b', 'c'], ['dddd']
    assert total_match(lst1, lst2) is lst1


def test_r1_soma_considera_todos_os_elementos_da_segunda():
    # l1 = 3, l2 = 1+1+1 = 3 -> igualdade, retorna lst1
    lst1, lst2 = ['abc'], ['a', 'b', 'c']
    assert total_match(lst1, lst2) is lst1


def test_r1_soma_segunda_lista_menor_em_somatorio_de_varios_elementos():
    # l1 = 4, l2 = 1+1+1 = 3 -> retorna lst2
    lst1, lst2 = ['abcd'], ['a', 'b', 'c']
    assert total_match(lst1, lst2) is lst2


def test_r1_strings_vazias_contam_zero_chars():
    # l1 = 0, l2 = 0 -> igualdade, retorna lst1
    lst1, lst2 = ['', ''], ['']
    assert total_match(lst1, lst2) is lst1


def test_r1_strings_vazias_nao_alteram_total_da_outra():
    # l1 = 0 (strings vazias), l2 = 3 -> retorna lst1
    lst1, lst2 = ['', ''], ['abc']
    assert total_match(lst1, lst2) is lst1


def test_r1_strings_vazias_na_segunda_nao_alteram_total():
    # l1 = 3, l2 = 0 -> retorna lst2
    lst1, lst2 = ['abc'], ['', '']
    assert total_match(lst1, lst2) is lst2


def test_r1_caracteres_maiusculos_e_minusculos_contam_igual():
    # l1 = 2, l2 = 2 -> igualdade, retorna lst1
    lst1, lst2 = ['hi'], ['HI']
    assert total_match(lst1, lst2) is lst1


def test_r1_espacos_contam_como_caracteres():
    # l1 = 3 ('a b'), l2 = 2 ('ab') -> retorna lst2
    lst1, lst2 = ['a b'], ['ab']
    assert total_match(lst1, lst2) is lst2


def test_r1_caracteres_unicode_contam_por_len():
    # 'é' tem len 1 em Python 3 -> l1 = 1, l2 = 2 -> retorna lst1
    lst1, lst2 = ['é'], ['ab']
    assert total_match(lst1, lst2) is lst1


# ---------------------------------------------------------------------------
# R1 — Retorno é a própria lista (identidade), não cópia
# ---------------------------------------------------------------------------

def test_r1_retorno_e_a_mesma_instancia_de_lst1():
    lst1, lst2 = ['a'], ['bbb']
    assert total_match(lst1, lst2) is lst1


def test_r1_retorno_e_a_mesma_instancia_de_lst2():
    lst1, lst2 = ['aaa'], ['b']
    assert total_match(lst1, lst2) is lst2


def test_r1_nao_modifica_as_listas_de_entrada():
    lst1, lst2 = ['hi', 'admin'], ['hI', 'Hi']
    copia1, copia2 = list(lst1), list(lst2)
    total_match(lst1, lst2)
    assert lst1 == copia1
    assert lst2 == copia2


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_na_primeira_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        total_match(None, ['a'])


def test_r1_entrada_none_na_segunda_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        total_match(['a'], None)


def test_r1_elemento_nao_string_levanta_typeerror():
    # len(42) não é suportado
    with pytest.raises(TypeError):
        total_match([42], ['a'])


def test_r1_elemento_nao_string_na_segunda_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        total_match(['a'], [None])


def test_r1_entrada_string_em_vez_de_lista_itera_caracteres():
    # Comportamento atual: 'ab' é iterável; cada caractere tem len 1
    # l1 = 2, l2 = 1 -> retorna lst2
    assert total_match('ab', ['c']) == ['c']
