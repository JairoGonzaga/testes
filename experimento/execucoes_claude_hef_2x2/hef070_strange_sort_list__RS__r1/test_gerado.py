import pytest
from alvo import strange_sort_list


# R1 - exemplos da docstring

def test_r1_exemplo_docstring_1_2_3_4():
    assert strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]


def test_r1_exemplo_docstring_todos_iguais():
    assert strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_r1_exemplo_docstring_lista_vazia():
    assert strange_sort_list([]) == []


# R1 - caminho do laço while: lista vazia nao entra no laco

def test_r1_lista_vazia_nao_executa_laco_e_retorna_lista_vazia():
    assert strange_sort_list([]) == []


# R1 - caminho switch=True (ramo min) e switch=False (ramo max)

def test_r1_primeiro_elemento_e_minimo_segundo_e_maximo():
    assert strange_sort_list([3, 1, 2]) == [1, 3, 2]


def test_r1_alterna_min_max_com_seis_elementos():
    assert strange_sort_list([6, 5, 4, 3, 2, 1]) == [1, 6, 2, 5, 3, 4]


def test_r1_comeca_com_maximo_quando_minimo_nao_esta_no_inicio():
    assert strange_sort_list([9, 0, 8]) == [0, 9, 8]


# R1 - elemento unico: entra no laco uma vez, switch=True, min == max

def test_r1_lista_com_um_elemento():
    assert strange_sort_list([7]) == [7]


# R1 - limites de tamanho: dois elementos (menor caso com switch invertido)

def test_r1_dois_elementos_ordem_crescente():
    assert strange_sort_list([1, 2]) == [1, 2]


def test_r1_dois_elementos_ordem_decrescente():
    assert strange_sort_list([2, 1]) == [1, 2]


def test_r1_dois_elementos_iguais():
    assert strange_sort_list([4, 4]) == [4, 4]


# R1 - duplicatas: remove apenas uma ocorrencia por iteracao (list.remove)

def test_r1_duplicatas_mistas():
    assert strange_sort_list([1, 1, 2, 2]) == [1, 2, 1, 2]


def test_r1_duplicatas_com_minimo_repetido():
    assert strange_sort_list([2, 1, 1, 3]) == [1, 3, 1, 2]


def test_r1_valor_minimo_e_maximo_repetidos_alternados():
    assert strange_sort_list([5, 1, 5, 1]) == [1, 5, 1, 5]


# R1 - numeros negativos e zero (fronteira de sinal)

def test_r1_inteiros_negativos():
    assert strange_sort_list([-3, -1, -2, 0]) == [-3, 0, -2, -1]


def test_r1_zero_como_minimo_e_maximo():
    assert strange_sort_list([0, -1, 1]) == [-1, 1, 0]


def test_r1_apenas_negativos():
    assert strange_sort_list([-5, -10, -1]) == [-10, -1, -5]


# R1 - ordem de entrada nao importa para o resultado (mesmo multiconjunto)

def test_r1_entrada_ja_ordenada_crescente():
    assert strange_sort_list([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]


def test_r1_entrada_ja_ordenada_decrescente():
    assert strange_sort_list([5, 4, 3, 2, 1]) == [1, 5, 2, 4, 3]


# R1 - comprimento impar e par (ambos os desfechos do laco)

def test_r1_comprimento_impar_termina_com_ramo_min():
    assert strange_sort_list([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]


def test_r1_comprimento_par_termina_com_ramo_max():
    assert strange_sort_list([1, 2, 3, 4, 5, 6]) == [1, 6, 2, 5, 3, 4]


# R1 - valores grandes

def test_r1_valores_grandes():
    assert strange_sort_list([1000000, -1000000, 0]) == [-1000000, 1000000, 0]


# R1 - a funcao modifica a lista de entrada (efeito colateral atual, fixado)

def test_r1_efeito_colateral_esvazia_lista_de_entrada():
    entrada = [1, 2, 3, 4]
    strange_sort_list(entrada)
    assert entrada == []


def test_r1_efeito_colateral_lista_vazia_permanece_vazia():
    entrada = []
    assert strange_sort_list(entrada) == []
    assert entrada == []


# R1 - retorno e uma nova lista distinta da entrada

def test_r1_retorno_e_objeto_novo_nao_a_mesma_referencia():
    entrada = [2, 1]
    resultado = strange_sort_list(entrada)
    assert resultado is not entrada


# R1 - entradas invalidas: o codigo atual nao valida tipos

def test_r1_entrada_nao_lista_levanta_erro_tipo_none():
    with pytest.raises(TypeError):
        strange_sort_list(None)


def test_r1_entrada_inteiro_levanta_erro_tipo():
    with pytest.raises(TypeError):
        strange_sort_list(5)


def test_r1_elementos_de_tipos_misturados_levantam_erro_de_comparacao():
    with pytest.raises(TypeError):
        strange_sort_list([1, "a", 2])
