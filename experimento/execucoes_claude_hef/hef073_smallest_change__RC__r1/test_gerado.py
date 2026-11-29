import pytest
from alvo import smallest_change


# R1 — Número mínimo de trocas para tornar o array palindrômico.
# Exemplos da docstring.

def test_r1_exemplo_docstring_quatro_trocas():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_r1_exemplo_docstring_uma_troca():
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_r1_exemplo_docstring_ja_palindromo():
    assert smallest_change([1, 2, 3, 2, 1]) == 0


# R1 — Caminho do if: elementos iguais não contam como troca (retorno sem incremento).

def test_r1_par_de_elementos_iguais_nao_conta():
    assert smallest_change([7, 7]) == 0


def test_r1_par_de_elementos_diferentes_conta_uma_troca():
    assert smallest_change([7, 8]) == 1


def test_r1_todos_elementos_iguais_retorna_zero():
    assert smallest_change([4, 4, 4, 4, 4]) == 0


# R1 — Valores-limite do laço: len(arr) // 2 (pares, ímpares, tamanhos mínimos).

def test_r1_lista_vazia_retorna_zero():
    assert smallest_change([]) == 0


def test_r1_um_elemento_retorna_zero():
    assert smallest_change([5]) == 0


def test_r1_dois_elementos_diferentes_retorna_um():
    assert smallest_change([1, 2]) == 1


def test_r1_tres_elementos_extremos_diferentes_retorna_um():
    # Elemento central é ignorado; só o par (0, 2) é comparado.
    assert smallest_change([1, 9, 2]) == 1


def test_r1_tres_elementos_extremos_iguais_retorna_zero():
    assert smallest_change([3, 9, 3]) == 0


def test_r1_quatro_elementos_todos_pares_diferentes():
    assert smallest_change([1, 2, 3, 4]) == 2


def test_r1_quatro_elementos_apenas_um_par_diferente():
    assert smallest_change([1, 2, 2, 1]) == 0


def test_r1_quatro_elementos_apenas_um_par_diferente_no_segundo_par():
    assert smallest_change([1, 2, 3, 1]) == 1


def test_r1_cinco_elementos_centro_nao_afeta_resultado():
    # Alterar apenas o elemento central não muda o resultado.
    assert smallest_change([1, 2, 99, 2, 1]) == 0
    assert smallest_change([1, 2, -50, 2, 1]) == 0


# R1 — Ordem das comparações: o código compara arr[i] com arr[len-i-1].

def test_r1_comparacao_simetrica_independe_da_direcao():
    assert smallest_change([1, 2, 3]) == smallest_change([3, 2, 1]) == 1


def test_r1_resultado_com_todas_posicoes_diferentes():
    assert smallest_change([1, 2, 3, 4, 5, 6]) == 3




# R1 — Inteiros: negativos, zero, grandes valores e mistura de sinais.

def test_r1_inteiros_negativos():
    assert smallest_change([-1, -2, -1]) == 0
    assert smallest_change([-1, -2, -3]) == 1


def test_r1_zero_como_elemento():
    assert smallest_change([0, 1, 0]) == 0
    assert smallest_change([0, 1, 2]) == 1


def test_r1_mistura_de_sinais():
    assert smallest_change([-3, 0, 3]) == 1
    assert smallest_change([-3, 5, 3, -3]) == 1


def test_r1_valores_grandes():
    assert smallest_change([10**12, 0, 10**12]) == 0
    assert smallest_change([10**12, 0, -10**12]) == 1


# R1 — Duplicatas e padrões repetidos.

def test_r1_todos_elementos_diferentes_par_inteiro():
    assert smallest_change([1, 2, 3, 4, 5, 6, 7, 8]) == 4


def test_r1_padrao_repetido_sem_palindromo():
    assert smallest_change([1, 2, 1, 2]) == 2


def test_r1_lista_longa_palindromo_perfeito():
    arr = list(range(50)) + list(reversed(range(50)))
    assert smallest_change(arr) == 0


def test_r1_lista_longa_uma_diferenca_no_meio_do_lado_esquerdo():
    arr = list(range(50)) + list(reversed(range(50)))
    arr[10] = -1
    assert smallest_change(arr) == 1


# R1 — Entradas inválidas: o código não valida tipos; verificamos o comportamento atual.

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        smallest_change(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        smallest_change(5)


def test_r1_string_compara_caracteres():
    # Strings são sequências; o código opera sobre caracteres.
    assert smallest_change("abcba") == 0
    assert smallest_change("abca") == 1
    assert smallest_change("") == 0


def test_r1_tupla_funciona_como_sequencia():
    assert smallest_change((1, 2, 1)) == 0
    assert smallest_change((1, 2, 3)) == 1


def test_r1_elementos_nao_comparaveis_levantam_erro_em_igualdade_nao_ocorre():
    # Igualdade (!=) não exige ordenação: objetos distintos são comparados sem erro.
    assert smallest_change([object(), object()]) == 1
    obj = object()
    assert smallest_change([obj, obj]) == 0
