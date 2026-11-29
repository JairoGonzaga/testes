import pytest
from alvo import smallest_change


# R1 - Exemplos da docstring

def test_r1_exemplo_docstring_quatro_mudancas():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_r1_exemplo_docstring_uma_mudanca():
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_r1_exemplo_docstring_ja_palindromo():
    assert smallest_change([1, 2, 3, 2, 1]) == 0


# R1 - Caminho: laço nao executa (len // 2 == 0)

def test_r1_lista_vazia_retorna_zero():
    assert smallest_change([]) == 0


def test_r1_um_elemento_retorna_zero():
    assert smallest_change([5]) == 0


# R1 - Valores-limite de tamanho (pares e impares)

def test_r1_dois_elementos_iguais_retorna_zero():
    assert smallest_change([7, 7]) == 0


def test_r1_dois_elementos_diferentes_retorna_um():
    assert smallest_change([1, 2]) == 1


def test_r1_tres_elementos_palindromo_retorna_zero():
    assert smallest_change([1, 2, 1]) == 0


def test_r1_tres_elementos_nao_palindromo_retorna_um():
    assert smallest_change([1, 2, 3]) == 1


def test_r1_quatro_elementos_duas_diferencas():
    assert smallest_change([1, 2, 3, 4]) == 2


def test_r1_quatro_elementos_uma_diferenca():
    assert smallest_change([1, 2, 2, 3]) == 1


def test_r1_quatro_elementos_palindromo_retorna_zero():
    assert smallest_change([1, 2, 2, 1]) == 0


# R1 - Ramo do if: comparacao de pares arr[i] != arr[n-i-1]

def test_r1_todos_iguais_retorna_zero():
    assert smallest_change([4, 4, 4, 4, 4]) == 0


def test_r1_todos_diferentes_impar_retorna_metade():
    assert smallest_change([1, 2, 3, 4, 5, 6, 7]) == 3


def test_r1_todos_diferentes_par_retorna_metade():
    assert smallest_change([1, 2, 3, 4, 5, 6]) == 3


def test_r1_apenas_elemento_central_diferente_nao_conta():
    assert smallest_change([1, 2, 9, 2, 1]) == 0


def test_r1_apenas_primeiro_par_diferente():
    assert smallest_change([1, 2, 3, 2, 2]) == 1


def test_r1_apenas_ultimo_par_diferente():
    assert smallest_change([1, 2, 3, 4, 1]) == 1


def test_r1_diferenca_no_meio_de_array_longo():
    assert smallest_change([1, 2, 3, 4, 5, 9, 7, 8, 9]) == 1


# R1 - Entradas com negativos, zeros e repeticoes

def test_r1_valores_negativos_palindromo():
    assert smallest_change([-1, -2, -1]) == 0


def test_r1_valores_negativos_nao_palindromo():
    assert smallest_change([-1, -2, -3]) == 1


def test_r1_zeros_e_negativos_misturados():
    assert smallest_change([0, -5, 3, 0]) == 2


def test_r1_inteiros_grandes():
    assert smallest_change([10**9, 1, 10**9]) == 0


def test_r1_diferenca_apenas_por_valor_inteiro_distinto():
    assert smallest_change([1000, 1001]) == 1


# R1 - Simetria: a funcao compara pares simetricos, logo a ordem da mudanca
# nao altera o resultado quando o array invertido e considerado

def test_r1_array_invertido_mesmo_resultado():
    arr = [1, 2, 3, 5, 4, 7, 9, 6]
    assert smallest_change(arr) == smallest_change(arr[::-1]) == 4


def test_r1_resultado_nao_depende_de_palindromo_invertido():
    assert smallest_change([3, 1, 2, 3]) == smallest_change([3, 2, 1, 3]) == 1


# R1 - Nao muta a entrada

def test_r1_nao_altera_lista_de_entrada():
    arr = [1, 2, 3, 4, 3, 2, 2]
    copia = list(arr)
    smallest_change(arr)
    assert arr == copia


# R1 - Entradas invalidas (comportamento atual: sem validacao de tipo)

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        smallest_change(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        smallest_change(5)


def test_r1_string_com_caracteres_comparados():
    # strings sao sequencias: a funcao funciona sobre caracteres
    assert smallest_change("abcba") == 0
    assert smallest_change("abca") == 1


def test_r1_tupla_funciona_como_sequencia():
    assert smallest_change((1, 2, 3, 2, 1)) == 0
    assert smallest_change((1, 2, 3)) == 1
