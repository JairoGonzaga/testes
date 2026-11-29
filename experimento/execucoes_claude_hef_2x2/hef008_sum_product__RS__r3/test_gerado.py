import pytest
from alvo import sum_product


# R1 — Lista vazia: soma = 0 e produto = 1 (elementos neutros)
def test_r1_lista_vazia_retorna_soma_zero_e_produto_um():
    assert sum_product([]) == (0, 1)


# R1 — Exemplo da docstring
def test_r1_exemplo_da_docstring_1_2_3_4():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


# R1 — Elemento único: soma e produto são o próprio valor
def test_r1_um_unico_elemento_positivo():
    assert sum_product([7]) == (7, 7)


# R1 — Elemento único zero: produto zera
def test_r1_um_unico_elemento_zero():
    assert sum_product([0]) == (0, 0)


# R1 — Elemento único negativo
def test_r1_um_unico_elemento_negativo():
    assert sum_product([-5]) == (-5, -5)


# R1 — Lista contendo zero: produto deve ser 0, soma não afetada
def test_r1_lista_com_zero_produto_zero():
    assert sum_product([3, 0, 5]) == (8, 0)


# R1 — Zero no início e no fim da lista
def test_r1_zero_no_inicio_e_no_fim():
    assert sum_product([0, 4, 6, 0]) == (10, 0)


# R1 — Somente zeros
def test_r1_somente_zeros():
    assert sum_product([0, 0, 0]) == (0, 0)


# R1 — Apenas negativos com quantidade par: produto positivo
def test_r1_negativos_quantidade_par_produto_positivo():
    assert sum_product([-1, -2, -3, -4]) == (-10, 24)


# R1 — Apenas negativos com quantidade ímpar: produto negativo
def test_r1_negativos_quantidade_impar_produto_negativo():
    assert sum_product([-1, -2, -3]) == (-6, -6)


# R1 — Misto de positivos e negativos
def test_r1_misto_positivos_e_negativos():
    assert sum_product([-2, 3, -4, 5]) == (2, 120)


# R1 — Um negativo e demais positivos: produto negativo
def test_r1_um_negativo_produto_negativo():
    assert sum_product([-1, 2, 3]) == (4, -6)


# R1 — Soma cancelando-se para zero, produto diferente de zero
def test_r1_soma_zero_com_produto_nao_zero():
    assert sum_product([5, -5]) == (0, -25)


# R1 — Valor 1 é neutro na multiplicação
def test_r1_elementos_um_nao_alteram_produto():
    assert sum_product([1, 1, 1]) == (3, 1)


# R1 — Valor -1 alterna o sinal do produto
def test_r1_menos_um_alterna_sinal_do_produto():
    assert sum_product([-1, 4]) == (3, -4)


# R1 — Ordem dos elementos não altera o resultado
def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert sum_product([4, 3, 2, 1]) == (10, 24)


# R1 — Elementos repetidos
def test_r1_elementos_repetidos():
    assert sum_product([2, 2, 2]) == (6, 8)


# R1 — Lista grande com valores pequenos
def test_r1_lista_longa_de_uns():
    assert sum_product([1] * 100) == (100, 1)


# R1 — Valores grandes: inteiros arbitrários do Python não estouram
def test_r1_valores_grandes_sem_overflow():
    assert sum_product([10**9, 10**9]) == (2 * 10**9, 10**18)


# R1 — Retorno é uma tupla de dois elementos do tipo int
def test_r1_retorno_e_tupla_de_inteiros():
    resultado = sum_product([1, 2])
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2
    assert all(isinstance(v, int) for v in resultado)


# R1 — Ordem do retorno: primeiro soma, depois produto
def test_r1_retorno_ordem_soma_depois_produto():
    soma, produto = sum_product([2, 5])
    assert soma == 7
    assert produto == 10


# R1 — Entrada com tipo não-lista (tuple) é aceita pela iteração
def test_r1_entrada_tupla_funciona_por_iteracao():
    assert sum_product((1, 2, 3, 4)) == (10, 24)


# R1 — Entrada com tipo inválido (não iterável) levanta TypeError
def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        sum_product(5)


# R1 — Elemento não numérico levanta TypeError na soma
def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        sum_product([1, "2", 3])


# R1 — None na lista levanta TypeError
def test_r1_none_na_lista_levanta_type_error():
    with pytest.raises(TypeError):
        sum_product([1, None])


# R1 — None como entrada levanta TypeError
def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_product(None)
