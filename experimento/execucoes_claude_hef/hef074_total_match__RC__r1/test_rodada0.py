import pytest
from alvo import total_match


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_listas_vazias():
    # total_match([], []) -> []
    assert total_match([], []) == []


def test_r1_exemplo_empate_retorna_primeira_lista():
    # ['hi', 'admin'] (7 chars) vs ['hI', 'Hi'] (4 chars): lst2 é menor
    # Exemplo da docstring: retorna ['hI', 'Hi']
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_r1_exemplo_lst1_menor_retorna_lst1():
    # ['hi', 'admin'] (7 chars) vs ['hi', 'hi', 'admin', 'project'] (18 chars)
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_r1_exemplo_lst2_menor_retorna_lst2():
    # ['hi', 'admin'] (7 chars) vs ['hI', 'hi', 'hi'] (6 chars)
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_r1_exemplo_lst2_muitos_elementos_curtos():
    # ['4'] (1 char) vs ['1', '2', '3', '4', '5'] (5 chars)
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


# ---------------------------------------------------------------------------
# R1 - Caminho "l1 <= l2" (retorna lst1): valores-limite
# ---------------------------------------------------------------------------

def test_r1_limite_l1_igual_l2_retorna_lst1_mesmo_conteudo_diferente():
    # l1 = 2, l2 = 2 -> igualdade retorna lst1
    lst1 = ['ab']
    lst2 = ['cd']
    resultado = total_match(lst1, lst2)
    assert resultado is lst1
    assert resultado == ['ab']


def test_r1_limite_l1_igual_l2_retorna_primeira_lista_em_empate_complexo():
    # l1 = 3 ('a'+'bb'), l2 = 3 ('ccc')
    lst1 = ['a', 'bb']
    lst2 = ['ccc']
    assert total_match(lst1, lst2) == ['a', 'bb']


def test_r1_limite_l1_um_menor_que_l2_retorna_lst1():
    # l1 = 2, l2 = 3 -> l1 < l2
    lst1 = ['ab']
    lst2 = ['abc']
    assert total_match(lst1, lst2) == ['ab']


def test_r1_limite_l1_um_maior_que_l2_retorna_lst2():
    # l1 = 3, l2 = 2 -> l1 > l2
    lst1 = ['abc']
    lst2 = ['ab']
    assert total_match(lst1, lst2) == ['ab']


def test_r1_limite_empate_com_lista_vazia_de_um_lado():
    # l1 = 0, l2 = 0 (lst1 vazia, lst2 com strings vazias)
    lst1 = []
    lst2 = ['', '']
    assert total_match(lst1, lst2) == []


def test_r1_limite_lst1_vazia_lst2_nao_vazia_retorna_lst1():
    # l1 = 0 < l2 = 1
    lst1 = []
    lst2 = ['a']
    assert total_match(lst1, lst2) == []


def test_r1_limite_lst2_vazia_lst1_nao_vazia_retorna_lst2():
    # l1 = 1 > l2 = 0
    lst1 = ['a']
    lst2 = []
    assert total_match(lst1, lst2) == []


def test_r1_limite_lst1_so_strings_vazias_iguala_lst2_vazia():
    # l1 = 0 (strings vazias), l2 = 0 -> empate -> retorna lst1
    lst1 = ['', '']
    lst2 = []
    assert total_match(lst1, lst2) == ['', '']


def test_r1_limite_lst1_so_strings_vazias_menor_que_lst2():
    # l1 = 0 < l2 = 1
    lst1 = ['', '']
    lst2 = ['a']
    assert total_match(lst1, lst2) == ['', '']


def test_r1_limite_lst2_so_strings_vazias_menor_que_lst1():
    # l1 = 1 > l2 = 0
    lst1 = ['a']
    lst2 = ['', '']
    assert total_match(lst1, lst2) == ['', '']


# ---------------------------------------------------------------------------
# R1 - Identidade de objeto e não-mutação
# ---------------------------------------------------------------------------

def test_r1_retorna_mesmo_objeto_lst1_quando_l1_menor_ou_igual():
    lst1 = ['a']
    lst2 = ['bb']
    assert total_match(lst1, lst2) is lst1


