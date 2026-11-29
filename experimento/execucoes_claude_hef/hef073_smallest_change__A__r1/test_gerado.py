import pytest

from alvo import smallest_change


# R1 — Número mínimo de alterações para tornar o array palindrômico.
# Cada alteração troca um elemento por qualquer outro valor.


def test_r1_exemplo_da_docstring_quatro_alteracoes():
    # Exemplo explícito da especificação: == 4
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_r1_exemplo_da_docstring_uma_alteracao():
    # Exemplo explícito da especificação: == 1
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_r1_exemplo_da_docstring_ja_palindromo():
    # Exemplo explícito da especificação: == 0
    assert smallest_change([1, 2, 3, 2, 1]) == 0


def test_r1_array_vazio_ja_e_palindromo():
    # Fronteira: array vazio é lido igual de trás para frente.
    assert smallest_change([]) == 0


def test_r1_um_elemento_ja_e_palindromo():
    # Fronteira: um único elemento é sempre palindrômico.
    assert smallest_change([7]) == 0


def test_r1_dois_elementos_iguais_sao_palindromo():
    # Fronteira: par de elementos iguais já é palindrômico.
    assert smallest_change([4, 4]) == 0


def test_r1_dois_elementos_diferentes_exigem_uma_alteracao():
    # Fronteira: par de elementos distintos exige exatamente uma alteração.
    assert smallest_change([4, 5]) == 1


def test_r1_tres_elementos_extremos_diferentes_uma_alteracao():
    # Uma alteração no extremo basta para igualar as pontas.
    assert smallest_change([1, 9, 2]) == 1


def test_r1_array_palindromo_de_comprimento_par():
    # Palíndromo de comprimento par já correto.
    assert smallest_change([1, 2, 2, 1]) == 0


def test_r1_array_palindromo_com_elementos_repetidos():
    assert smallest_change([5, 5, 5, 5, 5]) == 0


def test_r1_todos_pares_diferentes_metade_das_alteracoes():
    # Comprimento par, todos os pares de extremos distintos: n/2 alterações.
    assert smallest_change([1, 2, 3, 4]) == 2


def test_r1_alteracao_nao_depende_do_sentido_da_leitura():
    # Simetria: a contagem é a mesma lendo o array de trás para frente.
    arr = [1, 2, 3, 5, 4, 7, 9, 6]
    assert smallest_change(arr) == smallest_change(list(reversed(arr)))


def test_r1_resultado_nunca_excede_metade_do_comprimento():
    # Cada par de extremos exige no máximo uma alteração.
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert smallest_change(arr) <= len(arr) // 2


def test_r1_resultado_nunca_negativo():
    # Contagem de alterações não pode ser negativa.
    assert smallest_change([3, 1, 4, 1, 5, 9, 2, 6]) >= 0
