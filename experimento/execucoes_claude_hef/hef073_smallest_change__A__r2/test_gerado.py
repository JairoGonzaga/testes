import pytest
from alvo import smallest_change


# R1 — Número mínimo de alterações para tornar o array palindrômico.
# Uma alteração troca um elemento por qualquer outro valor.

def test_r1_exemplo_oito_elementos_retorna_4():
    # Exemplo da docstring: [1,2,3,5,4,7,9,6] -> 4 alterações
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_r1_exemplo_sete_elementos_retorna_1():
    # Exemplo da docstring: [1,2,3,4,3,2,2] -> 1 alteração
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_r1_exemplo_ja_palindromo_retorna_0():
    # Exemplo da docstring: já é palíndromo -> 0 alterações
    assert smallest_change([1, 2, 3, 2, 1]) == 0


def test_r1_array_vazio_retorna_0():
    # Caso-limite: array vazio é lido igual de trás para frente
    assert smallest_change([]) == 0


def test_r1_um_elemento_retorna_0():
    # Caso-limite: um único elemento é palíndromo
    assert smallest_change([7]) == 0


def test_r1_dois_elementos_iguais_retorna_0():
    # Caso-limite: par já simétrico
    assert smallest_change([5, 5]) == 0


def test_r1_dois_elementos_diferentes_retorna_1():
    # Caso-limite: uma alteração basta para igualar os dois extremos
    assert smallest_change([1, 2]) == 1


def test_r1_tamanho_par_sem_simetria_retorna_metade():
    # Cada par (i, n-1-i) diferente exige uma alteração
    assert smallest_change([1, 2, 3, 4]) == 2


def test_r1_todos_elementos_iguais_retorna_0():
    # Qualquer array constante já é palíndromo
    assert smallest_change([4, 4, 4, 4, 4]) == 0


def test_r1_alteracao_unica_no_meio_de_palindromo_retorna_1():
    # Apenas um par divergente -> uma alteração
    assert smallest_change([1, 2, 9, 2, 3]) == 1


def test_r1_valores_negativos_e_zero_sao_tratados_como_inteiros():
    # Entradas são inteiros em geral; negativos e zero contam normalmente
    assert smallest_change([-1, 0, 3, 0, -2]) == 1
    assert smallest_change([0, -5, 0]) == 0


def test_r1_resultado_nunca_excede_metade_do_tamanho():
    # Cada alteração corrige pelo menos um par; o máximo é floor(n/2)
    arr = [1, 2, 3, 4, 5, 6, 7]
    assert smallest_change(arr) <= len(arr) // 2
    assert smallest_change(arr) == 3


def test_r1_nao_modifica_resultado_por_ordem_dos_pares_externos():
    # Pares simétricos iguais não geram alteração, independentemente de seus valores
    assert smallest_change([9, 1, 2, 1, 9]) == 0
    assert smallest_change([9, 1, 2, 3, 9]) == 1
