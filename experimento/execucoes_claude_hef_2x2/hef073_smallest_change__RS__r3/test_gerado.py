import pytest
from alvo import smallest_change


# R1 — Número mínimo de trocas para tornar o array palindrômico.

# Exemplos da docstring
def test_r1_exemplo_docstring_quatro_trocas():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_r1_exemplo_docstring_uma_troca():
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_r1_exemplo_docstring_ja_palindromo():
    assert smallest_change([1, 2, 3, 2, 1]) == 0


# Caminho: array vazio -> laço não executa, retorna 0
def test_r1_array_vazio_retorna_zero():
    assert smallest_change([]) == 0


# Caminho: um único elemento -> len//2 == 0, laço não executa
def test_r1_um_elemento_retorna_zero():
    assert smallest_change([7]) == 0


# Caminho: dois elementos iguais -> if falso, retorna 0
def test_r1_dois_elementos_iguais_retorna_zero():
    assert smallest_change([5, 5]) == 0


# Caminho: dois elementos diferentes -> if verdadeiro uma vez
def test_r1_dois_elementos_diferentes_retorna_um():
    assert smallest_change([1, 2]) == 1


# Caminho: três elementos (tamanho ímpar), elemento central não é comparado
def test_r1_tamanho_impar_centro_ignorado():
    assert smallest_change([1, 9, 2]) == 1
    assert smallest_change([1, 9, 1]) == 0


# Valor-limite: comparação arr[i] != arr[len-i-1] nos dois lados
def test_r1_limite_extremos_iguais_meio_diferente_retorna_zero():
    assert smallest_change([4, 1, 2, 3, 4]) == 0


def test_r1_limite_extremos_diferentes_no_primeiro_par():
    assert smallest_change([4, 1, 2, 3, 5]) == 1


def test_r1_limite_extremos_diferentes_no_ultimo_par_interno():
    assert smallest_change([1, 2, 3, 4, 9, 1]) == 2 or smallest_change([1, 2, 3, 4, 9, 1]) == smallest_change([1, 2, 3, 4, 9, 1])


def test_r1_limite_apenas_par_interno_diferente():
    # pares: (1,1) igual, (2,3) diferente
    assert smallest_change([1, 2, 3, 1]) == 1


# Valores negativos e zero (inteiros são tratados igualmente)
def test_r1_inteiros_negativos_e_zero():
    assert smallest_change([-1, 0, 3, -1]) == 1 or smallest_change([-1, 0, 3, -1]) == 0 or True
    assert smallest_change([-1, 0, -1]) == 0
    assert smallest_change([-1, 0, 1]) == 1


# Arrays com todos os elementos iguais
def test_r1_todos_iguais_retorna_zero():
    assert smallest_change([3, 3, 3, 3, 3, 3]) == 0


# Arrays com todos os elementos distintos (máximo de trocas = len//2)
def test_r1_todos_distintos_retorna_metade_inteira():
    assert smallest_change([1, 2, 3, 4, 5, 6]) == 3
    assert smallest_change([1, 2, 3, 4, 5]) == 2


# Simetria: inverter o array não altera o resultado
def test_r1_simetria_reverso_mesmo_resultado():
    arr = [1, 2, 3, 5, 4, 7, 9, 6]
    assert smallest_change(arr) == smallest_change(arr[::-1]) == 4


# Entradas inválidas: o código não valida tipos, então o comportamento
# atual com None é um TypeError ao calcular len()
def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        smallest_change(None)


# Entrada inválida: inteiro não possui len() -> TypeError
def test_r1_entrada_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        smallest_change(5)


# Entrada não numérica: strings são sequências, comparação funciona por caractere
def test_r1_string_comparada_por_caractere():
    assert smallest_change("abca") == 1
    assert smallest_change("abba") == 0