def test_r1_retorna_mesmo_objeto_lst2_quando_l1_maior():
    lst1 = ['aaa']
    lst2 = ['b']
    assert total_match(lst1, lst2) is lst2


def test_r1_nao_modifica_as_listas_de_entrada():
    lst1 = ['hi', 'admin']
    lst2 = ['hI', 'hi', 'hi']
    copia1 = list(lst1)
    copia2 = list(lst2)
    total_match(lst1, lst2)
    assert lst1 == copia1
    assert lst2 == copia2


# ---------------------------------------------------------------------------
# R1 - Sensibilidade a caixa e conteúdo (contagem é por len, não por conteúdo)
# ---------------------------------------------------------------------------

def test_r1_contagem_diferencia_maiusculas_sem_efeito_no_tamanho():
    # 'hI' e 'hi' têm o mesmo len; empate -> retorna lst1
    lst1 = ['hI']
    lst2 = ['hi']
    assert total_match(lst1, lst2) == ['hI']


def test_r1_contagem_espacos_contam_como_caracteres():
    # ' ' tem len 1
    lst1 = [' ']
    lst2 = ['ab']
    assert total_match(lst1, lst2) == [' ']


def test_r1_contagem_considera_todas_as_strings_da_lista():
    # l1 = 1+1+1 = 3, l2 = 2+2 = 4 -> retorna lst1
    lst1 = ['a', 'b', 'c']
    lst2 = ['de', 'fg']
    assert total_match(lst1, lst2) == ['a', 'b', 'c']


def test_r1_soma_nao_depende_da_ordem_das_strings():
    # mesmas strings em ordem diferente, mesmo total
    lst1 = ['abc', 'd']
    lst2 = ['d', 'abc']
    assert total_match(lst1, lst2) is lst1


def test_r1_caracteres_unicode_contam_como_um_por_codepoint():
    # 'é' tem len 1 em Python 3 (str)
    lst1 = ['é']
    lst2 = ['ab']
    assert total_match(lst1, lst2) == ['é']


def test_r1_emoji_conta_como_um_caractere():
    # '😀' tem len 1 em str Python 3
    lst1 = ['😀']
    lst2 = ['ab']
    assert total_match(lst1, lst2) == ['😀']


# ---------------------------------------------------------------------------
# R1 - Entradas com tipos não-str (comportamento atual via len())
# ---------------------------------------------------------------------------

def test_r1_elementos_nao_string_com_len_funcionam():
    # len(list) funciona: [1,2] tem len 2
    lst1 = [[1, 2]]
    lst2 = [[1]]
    assert total_match(lst1, lst2) == [[1]]


def test_r1_elemento_sem_len_levanta_typeerror():
    # int não possui len() -> TypeError propagado
    with pytest.raises(TypeError):
        total_match([1], ['a'])


def test_r1_lst2_com_elemento_sem_len_levanta_typeerror():
    with pytest.raises(TypeError):
        total_match(['a'], [None])


# ---------------------------------------------------------------------------
# Entradas inválidas (não-iteráveis / None)
# ---------------------------------------------------------------------------

def test_r1_lst1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        total_match(None, ['a'])


def test_r1_lst2_none_levanta_typeerror():
    with pytest.raises(TypeError):
        total_match(['a'], None)


def test_r1_lst1_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        total_match(5, ['a'])


def test_r1_lst2_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        total_match(['a'], 5)


def test_r1_ambos_none_levanta_typeerror():
    with pytest.raises(TypeError):
        total_match(None, None)


def test_r1_string_como_lista_itera_caracteres():
    # str é iterável: 'ab' -> 'a','b' (len 1 cada) -> l1 = 2
    # lst2 = ['abc'] -> l2 = 3 -> retorna lst1 ('ab')
    assert total_match('ab', ['abc']) == 'ab'


def test_r1_argumentos_tupla_funcionam_e_retornam_objeto_original():
    lst1 = ('a',)
    lst2 = ('bb',)
    assert total_match(lst1, lst2) == ('a',)
