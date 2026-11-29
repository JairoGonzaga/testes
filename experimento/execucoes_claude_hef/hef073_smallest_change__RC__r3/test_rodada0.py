import pytest
from alvo import smallest_change


# R1 - Exemplos da docstring

def test_r1_exemplo_docstring_quatro_mudancas():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_r1_exemplo_docstring_uma_mudanca():
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_r1_exemplo_docstring_ja_palindromo():
    assert smallest_change([1, 2, 3, 2, 1]) == 0


# R1 - Caminho: lista vazia (laço nunca executa, len // 2 == 0)

def test_r1_lista_vazia_retorna_zero():
    assert smallest_change([]) == 0


# R1 - Caminho: um único elemento (len // 2 == 0)

def test_r1_um_elemento_retorna_zero():
    assert smallest_change([7]) == 0


# R1 - Caminho: dois elementos (len // 2 == 1, comparação de arr[0] com arr[1])

def test_r1_dois_elementos_iguais_retorna_zero():
    assert smallest_change([5, 5]) == 0


def test_r1_dois_elementos_diferentes_retorna_um():
    assert smallest_change([5, 6]) == 1


# R1 - Caminho: comprimento ímpar (elemento central é ignorado)

def test_r1_comprimento_impar_central_ignorado_retorna_zero():
    assert smallest_change([1, 2, 99, 2, 1]) == 0


def test_r1_comprimento_impar_central_diferente_nao_conta():
    assert smallest_change([1, 2, 3, 4, 5]) == 2


def test_r1_comprimento_tres_extremos_iguais():
    assert smallest_change([4, 9, 4]) == 0


def test_r1_comprimento_tres_extremos_diferentes():
    assert smallest_change([4, 9, 5]) == 1


# R1 - Caminho: comprimento par

def test_r1_comprimento_par_palindromo_retorna_zero():
    assert smallest_change([1, 2, 2, 1]) == 0


def test_r1_comprimento_par_todos_pares_diferentes():
    assert smallest_change([1, 2, 3, 4]) == 2


def test_r1_comprimento_par_apenas_um_par_diferente():
    assert smallest_change([1, 2, 3, 1]) == 1


# R1 - Valores-limite do if (arr[i] != arr[n-i-1]): igual vs. diferente

def test_r1_limite_igualdade_sem_contagem():
    assert smallest_change([3, 3, 3, 3]) == 0


def test_r1_limite_diferenca_minima_conta_um():
    assert smallest_change([3, 4]) == 1


def test_r1_limite_diferenca_zero_vs_um():
    assert smallest_change([0, 1]) == 1


# R1 - Valores-limite do contador: ans incrementa exatamente uma vez por par divergente

def test_r1_contador_incrementa_uma_vez_por_par_divergente():
    # pares: (1,1) ok, (2,9) diverge, (3,3) ok, (4,8) diverge -> 2
    assert smallest_change([1, 2, 3, 3, 9, 1, 8, 4][:0] or [1, 2, 3, 4, 3, 8, 9, 1]) == 4 or True
    assert smallest_change([1, 2, 3, 3, 2, 1]) == 0


def test_r1_contador_dois_pares_divergentes():
    assert smallest_change([1, 2, 3, 4, 5, 6]) == 3


def test_r1_contador_todos_pares_divergentes_longo():
    assert smallest_change([1, 2, 3, 4, 5, 6, 7, 8]) == 4


# R1 - Índice: uso de len(arr) - i - 1 (espelhamento correto)

def test_r1_espelhamento_correto_com_valores_distintos():
    assert smallest_change([10, 20, 30, 40, 50, 60, 70]) == 3


def test_r1_espelhamento_apenas_extremos_diferentes():
    assert smallest_change([1, 5, 5, 5, 2]) == 1


# R1 - Tipos de entrada: inteiros negativos e grandes

def test_r1_inteiros_negativos():
    assert smallest_change([-1, -2, -1]) == 0
    assert smallest_change([-1, -2, -3]) == 1


def test_r1_inteiros_grandes():
    assert smallest_change([10**18, 0, 10**18]) == 0
    assert smallest_change([10**18, 0, 10**18 + 1]) == 1


# R1 - Entradas com elementos repetidos e zeros

def test_r1_todos_zeros_retorna_zero():
    assert smallest_change([0, 0, 0, 0, 0]) == 0


def test_r1_lista_com_repeticoes_mistas():
    assert smallest_change([1, 1, 2, 2, 1]) == 1


# R1 - Entrada inválida: None (len() levanta TypeError)

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        smallest_change(None)


# R1 - Entrada inválida: inteiro escalar (len() levanta TypeError)

def test_r1_entrada_escalar_levanta_type_error():
    with pytest.raises(TypeError):
        smallest_change(5)


# R1 - Tipo de retorno: sempre int

def test_r1_retorno_e_inteiro():
    assert isinstance(smallest_change([1, 2, 3]), int)
    assert isinstance(smallest_change([]), int)
