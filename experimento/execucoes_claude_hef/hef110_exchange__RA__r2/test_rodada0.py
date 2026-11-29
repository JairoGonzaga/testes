import pytest
from alvo import exchange


# ---------------------------------------------------------------------------
# R1 — Retorna "YES" se for possível trocar elementos entre lst1 e lst2 de
#      modo que todos os elementos de lst1 sejam pares; caso contrário "NO".
#      A implementação conta ímpares em lst1 e pares em lst2 e compara:
#      YES se even >= odd, NO caso contrário.
# ---------------------------------------------------------------------------


# Exemplos da docstring
def test_r1_exemplo_docstring_yes():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"


def test_r1_exemplo_docstring_no():
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"


# Caminho: even >= odd (retorna "YES" pelo primeiro return)
def test_r1_even_maior_que_odd_retorna_yes():
    # lst1 tem 1 ímpar; lst2 tem 2 pares -> even(2) >= odd(1)
    assert exchange([1, 2], [2, 4]) == "YES"


# Caminho: even < odd (retorna "NO")
def test_r1_even_menor_que_odd_retorna_no():
    # lst1 tem 2 ímpares; lst2 tem 1 par -> even(1) < odd(2)
    assert exchange([1, 3], [2, 5]) == "NO"


# Valor-limite: even == odd (fronteira do >=, deve ser "YES")
def test_r1_even_igual_odd_retorna_yes():
    assert exchange([1, 3], [2, 4]) == "YES"


def test_r1_even_igual_odd_um_elemento_cada_retorna_yes():
    assert exchange([1], [2]) == "YES"


# Valor-limite: even = odd - 1 (logo abaixo da fronteira, deve ser "NO")
def test_r1_even_uma_unidade_abaixo_de_odd_retorna_no():
    assert exchange([1], [3]) == "NO"


def test_r1_even_uma_unidade_abaixo_de_odd_multiplos_retorna_no():
    assert exchange([1, 3, 5], [2, 4]) == "NO"


# Valor-limite: even = odd + 1 (logo acima da fronteira, deve ser "YES")
def test_r1_even_uma_unidade_acima_de_odd_retorna_yes():
    assert exchange([1], [2, 4]) == "YES"


# Caso sem ímpares em lst1 (odd = 0): sempre "YES" pois even >= 0
def test_r1_lst1_todos_pares_retorna_yes():
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"


def test_r1_lst1_todos_pares_lst2_vazia_retorna_yes():
    # lst2 não deve ser vazia pela especificação, mas o código aceita
    assert exchange([2, 4], []) == "YES"


# Caso sem pares em lst2 (even = 0): "YES" somente se odd == 0
def test_r1_lst2_sem_pares_com_odd_positivo_retorna_no():
    assert exchange([1], [1, 3]) == "NO"


def test_r1_lst2_sem_pares_e_lst1_sem_impares_retorna_yes():
    assert exchange([2], [1, 3]) == "YES"


# Entradas com zero (0 é par)
def test_r1_zero_conta_como_par_em_lst2():
    assert exchange([1], [0]) == "YES"


def test_r1_zero_em_lst1_nao_conta_como_impar():
    assert exchange([0, 2], [1]) == "YES"


# Números negativos: i % 2 == 1 é falso para ímpares negativos em Python
# (-3 % 2 == 1 é True, pois Python usa resto não-negativo) — fixamos o
# comportamento atual.
def test_r1_negativo_impar_em_lst1_e_contado_como_impar():
    # -1 % 2 == 1 em Python -> odd = 1; lst2 [2] -> even = 1 -> YES
    assert exchange([-1], [2]) == "YES"
    # -1 % 2 == 1 -> odd = 1; lst2 [1] -> even = 0 -> NO
    assert exchange([-1], [1]) == "NO"


def test_r1_negativo_par_em_lst2_e_contado_como_par():
    # -2 % 2 == 0 -> even = 1; lst1 [1] -> odd = 1 -> YES
    assert exchange([1], [-2]) == "YES"


