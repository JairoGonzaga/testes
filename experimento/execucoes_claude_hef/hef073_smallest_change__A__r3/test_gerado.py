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


def test_r1_array_vazio_e_palindromo_retorna_0():
    # Array vazio lê-se igual de trás para frente
    assert smallest_change([]) == 0


def test_r1_um_elemento_e_palindromo_retorna_0():
    # Um único elemento é trivialmente palíndromo
    assert smallest_change([7]) == 0


def test_r1_dois_elementos_iguais_retorna_0():
    assert smallest_change([5, 5]) == 0


def test_r1_dois_elementos_diferentes_retorna_1():
    # Basta alterar um dos dois elementos para igualar os extremos
    assert smallest_change([1, 2]) == 1


def test_r1_palindromo_com_elementos_repetidos_retorna_0():
    assert smallest_change([4, 4, 4, 4]) == 0


def test_r1_todos_extremos_diferentes_retorna_metade_arredondada_para_baixo():
    # Pares (1,4), (2,3) são diferentes: 2 alterações
    assert smallest_change([1, 2, 3, 4]) == 2


def test_r1_array_impar_com_centro_irrelevante_ignora_meio():
    # Pares (1,1) e (2,2) são iguais; o elemento central 9 não exige alteração
    assert smallest_change([1, 2, 9, 2, 1]) == 0


def test_r1_apenas_um_par_divergente_retorna_1():
    # Apenas o par (1,3) diverge
    assert smallest_change([1, 5, 2, 5, 3]) == 1


def test_r1_valores_negativos_sao_tratados_como_inteiros():
    assert smallest_change([-1, 2, 3, -1]) == 0
    assert smallest_change([-1, 2, 3, 1]) == 1


def test_r1_nao_depende_de_ordem_de_pares_externos_para_contagem_total():
    # Pares (1,9) e (2,8) divergem; (3,3) é igual -> 2 alterações
    assert smallest_change([1, 2, 3, 8, 9]) == 2
