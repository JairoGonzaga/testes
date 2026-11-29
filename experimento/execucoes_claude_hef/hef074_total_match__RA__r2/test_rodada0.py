import pytest
from alvo import total_match


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento documentado)
# ---------------------------------------------------------------------------

def test_r1_exemplo_listas_vazias():
    assert total_match([], []) == []


def test_r1_exemplo_mesmo_total_de_chars_retorna_primeira_lista():
    # 'hi' + 'admin' = 7 chars; 'hI' + 'Hi' = 4 chars -> lst2 tem menos chars
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_r1_exemplo_lst1_com_menos_chars_retorna_lst1():
    # lst1 = 7 chars; lst2 = 2+2+5+7 = 16 chars
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_r1_exemplo_lst2_com_menos_chars_retorna_lst2():
    # lst1 = 7 chars; lst2 = 2+2+2 = 6 chars
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_r1_exemplo_lst1_unico_elemento_vence_lista_maior():
    # lst1 = 1 char; lst2 = 5 chars
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


# ---------------------------------------------------------------------------
# R1 — Caminho `if l1 <= l2` (retorna lst1) — valores-limite
# ---------------------------------------------------------------------------

def test_r1_caminho_if_retorna_lst1_quando_estritamente_menor():
    lst1 = ['a']        # 1 char
    lst2 = ['bb']       # 2 chars
    assert total_match(lst1, lst2) is lst1


def test_r1_caminho_if_retorna_lst1_quando_igual_limite():
    lst1 = ['ab']       # 2 chars
    lst2 = ['cd']       # 2 chars -> empate, retorna lst1
    assert total_match(lst1, lst2) is lst1


def test_r1_caminho_else_retorna_lst2_quando_estritamente_maior_limite():
    lst1 = ['abc']      # 3 chars
    lst2 = ['ab']       # 2 chars
    assert total_match(lst1, lst2) is lst2


def test_r1_limite_um_char_de_diferenca_retorna_menor():
    lst1 = ['abc']      # 3
    lst2 = ['abcd']     # 4
    assert total_match(lst1, lst2) is lst1

    lst1b = ['abcd']    # 4
    lst2b = ['abc']     # 3
    assert total_match(lst1b, lst2b) is lst2b


# ---------------------------------------------------------------------------
# R1 — Empates: sempre retorna lst1 (identidade do objeto)
# ---------------------------------------------------------------------------

def test_r1_empate_zero_chars_retorna_lst1():
    lst1 = ['', '']
    lst2 = []
    assert total_match(lst1, lst2) is lst1


def test_r1_empate_listas_vazias_retorna_lst1():
    lst1 = []
    lst2 = []
    assert total_match(lst1, lst2) is lst1


def test_r1_empate_com_mesmo_conteudo_retorna_lst1_por_identidade():
    lst1 = ['xy']
    lst2 = ['xy']
    assert total_match(lst1, lst2) is lst1


def test_r1_empate_distribuicao_diferente_retorna_lst1():
    lst1 = ['abc', 'd']     # 4
    lst2 = ['ab', 'cd']     # 4
    assert total_match(lst1, lst2) is lst1


# ---------------------------------------------------------------------------
# R1 — Laços de soma: listas vazias de um dos lados
# ---------------------------------------------------------------------------

def test_r1_lst1_vazia_lst2_nao_vazia_retorna_lst1():
    lst1 = []
    lst2 = ['a']
    assert total_match(lst1, lst2) is lst1


def test_r1_lst2_vazia_lst1_nao_vazia_retorna_lst2():
    lst1 = ['a']
    lst2 = []
    assert total_match(lst1, lst2) is lst2


# ---------------------------------------------------------------------------
# R1 — Strings vazias contam zero caracteres
# ---------------------------------------------------------------------------

def test_r1_strings_vazias_nao_alteram_total():
    lst1 = ['', '', 'a']        # 1 char
    lst2 = ['bb']               # 2 chars
    assert total_match(lst1, lst2) is lst1


def test_r1_strings_vazias_em_lst2_podem_empatar():
    lst1 = ['ab']               # 2
    lst2 = ['', 'cd', '']       # 2
    assert total_match(lst1, lst2) is lst1


# ---------------------------------------------------------------------------
# R1 — Preservação de conteúdo e identidade (retorno é a própria lista)
# ---------------------------------------------------------------------------

def test_r1_retorno_e_a_mesma_instancia_da_lista_vencedora():
    lst1 = ['a', 'b']
    lst2 = ['abcdef']
    resultado = total_match(lst1, lst2)
    assert resultado is lst1
    assert resultado == ['a', 'b']


def test_r1_nao_modifica_as_listas_de_entrada():
    lst1 = ['hi', 'admin']
    lst2 = ['hI', 'hi', 'hi']
    copia1 = list(lst1)
    copia2 = list(lst2)
    total_match(lst1, lst2)
    assert lst1 == copia1
    assert lst2 == copia2


# ---------------------------------------------------------------------------
# R1 — Caracteres especiais, unicode e maiúsculas contam como caracteres
# ---------------------------------------------------------------------------

def test_r1_espacos_contam_como_caracteres():
    lst1 = ['a b']              # 3
    lst2 = ['ab']               # 2
    assert total_match(lst1, lst2) is lst2


def test_r1_caixa_nao_altera_contagem():
    lst1 = ['HI']               # 2
    lst2 = ['hi']               # 2 -> empate
    assert total_match(lst1, lst2) is lst1


def test_r1_unicode_conta_por_codepoint():
    lst1 = ['ção']              # 3 code points
    lst2 = ['ab']               # 2
    assert total_match(lst1, lst2) is lst2


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / tipos não tratados pelo código atual
# ---------------------------------------------------------------------------

def test_r1_entrada_none_em_lst1_levanta_type_error():
    with pytest.raises(TypeError):
        total_match(None, ['a'])


def test_r1_entrada_none_em_lst2_levanta_type_error():
    with pytest.raises(TypeError):
        total_match(['a'], None)


def test_r1_elemento_nao_string_levanta_type_error():
    # len(int) não é suportado
    with pytest.raises(TypeError):
        total_match([1, 2], ['a'])


def test_r1_string_como_lista_itera_caracteres():
    # Comportamento atual: a string é iterada caractere a caractere,
    # cada caractere tem len 1. 'abc' -> 3 ; ['de'] -> 2
    resultado = total_match('abc', ['de'])
    assert resultado == ['de']
