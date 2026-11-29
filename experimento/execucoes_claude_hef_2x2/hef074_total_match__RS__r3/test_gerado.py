import pytest
from alvo import total_match


# R1 — Retorna a lista com menor total de caracteres; em empate, retorna lst1.


# ---------- Exemplos da docstring (R1) ----------

def test_r1_exemplo_listas_vazias_retorna_lst1():
    # Ambas vazias: total 0 <= 0, retorna lst1
    assert total_match([], []) == []


def test_r1_exemplo_empate_retorna_lst1_hi_admin_vs_hI_Hi():
    # lst1: 2+5=7, lst2: 2+2=4 -> lst1 > lst2 -> retorna lst2
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_r1_exemplo_lst1_menor_total_retorna_lst1():
    # lst1: 2+5=7, lst2: 2+2+5+7=16 -> lst1 menor
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_r1_exemplo_lst2_menor_total_retorna_lst2():
    # lst1: 7, lst2: 2+2+2=6 -> lst2 menor
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_r1_exemplo_lst1_unico_caractere_retorna_lst1():
    # lst1: 1, lst2: 5 -> lst1 menor
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


# ---------- Ramo if (l1 <= l2) -> retorna lst1 ----------

def test_r1_if_l1_menor_que_l2_retorna_lst1():
    lst1 = ['a']
    lst2 = ['ab']
    assert total_match(lst1, lst2) is lst1


def test_r1_if_l1_igual_l2_retorna_lst1_empate():
    # Empate exato: deve retornar lst1 (limite do <=)
    lst1 = ['ab']
    lst2 = ['cd']
    assert total_match(lst1, lst2) is lst1


def test_r1_if_empate_com_listas_de_tamanhos_diferentes_retorna_lst1():
    lst1 = ['abc']
    lst2 = ['a', 'b', 'c']
    assert total_match(lst1, lst2) is lst1


def test_r1_if_empate_ambas_vazias_retorna_lst1_identidade():
    lst1 = []
    lst2 = []
    assert total_match(lst1, lst2) is lst1


def test_r1_if_empate_com_strings_vazias_retorna_lst1():
    # Strings vazias contam 0 caracteres
    lst1 = ['', '']
    lst2 = []
    assert total_match(lst1, lst2) is lst1


# ---------- Ramo else (l1 > l2) -> retorna lst2 ----------

def test_r1_else_l1_maior_que_l2_retorna_lst2():
    lst1 = ['abc']
    lst2 = ['a']
    assert total_match(lst1, lst2) is lst2


def test_r1_else_limite_um_caractere_a_mais_retorna_lst2():
    # l1 = 3, l2 = 2 -> l1 > l2 (limite imediatamente acima do empate)
    lst1 = ['abc']
    lst2 = ['ab']
    assert total_match(lst1, lst2) is lst2


def test_r1_else_lst1_vazia_e_lst2_nao_vazia_retorna_lst1():
    # l1 = 0 <= l2 -> retorna lst1 (vazia)
    lst1 = []
    lst2 = ['a']
    assert total_match(lst1, lst2) is lst1


def test_r1_else_lst2_vazia_e_lst1_nao_vazia_retorna_lst2():
    # l1 = 1 > l2 = 0 -> retorna lst2 (vazia)
    lst1 = ['a']
    lst2 = []
    assert total_match(lst1, lst2) is lst2


def test_r1_else_lst2_com_strings_vazias_retorna_lst2():
    # l1 = 1 > l2 = 0 mesmo com lst2 contendo strings vazias
    lst1 = ['a']
    lst2 = ['', '']
    assert total_match(lst1, lst2) is lst2


# ---------- Laços for (contagem de caracteres) ----------

def test_r1_laco_lst1_vazia_zero_iteracoes_total_zero():
    assert total_match([], ['x']) == []


def test_r1_laco_lst2_vazia_zero_iteracoes_total_zero():
    # l2 = 0; l1 = 1 > 0 -> retorna lst2
    assert total_match(['x'], []) == []


def test_r1_laco_soma_multiplas_strings_lst1():
    # l1 = 1+2+3 = 6, l2 = 5 -> retorna lst2
    lst1 = ['a', 'bc', 'def']
    lst2 = ['abcde']
    assert total_match(lst1, lst2) is lst2


def test_r1_laco_soma_multiplas_strings_lst2():
    # l1 = 5, l2 = 1+2+3 = 6 -> lst1 menor
    lst1 = ['abcde']
    lst2 = ['a', 'bc', 'def']
    assert total_match(lst1, lst2) is lst1


def test_r1_laco_strings_de_um_caractere_cada():
    lst1 = ['a', 'b', 'c']   # l1 = 3
    lst2 = ['x', 'y']        # l2 = 2
    assert total_match(lst1, lst2) is lst2


# ---------- Sensibilidade ao conteúdo: conta caracteres, não itens ----------

def test_r1_conta_caracteres_nao_quantidade_de_itens():
    # lst1 tem 3 itens (total 3), lst2 tem 1 item (total 10) -> lst1 menor
    lst1 = ['a', 'b', 'c']
    lst2 = ['abcdefghij']
    assert total_match(lst1, lst2) is lst1


def test_r1_conta_caracteres_com_espacos_e_maiusculas():
    # Espaços contam como caracteres: "a b" = 3, "ab" = 2 -> lst2 menor
    lst1 = ['a b']
    lst2 = ['ab']
    assert total_match(lst1, lst2) is lst2


def test_r1_conta_caracteres_ignora_caixa_para_tamanho():
    # 'HI' e 'hi' têm o mesmo tamanho -> empate -> lst1
    lst1 = ['HI']
    lst2 = ['hi']
    assert total_match(lst1, lst2) is lst1


# ---------- Identidade do objeto retornado ----------

def test_r1_retorna_mesmo_objeto_lst1_em_empate():
    lst1 = ['ab']
    lst2 = ['cd']
    assert total_match(lst1, lst2) is lst1


def test_r1_retorna_mesmo_objeto_lst2_quando_menor():
    lst1 = ['abc']
    lst2 = ['a']
    assert total_match(lst1, lst2) is lst2


# ---------- Entradas inválidas (comportamento atual) ----------

def test_r1_entrada_invalida_lst1_none_levanta_type_error():
    with pytest.raises(TypeError):
        total_match(None, ['a'])


def test_r1_entrada_invalida_lst2_none_levanta_type_error():
    with pytest.raises(TypeError):
        total_match(['a'], None)


def test_r1_entrada_invalida_lst1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        total_match(5, ['a'])


def test_r1_entrada_invalida_lst2_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        total_match(['a'], 5)


def test_r1_entrada_invalida_item_nao_string_levanta_type_error():
    # len() de inteiro não é definido
    with pytest.raises(TypeError):
        total_match([1, 2], ['a'])


def test_r1_entrada_invalida_item_none_levanta_type_error():
    with pytest.raises(TypeError):
        total_match(['a'], [None])
