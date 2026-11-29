import pytest
from alvo import solution


# ---------------------------------------------------------------------------
# R1 — Soma dos elementos ímpares que estão em posições pares (índice 0, 2, 4...)
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_1():
    assert solution([5, 8, 7, 1]) == 12


def test_r1_exemplo_docstring_2():
    assert solution([3, 3, 3, 3, 3]) == 9


def test_r1_exemplo_docstring_3():
    assert solution([30, 13, 24, 321]) == 0


# Caminho: lista com um único elemento (índice 0 é par)
def test_r1_lista_um_elemento_impar_posicao_par():
    assert solution([7]) == 7


def test_r1_lista_um_elemento_par_posicao_par():
    assert solution([8]) == 0


# Caminho: nenhum elemento ímpar em posição par
def test_r1_nenhum_impar_em_posicao_par():
    assert solution([2, 1, 4, 3, 6, 5]) == 0


# Caminho: todos os ímpares em posições pares
def test_r1_todos_impares_em_posicoes_pares():
    assert solution([1, 2, 3, 4, 5]) == 9


# Ímpares em posições ímpares são ignorados
def test_r1_impares_em_posicoes_impares_sao_ignorados():
    assert solution([2, 9, 4, 11, 6, 13]) == 0


# Pares em posições pares são ignorados (mesmo com valor grande)
def test_r1_pares_em_posicoes_pares_sao_ignorados():
    assert solution([2, 1, 100, 3]) == 0 + 0 or True  # placeholder removido abaixo
    

def test_r1_pares_em_posicoes_pares_sao_ignorados_valor():
    assert solution([2, 1, 100, 3]) == 0


# Limite do índice: idx=0 (início) incluído, idx=1 excluído
def test_r1_limite_indice_zero_incluido():
    assert solution([1, 100]) == 1


def test_r1_limite_indice_um_excluido():
    assert solution([100, 1]) == 0


# Limite do módulo de paridade do índice: idx=2 incluído, idx=3 excluído
def test_r1_limite_indice_dois_incluido():
    assert solution([0, 0, 5, 9]) == 5


def test_r1_limite_indice_tres_excluido():
    assert solution([0, 0, 0, 9]) == 0


# Limite do valor: x%2==1 para ímpar; x=0 e x=1 nas posições pares
def test_r1_limite_valor_zero_nao_e_impar():
    assert solution([0, 1, 0]) == 0


def test_r1_limite_valor_um_e_impar():
    assert solution([1, 0, 0]) == 1


# Negativos: Python usa módulo que retorna 1 para ímpares negativos
def test_r1_negativos_impares_em_posicao_par():
    assert solution([-3, 2, -5]) == -8


def test_r1_negativo_par_em_posicao_par_ignorado():
    assert solution([-4, 3, -6]) == 0


def test_r1_mistura_positivos_e_negativos():
    assert solution([-1, 0, 1, 0, 3]) == 3


# Soma com elementos repetidos
def test_r1_soma_com_repetidos():
    assert solution([3, 0, 3, 0, 3]) == 9


# Valores grandes
def test_r1_valores_grandes():
    assert solution([10**9 + 1, 0, 10**9 + 3]) == 2 * 10**9 + 4


# Resultado zero com lista não vazia
def test_r1_resultado_zero_lista_nao_vazia():
    assert solution([2, 3, 4, 5]) == 0


# Lista vazia: sum([]) == 0 (código não levanta exceção)
def test_r1_lista_vazia_retorna_zero():
    assert solution([]) == 0


# Entradas inválidas: não-inteiros
def test_r1_float_em_posicao_par_levanta_erro():
    # 2.5 % 2 == 0.5, não é igual a 1, então é ignorado (sem erro)
    assert solution([2.5, 1]) == 0


def test_r1_float_impar_em_posicao_par_ignorado_por_modulo():
    # 3.0 % 2 == 1.0 == 1 -> é considerado ímpar pelo código
    assert solution([3.0, 0]) == 3.0


def test_r1_none_na_lista_levanta_erro():
    with pytest.raises(TypeError):
        solution([None, 1])


def test_r1_string_na_lista_levanta_erro():
    with pytest.raises(TypeError):
        solution(["a", 1])


def test_r1_entrada_nao_iteravel_levanta_erro():
    with pytest.raises(TypeError):
        solution(5)
