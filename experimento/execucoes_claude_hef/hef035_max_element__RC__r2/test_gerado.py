import pytest

from alvo import max_element


# R1 — Retorna o maior elemento da lista.


def test_r1_exemplo_docstring_simples():
    # Exemplo 1 da docstring
    assert max_element([1, 2, 3]) == 3


def test_r1_exemplo_docstring_com_negativos_e_repeticao():
    # Exemplo 2 da docstring
    assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == 123


def test_r1_lista_com_um_unico_elemento():
    # Caminho do laço: primeiro elemento é também o único e o máximo
    assert max_element([7]) == 7


def test_r1_lista_com_um_unico_elemento_negativo():
    assert max_element([-7]) == -7


def test_r1_maximo_no_primeiro_elemento():
    # Comparação e > m nunca verdadeira após a inicialização
    assert max_element([10, 1, 2, 3]) == 10


def test_r1_maximo_no_ultimo_elemento():
    # Atualização de m ocorre na última iteração
    assert max_element([1, 2, 3, 10]) == 10


def test_r1_maximo_no_meio_da_lista():
    assert max_element([1, 10, 3]) == 10


def test_r1_todos_os_elementos_iguais():
    # e > m nunca verdadeira: retorna o valor inicial
    assert max_element([4, 4, 4, 4]) == 4


def test_r1_elementos_em_ordem_crescente():
    assert max_element([1, 2, 3, 4, 5]) == 5


def test_r1_elementos_em_ordem_decrescente():
    assert max_element([5, 4, 3, 2, 1]) == 5


def test_r1_todos_negativos():
    # Garante que o valor inicial negativo é substituído por maior negativo
    assert max_element([-10, -3, -7, -1, -20]) == -1


def test_r1_zero_como_maximo_entre_negativos():
    assert max_element([-5, -2, 0, -8]) == 0


def test_r1_negativo_maior_que_zero_ausente():
    # Limite: zero não deve ser retornado se todos forem negativos e o maior for negativo
    assert max_element([0, -1]) == 0


def test_r1_limite_comparacao_maior_estrito_valor_repetido_no_inicio():
    # Valor repetido igual ao máximo: retorna o valor (não altera o resultado)
    assert max_element([9, 9, 1]) == 9


def test_r1_limite_diferenca_minima_acima():
    # Limite da comparação e > m: diferença de 1 unidade
    assert max_element([3, 4]) == 4


def test_r1_limite_diferenca_minima_abaixo():
    assert max_element([4, 3]) == 4


def test_r1_inteiros_grandes():
    assert max_element([10**12, 10**6, -10**12]) == 10**12


def test_r1_floats():
    assert max_element([1.5, 2.25, -0.5, 2.0]) == 2.25


def test_r1_mistura_int_e_float():
    assert max_element([1, 2.5, 2]) == 2.5


def test_r1_strings_comparaveis():
    # Comportamento atual com tipos comparáveis além de números
    assert max_element(["apple", "pear", "banana"]) == "pear"


def test_r1_retorna_o_proprio_objeto_do_maior_elemento():
    # Garante retorno do elemento (não cópia convertida)
    a = {"v": 1}
    b = {"v": 2}
    # dicts não são comparáveis com >; usa-se tupla para verificar identidade via lista de objetos ordenáveis
    class Peso:
        def __init__(self, v):
            self.v = v

        def __gt__(self, other):
            return self.v > other.v

    p1, p2, p3 = Peso(1), Peso(5), Peso(3)
    assert max_element([p1, p2, p3]) is p2


# Entradas inválidas (comportamento atual: não tratadas explicitamente)


def test_r1_lista_vazia_levanta_indexerror():
    # l[0] falha em lista vazia; o código atual não trata esse caso
    with pytest.raises(IndexError):
        max_element([])


def test_r1_tipos_incomparaveis_levantam_typeerror():
    with pytest.raises(TypeError):
        max_element([1, "a", 2])


def test_r1_none_na_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        max_element([1, None, 2])


def test_r1_entrada_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        max_element(5)
