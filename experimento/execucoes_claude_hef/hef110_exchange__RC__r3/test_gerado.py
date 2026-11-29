import pytest
from alvo import exchange


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_yes():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"


def test_r1_docstring_exemplo_no():
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"


# ---------------------------------------------------------------------------
# R1 - Caminho: if i%2 == 1 (contagem de ímpares em lst1)
# ---------------------------------------------------------------------------

def test_r1_lst1_sem_impares_contagem_zero():
    # odd = 0, nenhum ímpar em lst1
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"


def test_r1_lst1_um_impar_mais_um_par_em_lst2():
    # odd = 1, even = 1 -> even >= odd
    assert exchange([1], [2]) == "YES"


def test_r1_lst1_um_impar_sem_par_em_lst2():
    # odd = 1, even = 0 -> NO
    assert exchange([1], [1]) == "NO"


def test_r1_lst1_todos_impares():
    # odd = 3, even = 0 em lst2 -> NO
    assert exchange([1, 3, 5], [7, 9, 11]) == "NO"


def test_r1_lst1_negativos_impares_sao_contados():
    # -1 % 2 == 1 em Python -> conta como ímpar
    assert exchange([-1, -3], [2, 4]) == "YES"
    assert exchange([-1, -3], [1, 3]) == "NO"


def test_r1_lst1_zero_eh_par_nao_contado():
    assert exchange([0, 0, 0], [1]) == "YES"


# ---------------------------------------------------------------------------
# R1 - Caminho: if i%2 == 0 (contagem de pares em lst2)
# ---------------------------------------------------------------------------

def test_r1_lst2_sem_pares_contagem_zero():
    # even = 0; lst1 com ímpar -> NO
    assert exchange([1, 2], [1, 3, 5]) == "NO"


def test_r1_lst2_zero_eh_par_contado():
    # even = 1 com lst2 = [0]; odd = 1 -> YES
    assert exchange([1], [0]) == "YES"


def test_r1_lst2_negativos_pares_sao_contados():
    # -2 % 2 == 0 -> conta como par
    assert exchange([1, 3], [-2, -4]) == "YES"


def test_r1_lst2_pares_maior_que_impares_em_lst1():
    assert exchange([1, 3], [2, 4, 6]) == "YES"


# ---------------------------------------------------------------------------
# R1 - Fronteira de comparação: even >= odd (retorno "YES")
# ---------------------------------------------------------------------------

def test_r1_fronteira_even_igual_odd_retorna_yes():
    # odd = 2, even = 2 -> igualdade retorna YES
    assert exchange([1, 3], [2, 4]) == "YES"


def test_r1_fronteira_even_uma_unidade_abaixo_de_odd_retorna_no():
    # odd = 2, even = 1 -> NO
    assert exchange([1, 3], [2, 5]) == "NO"


def test_r1_fronteira_even_uma_unidade_acima_de_odd_retorna_yes():
    # odd = 2, even = 3 -> YES
    assert exchange([1, 3], [2, 4, 6]) == "YES"


def test_r1_fronteira_odd_zero_even_zero_retorna_yes():
    # odd = 0, even = 0 -> 0 >= 0 -> YES
    assert exchange([2], [1]) == "YES"


# ---------------------------------------------------------------------------
# R1 - Tipos e valores atípicos (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_lst1_com_um_elemento_par_sem_pares_em_lst2():
    # odd = 0, even = 0 -> YES
    assert exchange([2], [1]) == "YES"


def test_r1_listas_com_elemento_unico_repetido():
    assert exchange([5, 5, 5], [2, 2, 2, 2]) == "YES"
    assert exchange([5, 5, 5], [2, 2]) == "NO"


def test_r1_elementos_grandes():
    assert exchange([10**9 + 1], [10**9]) == "YES"
    assert exchange([10**9 + 1], [10**9 + 1]) == "NO"


def test_r1_floats_inteiros_tratados_pelo_modulo():
    # 3.0 % 2 == 1.0 -> ímpar; 4.0 % 2 == 0.0 -> par
    assert exchange([3.0], [4.0]) == "YES"
    assert exchange([3.0], [5.0]) == "NO"


def test_r1_floats_nao_inteiros_nao_sao_contados_como_impar_nem_par():
    # 2.5 % 2 == 0.5 (nem 0 nem 1) -> não conta em nenhum lado
    assert exchange([2.5], [2.5]) == "YES"


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: propagação de exceção)
# ---------------------------------------------------------------------------

def test_r1_entrada_invalida_lst1_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        exchange(None, [1, 2])


def test_r1_entrada_invalida_lst2_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        exchange([1, 2], None)


def test_r1_elemento_nao_numerico_em_lst1_levanta_typeerror():
    with pytest.raises(TypeError):
        exchange(["a"], [2])


def test_r1_elemento_nao_numerico_em_lst2_levanta_typeerror():
    with pytest.raises(TypeError):
        exchange([1], ["b"])


def test_r1_listas_vazias_retornam_yes_pelo_comportamento_atual():
    # Docstring diz que não são vazias; o código atual retorna YES (0 >= 0)
    assert exchange([], []) == "YES"
    assert exchange([], [1]) == "YES"
    assert exchange([1], []) == "NO"
