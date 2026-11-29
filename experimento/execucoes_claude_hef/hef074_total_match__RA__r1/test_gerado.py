import pytest
from alvo import total_match


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_listas_vazias_retorna_primeira_lista():
    # l1 == l2 == 0 -> cai no ramo "<=" e retorna lst1
    assert total_match([], []) == []


def test_r1_exemplo_mesmo_total_de_chars_retorna_primeira():
    # 'hi'+'admin' = 7 ; 'hI'+'Hi' = 4 -> l1 > l2 -> retorna lst2
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_r1_exemplo_lista2_maior_retorna_lista1():
    # l1 = 7 ; l2 = 2+2+5+7 = 16 -> l1 <= l2 -> retorna lst1
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_r1_exemplo_lista2_com_mais_elementos_menor_total():
    # l1 = 7 ; l2 = 2+2+2 = 6 -> l1 > l2 -> retorna lst2
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_r1_exemplo_um_elemento_contra_cinco():
    # l1 = 1 ; l2 = 5 -> l1 <= l2 -> retorna lst1
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


# ---------------------------------------------------------------------------
# R2 — Empate de total de caracteres retorna a primeira lista (igualdade <=)
# ---------------------------------------------------------------------------

def test_r2_empate_retorna_primeira_lista():
    # l1 = 2 ; l2 = 2 -> empate -> retorna lst1
    assert total_match(['ab'], ['cd']) == ['ab']


def test_r2_empate_com_quantidades_de_elementos_diferentes():
    # l1 = 4 (um elemento) ; l2 = 2+2 (dois elementos) -> empate -> lst1
    assert total_match(['abcd'], ['ab', 'cd']) == ['abcd']


def test_r2_empate_listas_com_mesmo_conteudo_retorna_lst1_identica():
    lst1 = ['x', 'y']
    lst2 = ['x', 'y']
    resultado = total_match(lst1, lst2)
    assert resultado is lst1


def test_r2_empate_entre_lista_vazia_e_lista_com_strings_vazias():
    # l1 = 0 ; l2 = 0 (strings vazias) -> empate -> lst1
    assert total_match([], ['', '']) == []


def test_r2_empate_com_strings_vazias_na_lst1():
    # l1 = 0 ; l2 = 0 -> empate -> lst1
    assert total_match(['', ''], []) == ['', '']


# ---------------------------------------------------------------------------
# R3 — Limite: l1 == l2 - 1 retorna lst1 ; l1 == l2 + 1 retorna lst2
# ---------------------------------------------------------------------------

def test_r3_limite_inferior_l1_uma_unidade_menor_retorna_lst1():
    # l1 = 1 ; l2 = 2 -> l1 < l2 -> lst1
    assert total_match(['a'], ['bb']) == ['a']


def test_r3_limite_superior_l1_uma_unidade_maior_retorna_lst2():
    # l1 = 2 ; l2 = 1 -> l1 > l2 -> lst2
    assert total_match(['aa'], ['b']) == ['b']


def test_r3_limite_em_listas_multiplas_uma_unidade_de_diferenca():
    # l1 = 3 ; l2 = 4 -> lst1
    assert total_match(['a', 'b', 'c'], ['dd', 'ee']) == ['a', 'b', 'c']


def test_r3_limite_em_listas_multiplas_uma_unidade_acima():
    # l1 = 5 ; l2 = 4 -> lst2
    assert total_match(['aa', 'bbb'], ['cc', 'dd']) == ['cc', 'dd']


# ---------------------------------------------------------------------------
# R4 — Caminho com lista vazia contra não vazia
# ---------------------------------------------------------------------------

def test_r4_lst1_vazia_e_lst2_nao_vazia_retorna_lst1():
    # l1 = 0 ; l2 > 0 -> lst1 (vazia)
    assert total_match([], ['a', 'b']) == []


def test_r4_lst2_vazia_e_lst1_nao_vazia_retorna_lst2():
    # l1 > 0 ; l2 = 0 -> lst2 (vazia)
    assert total_match(['a', 'b'], []) == []


def test_r4_lst2_vazia_com_lst1_de_strings_vazias_retorna_lst1():
    # l1 = 0 ; l2 = 0 -> empate -> lst1
    assert total_match([''], []) == ['']


# ---------------------------------------------------------------------------
# R5 — Strings com caracteres especiais, maiúsculas e espaços contam como chars
# ---------------------------------------------------------------------------

def test_r5_maiusculas_e_minusculas_contam_igual():
    # 'AB' e 'ab' têm 2 chars cada -> empate -> lst1
    assert total_match(['AB'], ['ab']) == ['AB']


def test_r5_espacos_contam_como_caracteres():
    # '   ' tem 3 chars ; 'ab' tem 2 -> l1 > l2 -> lst2
    assert total_match(['   '], ['ab']) == ['ab']


def test_r5_caracteres_unicode_contam_como_um_char_cada():
    # 'ção' tem 3 chars ; 'ab' tem 2 -> l1 > l2 -> lst2
    assert total_match(['ção'], ['ab']) == ['ab']


# ---------------------------------------------------------------------------
# R6 — Retorno é a própria lista recebida (identidade), não cópia
# ---------------------------------------------------------------------------

def test_r6_retorna_objeto_lst1_quando_lst1_vence():
    lst1 = ['a']
    lst2 = ['bbb']
    assert total_match(lst1, lst2) is lst1


def test_r6_retorna_objeto_lst2_quando_lst2_vence():
    lst1 = ['aaa']
    lst2 = ['b']
    assert total_match(lst1, lst2) is lst2


def test_r6_nao_modifica_as_listas_de_entrada():
    lst1 = ['hi', 'admin']
    lst2 = ['hI', 'Hi']
    copia1 = list(lst1)
    copia2 = list(lst2)
    total_match(lst1, lst2)
    assert lst1 == copia1
    assert lst2 == copia2


# ---------------------------------------------------------------------------
# R7 — Entradas inválidas (comportamento atual: propagação de erro)
# ---------------------------------------------------------------------------

def test_r7_lst1_none_levanta_type_error():
    with pytest.raises(TypeError):
        total_match(None, ['a'])


def test_r7_lst2_none_levanta_type_error():
    with pytest.raises(TypeError):
        total_match(['a'], None)


def test_r7_elemento_nao_string_em_lst1_levanta_type_error():
    # len(123) não é suportado
    with pytest.raises(TypeError):
        total_match([123], ['a'])


def test_r7_elemento_nao_string_em_lst2_levanta_type_error():
    with pytest.raises(TypeError):
        total_match(['a'], [None])


def test_r7_inteiro_no_lugar_de_lista_levanta_type_error():
    with pytest.raises(TypeError):
        total_match(5, ['a'])