# Listas com elementos repetidos
def test_r1_elementos_repetidos_contados_individualmente():
    # odd = 3 (1,1,1); even = 2 (2,2) -> 2 < 3 -> NO
    assert exchange([1, 1, 1], [2, 2]) == "NO"


def test_r1_elementos_repetidos_igualdade_retorna_yes():
    # odd = 2; even = 2 -> YES
    assert exchange([1, 1], [2, 2]) == "YES"


# Tamanhos diferentes entre as listas
def test_r1_lst1_maior_que_lst2_com_mais_pares_retorna_yes():
    assert exchange([1, 3, 2, 4, 6], [8]) == "NO"  # odd=2, even=1
    assert exchange([1, 2, 4, 6], [8, 10]) == "YES"  # odd=1, even=2


def test_r1_lst2_muito_maior_que_lst1_retorna_yes():
    assert exchange([1], [2, 4, 6, 8, 10]) == "YES"


# Valores grandes
def test_r1_valores_grandes_pares_e_impares():
    assert exchange([10**6 + 1], [10**6]) == "YES"
    assert exchange([10**6 + 1], [10**6 + 3]) == "NO"


# Ambas as listas com apenas um elemento cada
@pytest.mark.parametrize(
    "lst1, lst2, esperado",
    [
        ([1], [1], "NO"),
        ([1], [2], "YES"),
        ([2], [1], "YES"),
        ([2], [2], "YES"),
    ],
)
def test_r1_listas_unitarias_parametrizado(lst1, lst2, esperado):
    assert exchange(lst1, lst2) == esperado


# Retorno é sempre string exata "YES" ou "NO"
def test_r1_tipo_de_retorno_e_str_yes():
    resultado = exchange([2], [2])
    assert isinstance(resultado, str)
    assert resultado == "YES"


def test_r1_tipo_de_retorno_e_str_no():
    resultado = exchange([1], [1])
    assert isinstance(resultado, str)
    assert resultado == "NO"


# Ordem dos elementos não altera o resultado
def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert exchange([3, 1, 2], [4, 6, 5]) == exchange([1, 2, 3], [5, 4, 6])
    assert exchange([1, 3, 5], [2]) == exchange([5, 3, 1], [2])


# Entrada com floats: i % 2 == 1 é falso para 1.0? (1.0 % 2 == 1.0, não 1)
def test_r1_float_nao_e_contado_como_impar_por_comparacao_inteira():
    # 1.0 % 2 == 1.0 e 1.0 == 1 é True -> conta como ímpar
    assert exchange([1.0], [2]) == "YES"
    # 2.0 % 2 == 0.0 e 0.0 == 0 é True -> conta como par
    assert exchange([1], [2.0]) == "YES"


# Entrada inválida: tipo não numérico em lst1 gera TypeError
def test_r1_entrada_invalida_string_em_lst1_levanta_typeerror():
    with pytest.raises(TypeError):
        exchange(["a"], [2])


# Entrada inválida: tipo não numérico em lst2 gera TypeError
def test_r1_entrada_invalida_string_em_lst2_levanta_typeerror():
    with pytest.raises(TypeError):
        exchange([1], ["b"])


# Entrada inválida: None em alguma das listas gera TypeError
def test_r1_entrada_invalida_none_em_lst1_levanta_typeerror():
    with pytest.raises(TypeError):
        exchange([None], [2])


# Entrada inválida: lst1 não iterável gera TypeError
def test_r1_entrada_invalida_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        exchange(5, [2])


# Listas vazias (fora da especificação, mas o código as aceita)
def test_r1_ambas_listas_vazias_retorna_yes():
    assert exchange([], []) == "YES"


def test_r1_lst1_vazia_retorna_yes():
    assert exchange([], [1, 3]) == "YES"


def test_r1_lst2_vazia_com_impar_em_lst1_retorna_no():
    assert exchange([1], []) == "NO"
