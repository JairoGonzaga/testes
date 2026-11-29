import pytest
from alvo import solution


# ---------------------------------------------------------------------------
# R1 - Soma dos elementos ímpares que estão em posições pares (índice 0, 2, 4...)
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_1():
    assert solution([5, 8, 7, 1]) == 12


def test_r1_exemplo_docstring_2():
    assert solution([3, 3, 3, 3, 3]) == 9


def test_r1_exemplo_docstring_3():
    assert solution([30, 13, 24, 321]) == 0


# Caminho: elemento ímpar em posição par é somado (condição verdadeira)
def test_r1_unico_elemento_impar_posicao_par_somado():
    assert solution([7]) == 7


# Caminho: elemento par em posição par NÃO é somado (x%2==1 falso)
def test_r1_unico_elemento_par_posicao_par_ignorado():
    assert solution([8]) == 0


# Caminho: elemento ímpar em posição ímpar NÃO é somado (idx%2==0 falso)
def test_r1_impar_em_posicao_impar_ignorado():
    assert solution([2, 5]) == 0


# Caminho: elemento par em posição ímpar NÃO é somado (ambas falsas)
def test_r1_par_em_posicao_impar_ignorado():
    assert solution([2, 4]) == 0


# Limite do índice: índice 0 é par e deve ser considerado
def test_r1_indice_zero_considerado():
    assert solution([1, 2]) == 1


# Limite do índice: índice 1 é ímpar e NÃO deve ser considerado
def test_r1_indice_um_nao_considerado():
    assert solution([2, 1]) == 0


# Limite do índice: índice 2 (primeiro par após o zero) é considerado
def test_r1_indice_dois_considerado():
    assert solution([2, 4, 3]) == 3


# Limite do módulo ímpar: 1 é ímpar
def test_r1_valor_um_e_impar():
    assert solution([1]) == 1


# Limite do módulo ímpar: 0 é par
def test_r1_valor_zero_nao_somado():
    assert solution([0]) == 0


# Números negativos ímpares: Python x%2 == 1 para ímpares negativos? Não (-3%2 == 1 sim)
def test_r1_negativo_impar_em_posicao_par_somado():
    assert solution([-3]) == -3


def test_r1_negativo_impar_em_posicao_impar_ignorado():
    assert solution([2, -3]) == 0


def test_r1_negativo_par_em_posicao_par_ignorado():
    assert solution([-4]) == 0


def test_r1_mistura_negativos_e_positivos():
    # posições pares: -1 (ímpar, soma), 5 (ímpar, soma), -6 (par, ignora)
    assert solution([-1, 9, 5, 9, -6]) == 4


# Sequência mista com vários tipos de elementos
def test_r1_mistura_pares_e_impares_em_todas_posicoes():
    # idx0=2(par,x) idx1=3(ímpar pos ímpar,x) idx2=5(soma) idx3=6(x) idx4=7(soma)
    assert solution([2, 3, 5, 6, 7]) == 12


# Todos ímpares em posições pares (lista de tamanho par)
def test_r1_todos_impares_lista_longa():
    assert solution([1, 3, 5, 7, 9, 11]) == 1 + 5 + 9


# Lista de tamanho 1 com valor grande
def test_r1_valor_grande_impar():
    assert solution([1000001]) == 1000001


# Soma resulta em zero mesmo com elementos ímpares (cancelamento por negativos)
def test_r1_soma_resultando_em_zero():
    assert solution([3, 0, -3]) == 0


# Zeros: nenhum é somado
def test_r1_lista_de_zeros():
    assert solution([0, 0, 0, 0]) == 0


# Lista de pares apenas
def test_r1_somente_pares_retorna_zero():
    assert solution([2, 4, 6, 8, 10]) == 0


# Lista de ímpares em posições ímpares apenas
def test_r1_somente_impares_em_posicoes_impares_retorna_zero():
    assert solution([2, 3, 4, 5, 6, 7]) == 0


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / limites de tipo (comportamento atual)
# ---------------------------------------------------------------------------

# Lista vazia: a especificação exige não-vazia, mas o código devolve 0
def test_r1_lista_vazia_retorna_zero():
    assert solution([]) == 0


# Floats: x%2 funciona, 3.0%2 == 1.0 == True, então é somado
def test_r1_float_impar_em_posicao_par_somado():
    assert solution([3.0]) == 3.0


def test_r1_float_nao_inteiro_em_posicao_par_ignorado():
    # 3.5 % 2 == 1.5, não é == 1, portanto não é somado
    assert solution([3.5]) == 0


# Tipo não numérico: strings causam TypeError no módulo
def test_r1_string_na_lista_levanta_type_error():
    with pytest.raises(TypeError):
        solution(["a"])


# Elemento None: None % 2 levanta TypeError
def test_r1_none_na_lista_levanta_type_error():
    with pytest.raises(TypeError):
        solution([None])


# Entrada que não é lista: tuplas funcionam (enumerate/iteração)
def test_r1_tupla_funciona_como_entrada():
    assert solution((5, 8, 7, 1)) == 12


# Entrada None como lista: enumerate(None) levanta TypeError
def test_r1_argumento_none_levanta_type_error():
    with pytest.raises(TypeError):
        solution(None)
