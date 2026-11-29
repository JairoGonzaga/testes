import pytest
from alvo import median


# R1 — Mediana de elementos da lista (ímpar: elemento central; par: média dos dois centrais)


def test_r1_exemplo_docstring_impar():
    # Exemplo da docstring: lista de tamanho ímpar retorna o inteiro do meio
    assert median([3, 1, 2, 4, 5]) == 3




def test_r1_ramo_impar_retorna_elemento_central_sem_media():
    # Ramo ímpar: retorno é o elemento l[len//2] do array ordenado
    resultado = median([5, 1, 3])
    assert resultado == 3
    assert isinstance(resultado, int)


def test_r1_ramo_par_retorna_float():
    # Ramo par: divisão por 2.0 sempre produz float, mesmo com inteiros
    resultado = median([1, 3])
    assert resultado == 2.0
    assert isinstance(resultado, float)


def test_r1_ramo_par_media_de_dois_centrais_inteiros():
    # Ramo par: média dos dois elementos centrais após ordenação
    assert median([1, 2, 3, 4]) == 2.5


def test_r1_ramo_par_media_com_valores_nao_inteiros_ordenados():
    # Ramo par: entrada desordenada é ordenada antes de calcular
    assert median([4, 1, 3, 2]) == 2.5


# Valores-limite: tamanho da lista (ímpar/par, 1 e 2 elementos)


def test_r1_limite_lista_um_elemento():
    # Limite inferior do ramo ímpar: len == 1 -> índice 0
    assert median([7]) == 7
    assert isinstance(median([7]), int)


def test_r1_limite_lista_dois_elementos():
    # Limite inferior do ramo par: len == 2 -> índices 0 e 1
    assert median([10, 20]) == 15.0


def test_r1_limite_lista_tres_elementos():
    # Transição par->ímpar: len == 3 usa ramo ímpar
    assert median([9, 2, 5]) == 5


def test_r1_limite_lista_quatro_elementos():
    # Transição ímpar->par: len == 4 usa ramo par
    assert median([9, 2, 5, 1]) == 3.5


# Valores-limite: ordenação e duplicatas


def test_r1_elementos_repetidos_impar():
    # Duplicatas afetam a posição central após ordenação
    assert median([2, 2, 2, 2, 9]) == 2


def test_r1_elementos_repetidos_par():
    # Duplicatas nos dois centrais: média preserva o valor
    assert median([1, 5, 5, 9]) == 5.0


def test_r1_todos_iguais_par():
    assert median([4, 4, 4, 4]) == 4.0


def test_r1_todos_iguais_impar():
    assert median([4, 4, 4]) == 4


# Valores-limite: negativos, zero e ponto flutuante


def test_r1_valores_negativos_impar():
    assert median([-3, -1, -2]) == -2


def test_r1_valores_negativos_par():
    assert median([-4, -1, -3, -2]) == -2.5


def test_r1_zero_no_centro_impar():
    assert median([-1, 0, 1]) == 0


def test_r1_zero_na_media_par():
    # Média de -1 e 1 é 0.0
    assert median([-1, 1]) == 0.0


def test_r1_floats_impar():
    assert median([1.5, 0.5, 2.5]) == 1.5


def test_r1_floats_par():
    assert median([1.0, 2.0, 3.0, 4.0]) == 2.5


def test_r1_mistura_int_float_par():
    assert median([1, 2.0]) == 1.5


# Ordem de entrada e não mutação de comportamento observável


def test_r1_independe_da_ordem_de_entrada_impar():
    assert median([5, 4, 3, 2, 1]) == median([1, 2, 3, 4, 5]) == 3


def test_r1_independe_da_ordem_de_entrada_par():
    assert median([6, 1, 4, 2]) == median([1, 2, 4, 6]) == 3.0


# Entradas inválidas: comportamento atual (exceções propagadas do código)


def test_r1_entrada_vazia_levanta_index_error():
    # Lista vazia: len % 2 == 0 -> acessa l[-1] e l[0] em lista vazia
    with pytest.raises(IndexError):
        median([])


def test_r1_none_levanta_type_error():
    # sorted(None) não é suportado
    with pytest.raises(TypeError):
        median(None)


def test_r1_elementos_incomparaveis_levanta_type_error():
    # sorted com tipos misturados não comparáveis
    with pytest.raises(TypeError):
        median([1, "a", 3])


def test_r1_valor_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        median(5)
