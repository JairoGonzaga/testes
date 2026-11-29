import pytest
from alvo import total_match


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_listas_vazias_retorna_lista_vazia():
    assert total_match([], []) == []


def test_r1_exemplo_mesmo_total_de_chars_retorna_primeira_lista():
    # 'hi'+'admin' = 7 chars; 'hI'+'Hi' = 4 chars -> lst2 tem menos chars
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_r1_exemplo_lst1_menor_retorna_lst1():
    # lst1 = 7 chars; lst2 = 2+2+5+7 = 16 chars
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_r1_exemplo_lst2_menor_retorna_lst2():
    # lst1 = 7 chars; lst2 = 2+2+2 = 6 chars
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_r1_exemplo_um_elemento_vs_cinco():
    # lst1 = 1 char; lst2 = 5 chars
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


# ---------------------------------------------------------------------------
# R1 - Caminho do if (l1 <= l2) e do else (l1 > l2), com valores-limite
# ---------------------------------------------------------------------------

def test_r1_limite_igualdade_de_chars_retorna_primeira_lista():
    # l1 == l2 == 2 -> condição l1 <= l2 é verdadeira
    lst1 = ['ab']
    lst2 = ['cd']
    assert total_match(lst1, lst2) is lst1


def test_r1_limite_igualdade_identifica_objeto_da_primeira_lista():
    lst1 = ['a', 'bc']
    lst2 = ['xyz']
    result = total_match(lst1, lst2)
    assert result is lst1


def test_r1_limite_l1_uma_unidade_menor_retorna_lst1():
    # l1 = 2, l2 = 3
    assert total_match(['ab'], ['abc']) == ['ab']


def test_r1_limite_l1_uma_unidade_maior_retorna_lst2():
    # l1 = 3, l2 = 2
    assert total_match(['abc'], ['ab']) == ['ab']


def test_r1_limite_l1_zero_l2_zero_retorna_primeira_lista():
    # ambos sem caracteres -> l1 <= l2 verdadeiro
    lst1 = ['']
    lst2 = ['']
    assert total_match(lst1, lst2) is lst1


def test_r1_limite_l1_zero_l2_positivo_retorna_lst1():
    assert total_match([''], ['a']) == ['']


def test_r1_limite_l1_positivo_l2_zero_retorna_lst2():
    assert total_match(['a'], ['']) == ['']


def test_r1_limite_l1_zero_l2_zero_com_listas_diferentes_de_tamanho():
    lst1 = ['', '']
    lst2 = ['']
    # l1 = 0, l2 = 0 -> retorna lst1
    assert total_match(lst1, lst2) is lst1


# ---------------------------------------------------------------------------
# R1 - Laços de soma (for) : comportamento com múltiplos elementos
# ---------------------------------------------------------------------------

def test_r1_laco_soma_todos_os_elementos_da_primeira_lista():
    # l1 = 1+1+1 = 3 ; l2 = 4 -> retorna lst1
    assert total_match(['a', 'b', 'c'], ['abcd']) == ['a', 'b', 'c']


def test_r1_laco_soma_todos_os_elementos_da_segunda_lista():
    # l1 = 4 ; l2 = 1+1+1 = 3 -> retorna lst2
    assert total_match(['abcd'], ['a', 'b', 'c']) == ['a', 'b', 'c']


def test_r1_laco_lista_vazia_do_lado_esquerdo_retorna_lst1():
    # l1 = 0 ; l2 = 3 -> retorna lst1 (vazia)
    assert total_match([], ['abc']) == []


def test_r1_laco_lista_vazia_do_lado_direito_retorna_lst2():
    # l1 = 3 ; l2 = 0 -> retorna lst2 (vazia)
    assert total_match(['abc'], []) == []


def test_r1_laco_ambas_vazias_retorna_primeira_lista():
    lst1 = []
    lst2 = []
    assert total_match(lst1, lst2) is lst1


# ---------------------------------------------------------------------------
# R1 - Preservação de identidade e conteúdo do retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_a_mesma_instancia_de_lst1_quando_menor():
    lst1 = ['a']
    lst2 = ['abc']
    assert total_match(lst1, lst2) is lst1


def test_r1_retorno_e_a_mesma_instancia_de_lst2_quando_menor():
    lst1 = ['abc']
    lst2 = ['a']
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
# R1 - Caracteres especiais, maiúsculas e unicode contam como caracteres
# ---------------------------------------------------------------------------

def test_r1_contagem_considera_maiusculas_e_minusculas_como_chars_distintos_em_tamanho():
    # 'Hi' tem 2 chars, 'hi' tem 2 chars -> empate -> lst1
    lst1 = ['Hi']
    lst2 = ['hi']
    assert total_match(lst1, lst2) is lst1


def test_r1_contagem_considera_espacos_como_chars():
    # l1 = 3 ('a b'), l2 = 2 ('ab') -> retorna lst2
    assert total_match(['a b'], ['ab']) == ['ab']


def test_r1_contagem_considera_pontuacao_como_chars():
    # l1 = 4 ('a!b!'), l2 = 3 -> retorna lst2
    assert total_match(['a!b!'], ['abc']) == ['abc']


def test_r1_contagem_unicode_multibyte_conta_um_char_por_codepoint():
    # 'é' é um codepoint -> len == 1 ; l1 = 1, l2 = 2 -> lst1
    assert total_match(['é'], ['ab']) == ['é']


def test_r1_contagem_strings_com_emoji_contam_codepoints():
    # '😀' é 1 codepoint em Python 3 -> l1 = 1, l2 = 2 -> lst1
    assert total_match(['😀'], ['ab']) == ['😀']


# ---------------------------------------------------------------------------
# R1 - Entradas com strings vazias dentro das listas
# ---------------------------------------------------------------------------

def test_r1_strings_vazias_nao_somam_caracteres():
    # l1 = 0 ; l2 = 2 -> lst1
    assert total_match(['', ''], ['ab']) == ['', '']


def test_r1_strings_vazias_em_ambas_as_listas_empate_retorna_lst1():
    lst1 = ['', 'a']
    lst2 = ['', '']
    # l1 = 1 ; l2 = 0 -> retorna lst2
    assert total_match(lst1, lst2) == ['', '']


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual: exceções propagadas do Python)
# ---------------------------------------------------------------------------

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


def test_r1_entrada_invalida_elemento_nao_string_levanta_type_error():
    # len(5) não é suportado -> TypeError
    with pytest.raises(TypeError):
        total_match([5], ['a'])


def test_r1_entrada_invalida_elemento_none_em_lst2_levanta_type_error():
    with pytest.raises(TypeError):
        total_match(['a'], [None])


def test_r1_entrada_invalida_string_no_lugar_da_lista_nao_levanta_erro():
    # Comportamento atual: string é iterável; soma len de cada caractere.
    # 'ab' -> l1 = 2 ; ['abc'] -> l2 = 3 -> retorna lst1 = 'ab'
    assert total_match('ab', ['abc']) == 'ab'
