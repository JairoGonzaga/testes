import pytest
from alvo import solution


# R1: soma dos elementos ímpares que estão em posições pares (índice 0, 2, 4, ...)


def test_r1_exemplo_docstring_1():
    # [5, 8, 7, 1]: índices pares 0 (5) e 2 (7) são ímpares -> 5 + 7 = 12
    assert solution([5, 8, 7, 1]) == 12


def test_r1_exemplo_docstring_2():
    # todos ímpares em posições pares: 3 + 3 + 3 = 9
    assert solution([3, 3, 3, 3, 3]) == 9


def test_r1_exemplo_docstring_3():
    # 30 é par (índice 0) e 321 é ímpar mas em índice 3 (ímpar) -> 0
    assert solution([30, 13, 24, 321]) == 0


def test_r1_elemento_unico_impar():
    # único elemento, índice 0 (par) e ímpar
    assert solution([1]) == 1


def test_r1_elemento_unico_par():
    # único elemento par -> nenhum contribui
    assert solution([2]) == 0


def test_r1_ignora_impares_em_posicoes_impares():
    # índices 1 e 3 são ímpares em posição ímpar -> ignorados
    assert solution([2, 3, 4, 5]) == 0


def test_r1_soma_somente_posicoes_pares_impares():
    # índices pares: 0 (1, ímpar), 2 (3, ímpar), 4 (6, par) -> 1 + 3 = 4
    assert solution([1, 2, 3, 4, 6]) == 4


def test_r1_limite_indice_zero_impar_incluido():
    # limite inferior do índice: idx == 0 é par e deve ser considerado
    assert solution([7, 0]) == 7


def test_r1_limite_indice_um_impar_excluido():
    # idx == 1 é ímpar e não deve ser considerado
    assert solution([0, 7]) == 0


def test_r1_limite_valor_par_excluido_em_posicao_par():
    # idx 0 par (valor 2) não é ímpar -> excluído
    assert solution([2, 1, 4]) == 0


def test_r1_limite_valor_impar_incluido_em_posicao_par():
    # valor ímpar mínimo (1) em posição par -> incluído
    assert solution([1, 2, 1]) == 2


def test_r1_negativos_impares_em_posicao_par():
    # x % 2 == 1 para negativos ímpares em Python (-3 % 2 == 1) -> incluídos
    assert solution([-3, 0, -5]) == -8


def test_r1_negativos_pares_excluidos():
    # -4 % 2 == 0 -> excluído
    assert solution([-4, 1, -2]) == 0


def test_r1_zero_nao_contribui():
    # zero é par, não contribui
    assert solution([0, 0, 0]) == 0


def test_r1_valores_grandes():
    # valores grandes em posições pares ímpares
    assert solution([10**9 + 1, 0, 10**9 + 3]) == 2 * 10**9 + 4


def test_r1_lista_longa_padrao_alternado():
    # índices pares: 0,2,4,6,8 -> valores 1,3,5,7,9 (todos ímpares) -> 25
    lst = [1, 100, 3, 100, 5, 100, 7, 100, 9, 100]
    assert solution(lst) == 25


def test_r1_lista_longa_sem_impares_em_pares():
    lst = [2, 1, 4, 3, 6, 5, 8, 7]
    assert solution(lst) == 0


def test_r1_resultado_inteiro_tipo():
    # soma de inteiros retorna int
    assert isinstance(solution([1, 3, 5]), int)


def test_r1_entrada_vazia_retorna_zero():
    # entrada fora da especificação ("non-empty"); o código atual retorna 0
    assert solution([]) == 0


def test_r1_entrada_nao_lista_tupla_funciona():
    # o código aceita qualquer iterável indexável por enumerate
    assert solution((5, 8, 7, 1)) == 12


def test_r1_entrada_com_float_ímpar_aceita_resultado_float():
    # float: 3.0 % 2 == 1.0 == 1 -> considerado ímpar; retorno é float
    assert solution([3.0, 2.0, 5.0]) == 8.0


def test_r1_entrada_none_levanta_erro():
    # None não é iterável -> comportamento atual é TypeError
    with pytest.raises(TypeError):
        solution(None)


def test_r1_elementos_nao_numericos_levantam_erro():
    # strings não suportam % com int de forma numérica -> TypeError
    with pytest.raises(TypeError):
        solution(["a", "b"])
