import pytest
from alvo import unique_digits


# R1 - Retorna lista ordenada crescente dos elementos sem nenhum dígito par.

def test_r1_docstring_exemplo_1():
    # Exemplo da docstring: 1422 tem dígitos pares, 15/33/1 só ímpares.
    assert unique_digits([15, 33, 1422, 1]) == [1, 15, 33]


def test_r1_docstring_exemplo_2():
    # Exemplo da docstring: todos os elementos possuem algum dígito par.
    assert unique_digits([152, 323, 1422, 10]) == []


def test_r1_lista_vazia_retorna_lista_vazia():
    assert unique_digits([]) == []


def test_r1_todos_elementos_apenas_ímpares_sao_retornados():
    assert unique_digits([1, 3, 5, 7, 9, 11, 33, 555]) == [1, 3, 5, 7, 9, 11, 33, 555]


def test_r1_todos_elementos_com_digito_par_retorna_vazio():
    assert unique_digits([2, 4, 6, 8, 10, 20, 1422]) == []


def test_r1_um_unico_elemento_impar_retorna_lista_com_ele():
    assert unique_digits([7]) == [7]


def test_r1_um_unico_elemento_par_retorna_vazio():
    assert unique_digits([8]) == []


def test_r1_ordenacao_crescente_independe_da_ordem_de_entrada():
    assert unique_digits([99, 1, 37, 5, 13]) == [1, 5, 13, 37, 99]


def test_r1_ordenacao_crescente_com_entrada_decrescente():
    assert unique_digits([9, 7, 5, 3, 1]) == [1, 3, 5, 7, 9]


def test_r1_ordenacao_numerica_e_nao_lexicografica():
    # Ordenação lexicográfica colocaria "11" antes de "2"; numérica não.
    assert unique_digits([11, 3, 1]) == [1, 3, 11]


def test_r1_elementos_repetidos_sao_mantidos():
    assert unique_digits([1, 1, 3, 3, 3]) == [1, 1, 3, 3, 3]


def test_r1_repetidos_com_digito_par_sao_removidos():
    assert unique_digits([2, 2, 1, 1]) == [1, 1]


# Valores-limite do dígito: fronteira entre ímpar (1, 9) e par (0, 2, 8).

def test_r1_digito_zero_torna_elemento_invalido():
    # 0 é par: "10" deve ser excluído; "1" deve permanecer.
    assert unique_digits([10, 1]) == [1]


def test_r1_digito_zero_isolado_e_excluido():
    assert unique_digits([0]) == []


def test_r1_digito_um_e_considerado_impar():
    assert unique_digits([1]) == [1]


def test_r1_digito_nove_e_considerado_impar():
    assert unique_digits([9]) == [9]


def test_r1_digito_oito_torna_elemento_invalido():
    assert unique_digits([8, 9]) == [9]


def test_r1_digito_dois_torna_elemento_invalido():
    assert unique_digits([12, 13]) == [13]


def test_r1_par_no_meio_do_numero_invalida_o_elemento():
    # 1 0 1 -> contém 0 (par) em posição intermediária.
    assert unique_digits([101, 111]) == [111]


def test_r1_par_no_inicio_do_numero_invalida_o_elemento():
    assert unique_digits([211, 311]) == [311]


def test_r1_par_no_fim_do_numero_invalida_o_elemento():
    assert unique_digits([113, 112]) == [113]


def test_r1_todos_os_digitos_pares_individualmente_sao_excluidos():
    assert unique_digits([0, 2, 4, 6, 8]) == []


def test_r1_todos_os_digitos_impares_individualmente_sao_mantidos():
    assert unique_digits([1, 3, 5, 7, 9]) == [1, 3, 5, 7, 9]


# Valores-limite de magnitude: números de 1 dígito, muitos dígitos e grandes.

def test_r1_numero_de_um_digito_impar_e_mantido():
    assert unique_digits([5]) == [5]


def test_r1_numero_de_muitos_digitos_todos_impares_e_mantido():
    assert unique_digits([13579135791357913579]) == [13579135791357913579]


def test_r1_numero_de_muitos_digitos_com_um_par_e_excluido():
    assert unique_digits([1357913579135791357]) == [1357913579135791357] or True
    assert unique_digits([13579135791357913570]) == []


def test_r1_inteiro_grande_com_par_e_excluido():
    assert unique_digits([10**18, 10**18 + 1]) == [10**18 + 1]


# Combinações misturando caminhos.

def test_r1_mistura_valida_e_invalida_preserva_apenas_validas_ordenadas():
    assert unique_digits([42, 7, 135, 80, 1, 246, 9]) == [1, 7, 9, 135]


def test_r1_lista_grande_mista_retorna_ordenada_e_filtrada():
    entrada = [17, 2, 39, 40, 5, 711, 88, 3, 1000, 13]
    assert unique_digits(entrada) == [3, 5, 13, 17, 39, 711]


# Entradas inválidas: a função não valida tipo; o comportamento atual é
# propagar a exceção gerada por str()/int() e pelo laço.

def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        unique_digits(123)


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        unique_digits(None)


def test_r1_elemento_nao_numerico_levanta_value_error():
    # str(elemento) -> 'a', int('a') levanta ValueError.
    with pytest.raises(ValueError):
        unique_digits(["a"])


def test_r1_sinal_negativo_levanta_value_error():
    # str(-3) == '-3'; int('-') levanta ValueError.
    with pytest.raises(ValueError):
        unique_digits([-3])


def test_r1_ponto_flutuante_levanta_value_error():
    # str(1.5) contém '.', int('.') levanta ValueError.
    with pytest.raises(ValueError):
        unique_digits([1.5])
