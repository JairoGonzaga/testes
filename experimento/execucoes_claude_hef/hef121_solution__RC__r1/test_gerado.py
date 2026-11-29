import pytest
from alvo import solution


# ---------------------------------------------------------------------------
# R1 - Soma dos elementos ímpares que estão em posições pares (índice % 2 == 0)
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_1():
    assert solution([5, 8, 7, 1]) == 12


def test_r1_exemplo_docstring_2():
    assert solution([3, 3, 3, 3, 3]) == 9


def test_r1_exemplo_docstring_3():
    assert solution([30, 13, 24, 321]) == 0


# Caminho: lista com um único elemento
def test_r1_lista_um_elemento_impar_posicao_par():
    assert solution([7]) == 7


def test_r1_lista_um_elemento_par_posicao_par():
    assert solution([8]) == 0


def test_r1_lista_um_elemento_zero():
    assert solution([0]) == 0


# Caminho: índice par com valor ímpar (condição verdadeira nos dois operandos)
def test_r1_impar_em_posicao_par_inicio():
    assert solution([1, 2]) == 1


def test_r1_impar_em_posicao_par_fim_lista_par_tamanho():
    assert solution([2, 4, 6, 9]) == 0


def test_r1_impar_em_posicao_par_fim_lista_impar_tamanho():
    assert solution([2, 4, 9]) == 9


# Caminho: índice ímpar com valor ímpar (idx%2==0 falso) -> ignorado
def test_r1_impar_em_posicao_impar_ignorado():
    assert solution([2, 3]) == 0


def test_r1_impares_apenas_em_posicoes_impares_ignorados():
    assert solution([2, 5, 4, 7, 6, 9]) == 0


# Caminho: índice par com valor par (x%2==1 falso) -> ignorado
def test_r1_par_em_posicao_par_ignorado():
    assert solution([2, 1, 4, 3]) == 0


# Caminho: combinação mista (ambas condições variando)
def test_r1_mistura_pares_impares_e_posicoes():
    # índices pares: 0->1 (ímpar, soma), 2->3 (ímpar, soma), 4->6 (par, ignora)
    # índices ímpares: 1->2, 3->5 (ignorados)
    assert solution([1, 2, 3, 5, 6]) == 4




# Valores-limite de paridade: negativos, zero e inteiros grandes
def test_r1_negativo_impar_em_posicao_par_somado():
    # Em Python, -3 % 2 == 1, logo é considerado ímpar pelo código atual
    assert solution([-3, 2, -5]) == -8


def test_r1_negativo_par_em_posicao_par_ignorado():
    assert solution([-4, 1, -6]) == 0


def test_r1_zero_em_posicao_par_ignorado():
    assert solution([0, 1, 0]) == 0


def test_r1_inteiros_grandes_impares():
    assert solution([10**9 + 1, 0, 10**9 + 3]) == 2 * 10**9 + 4


# Lista longa (laço percorre muitos índices)
def test_r1_lista_longa_alternando_paridade():
    lst = list(range(100))  # índices pares têm valores pares -> resultado 0
    assert solution(lst) == 0




# Entradas inválidas / limítrofes
def test_r1_lista_vazia_retorna_zero():
    # A especificação diz "non-empty", mas o código atual retorna 0 para lista vazia
    assert solution([]) == 0


def test_r1_entrada_nao_lista_levanta_erro():
    # enumerate aceita iteráveis; inteiro não é iterável -> TypeError
    with pytest.raises(TypeError):
        solution(5)


def test_r1_elementos_nao_inteiros_levantam_erro():
    # x % 2 com string não suportado -> TypeError
    with pytest.raises(TypeError):
        solution(["a", "b"])


