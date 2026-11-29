import pytest
from alvo import sum_product


# R1 — Lista vazia: soma 0 e produto 1 (valores neutros)
def test_r1_lista_vazia_retorna_soma_zero_e_produto_um():
    assert sum_product([]) == (0, 1)


# R1 — Exemplo da docstring
def test_r1_exemplo_docstring_1_2_3_4():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


# R1 — Retorno é sempre uma tupla de dois elementos
def test_r1_retorno_e_tupla_de_dois_elementos():
    resultado = sum_product([1, 2])
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


# R1 — Um único elemento: soma e produto são o próprio elemento
def test_r1_um_elemento_positivo():
    assert sum_product([5]) == (5, 5)


# R1 — Um único elemento zero
def test_r1_um_elemento_zero():
    assert sum_product([0]) == (0, 0)


# R1 — Um único elemento negativo
def test_r1_um_elemento_negativo():
    assert sum_product([-7]) == (-7, -7)


# R1 — Elemento zero na lista zera o produto, soma inalterada
def test_r1_zero_na_lista_zera_produto():
    assert sum_product([3, 0, 4]) == (7, 0)


# R1 — Zeros em toda a lista
def test_r1_todos_zeros():
    assert sum_product([0, 0, 0]) == (0, 0)


# R1 — Números negativos somados e multiplicados
def test_r1_todos_negativos():
    assert sum_product([-1, -2, -3]) == (-6, -6)


# R1 — Quantidade par de negativos: produto positivo
def test_r1_dois_negativos_produto_positivo():
    assert sum_product([-2, -3]) == (-5, 6)


# R1 — Quantidade ímpar de negativos: produto negativo
def test_r1_tres_negativos_produto_negativo():
    assert sum_product([-2, -3, -4]) == (-9, -24)


# R1 — Mistura de positivos e negativos
def test_r1_mistura_positivos_e_negativos():
    assert sum_product([5, -3, 2, -1]) == (3, 30)


# R1 — Ordem não altera soma nem produto (comutatividade observada)
def test_r1_ordem_nao_altera_resultado():
    assert sum_product([4, 1, 3, 2]) == sum_product([1, 2, 3, 4]) == (10, 24)


# R1 — Valor "1" é neutro no produto
def test_r1_um_como_elemento_neutro_do_produto():
    assert sum_product([1, 1, 1]) == (3, 1)


# R1 — Soma e produto cancelando-se a 0 com elementos opostos
def test_r1_elementos_opostos_soma_zero_produto_negativo():
    assert sum_product([5, -5]) == (0, -25)


# R1 — Valores grandes (sem overflow em Python por inteiros arbitrários)
def test_r1_valores_grandes():
    assert sum_product([10**9, 10**9]) == (2 * 10**9, 10**18)


# R1 — Produto grande com muitos elementos
def test_r1_produto_de_muitos_elementos_grande():
    lista = [2] * 100
    soma, produto = sum_product(lista)
    assert soma == 200
    assert produto == 2**100


# R1 — Lista longa com soma e produto conhecidos
def test_r1_lista_longa_sequencial():
    assert sum_product(list(range(1, 11))) == (55, 3628800)


# R1 — Limite de comprimento: lista de tamanho 2 (menor caso não trivial)
def test_r1_limite_dois_elementos():
    assert sum_product([2, 3]) == (5, 6)


# R1 — Limite: lista de tamanho 1 com valor 1 (neutro)
def test_r1_limite_um_elemento_um():
    assert sum_product([1]) == (1, 1)


# R1 — Entrada inválida: não-lista (tupla) é aceita pela iteração
def test_r1_entrada_tupla_e_aceita():
    assert sum_product((1, 2, 3, 4)) == (10, 24)


# R1 — Entrada inválida: elemento não numérico gera erro na soma
def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        sum_product([1, "2", 3])


# R1 — Entrada inválida: None como elemento gera erro
def test_r1_elemento_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_product([1, None])


# R1 — Entrada inválida: None como lista gera erro na iteração
def test_r1_lista_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_product(None)


# R1 — Entrada inválida: inteiro no lugar da lista gera erro na iteração
def test_r1_inteiro_no_lugar_da_lista_levanta_type_error():
    with pytest.raises(TypeError):
        sum_product(5)
