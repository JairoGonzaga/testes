import pytest
from alvo import make_a_pile


# R1 — Primeiro nível tem exatamente n pedras e a sequência segue
# incrementos de 2 (próximo ímpar se n ímpar, próximo par se n par).


def test_r1_exemplo_docstring_n3():
    # Exemplo da docstring: make_a_pile(3) == [3, 5, 7]
    assert make_a_pile(3) == [3, 5, 7]


def test_r1_primeiro_nivel_igual_a_n_para_impar():
    resultado = make_a_pile(5)
    assert resultado[0] == 5


def test_r1_primeiro_nivel_igual_a_n_para_par():
    resultado = make_a_pile(4)
    assert resultado[0] == 4


def test_r1_tamanho_da_lista_igual_a_n():
    for n in [1, 2, 3, 4, 5, 10]:
        assert len(make_a_pile(n)) == n


def test_r1_incremento_constante_de_2_entre_niveis():
    resultado = make_a_pile(6)
    diffs = [resultado[i + 1] - resultado[i] for i in range(len(resultado) - 1)]
    assert all(d == 2 for d in diffs)


# R1 — Caminho com n ímpar (ramo "próximo ímpar").


def test_r1_caminho_impar_n1():
    assert make_a_pile(1) == [1]


def test_r1_caminho_impar_n3():
    assert make_a_pile(3) == [3, 5, 7]


def test_r1_caminho_impar_n5():
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_r1_caminho_impar_todos_niveis_sao_impares():
    resultado = make_a_pile(7)
    assert all(x % 2 == 1 for x in resultado)


# R1 — Caminho com n par (ramo "próximo par").


def test_r1_caminho_par_n2():
    assert make_a_pile(2) == [2, 4]


def test_r1_caminho_par_n4():
    assert make_a_pile(4) == [4, 6, 8, 10]


def test_r1_caminho_par_n6():
    assert make_a_pile(6) == [6, 8, 10, 12, 14, 16]


def test_r1_caminho_par_todos_niveis_sao_pares():
    resultado = make_a_pile(8)
    assert all(x % 2 == 0 for x in resultado)


# Valores-limite da entrada (fronteira entre o menor valor válido e o próximo).


def test_r1_limite_inferior_n1_retorna_lista_com_um_elemento():
    assert make_a_pile(1) == [1]


def test_r1_limite_n2_e_n1_mudam_paridade():
    assert make_a_pile(1) == [1]
    assert make_a_pile(2) == [2, 4]


# Limite zero: a list comprehension com range(0) produz lista vazia.


def test_r1_limite_n0_retorna_lista_vazia():
    assert make_a_pile(0) == []


# Entradas negativas: range(negativo) é vazio, o código devolve lista vazia.


def test_r1_entrada_negativa_retorna_lista_vazia():
    assert make_a_pile(-1) == []


def test_r1_entrada_negativa_grande_retorna_lista_vazia():
    assert make_a_pile(-10) == []


# Tipo de retorno.


def test_r1_retorno_e_lista():
    assert isinstance(make_a_pile(3), list)


def test_r1_elementos_sao_inteiros():
    assert all(isinstance(x, int) for x in make_a_pile(5))


# Entradas não inteiras: o código não as valida; range() levanta TypeError.


def test_r1_entrada_float_levanta_type_error():
    with pytest.raises(TypeError):
        make_a_pile(3.0)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        make_a_pile("3")


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        make_a_pile(None)
