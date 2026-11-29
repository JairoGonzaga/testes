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
# R1 - Caminho "YES" (even >= odd)
# ---------------------------------------------------------------------------

def test_r1_lst1_ja_todo_par_lst2_vazia_de_pares_yes():
    # odd=0, even=0 -> 0 >= 0 -> YES
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"


def test_r1_lst1_todo_par_lst2_todo_impar_yes():
    # odd=0, even=0 -> YES
    assert exchange([2, 4], [7, 9]) == "YES"


def test_r1_lst1_um_impar_lst2_um_par_yes():
    # odd=1, even=1 -> 1 >= 1 -> YES (limite de igualdade)
    assert exchange([1], [2]) == "YES"


def test_r1_igualdade_odd_igual_even_yes():
    # odd=2, even=2 -> YES (limite de igualdade com mais elementos)
    assert exchange([1, 3, 2], [4, 6, 5]) == "YES"


def test_r1_even_maior_que_odd_yes():
    # odd=1, even=3 -> YES
    assert exchange([1, 2], [4, 6, 8]) == "YES"


def test_r1_lst2_com_mais_pares_que_impares_necessarios_yes():
    # odd=3, even=4 -> YES
    assert exchange([1, 3, 5], [2, 4, 6, 8]) == "YES"


# ---------------------------------------------------------------------------
# R1 - Caminho "NO" (even < odd)
# ---------------------------------------------------------------------------

def test_r1_um_impar_lst1_lst2_sem_pares_no():
    # odd=1, even=0 -> 0 >= 1 falso -> NO (limite inferior)
    assert exchange([1], [1]) == "NO"


def test_r1_impar_lst1_lst2_todo_impar_no():
    # odd=1, even=0 -> NO
    assert exchange([1, 2], [3, 5]) == "NO"


def test_r1_varios_impares_lst1_poucos_pares_lst2_no():
    # odd=3, even=1 -> NO
    assert exchange([1, 3, 5], [2, 7, 9]) == "NO"


def test_r1_lst1_todo_impar_lst2_todo_impar_no():
    # odd=3, even=0 -> NO
    assert exchange([1, 3, 5], [7, 9, 11]) == "NO"


def test_r1_diferenca_de_um_no():
    # odd=3, even=2 -> 2 >= 3 falso -> NO (limite: falta exatamente 1)
    assert exchange([1, 3, 5], [2, 4, 7]) == "NO"


# ---------------------------------------------------------------------------
# R1 - Laço em lst1: contagem de ímpares (i % 2 == 1)
# ---------------------------------------------------------------------------

def test_r1_lst1_contagem_impares_com_negativos_yes():
    # Python: -3 % 2 == 1, logo -3 conta como ímpar. odd=2, even=2 -> YES
    assert exchange([-3, -1, 2], [4, 6, 1]) == "YES"


def test_r1_lst1_negativo_par_nao_conta_como_impar_yes():
    # -2 % 2 == 0 -> par, não entra em odd. odd=0, even=0 -> YES
    assert exchange([-2, -4], [1, 3]) == "YES"


def test_r1_lst1_zero_nao_conta_como_impar():
    # 0 % 2 == 0 -> par. odd=0, even=0 -> YES
    assert exchange([0], [1]) == "YES"


def test_r1_lst1_um_elemento_impar_no_limite():
    # odd=1; lst2 sem pares -> NO
    assert exchange([7], [3, 5, 9]) == "NO"


# ---------------------------------------------------------------------------
# R1 - Laço em lst2: contagem de pares (i % 2 == 0)
# ---------------------------------------------------------------------------

def test_r1_lst2_zero_conta_como_par():
    # 0 % 2 == 0 -> par. odd=1, even=1 -> YES
    assert exchange([1], [0]) == "YES"


def test_r1_lst2_negativo_par_conta_como_par():
    # -4 % 2 == 0 -> par. odd=1, even=1 -> YES
    assert exchange([1], [-4]) == "YES"


def test_r1_lst2_negativo_impar_nao_conta_como_par():
    # -3 % 2 == 1 -> não é par. odd=1, even=0 -> NO
    assert exchange([1], [-3]) == "NO"


def test_r1_lst2_so_com_impares_nao_conta_nenhum_par():
    # even=0, odd=2 -> NO
    assert exchange([1, 3], [5, 7, 9]) == "NO"


# ---------------------------------------------------------------------------
# R1 - Listas de tamanhos diferentes e casos extremos
# ---------------------------------------------------------------------------

def test_r1_lst1_maior_que_lst2_yes():
    # odd=1, even=2 -> YES
    assert exchange([1, 2, 4, 6, 8][:2], [2, 4]) == "YES"


def test_r1_lst1_unico_par_lst2_unico_impar_yes():
    # odd=0, even=0 -> YES
    assert exchange([2], [1]) == "YES"


def test_r1_listas_grandes_yes():
    lst1 = [1] * 50 + [2] * 50
    lst2 = [2] * 50 + [1] * 50
    # odd=50, even=50 -> YES
    assert exchange(lst1, lst2) == "YES"


def test_r1_listas_grandes_no():
    lst1 = [1] * 50 + [2] * 50
    lst2 = [1] * 50 + [2] * 49
    # odd=50, even=49 -> NO
    assert exchange(lst1, lst2) == "NO"


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / tipos não numéricos (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_lst1_vazia_levanta_nada_retorna_yes():
    # Sem elementos: odd=0; lst2 com par -> even>=0 -> YES
    assert exchange([], [2]) == "YES"


def test_r1_lst2_vazia_com_impar_em_lst1_no():
    # odd=1, even=0 -> NO
    assert exchange([1], []) == "NO"


def test_r1_ambas_vazias_yes():
    # odd=0, even=0 -> YES
    assert exchange([], []) == "YES"


def test_r1_float_par_nao_conta_como_par_em_lst2():
    # 2.0 % 2 == 0.0 == 0 -> conta como par. odd=1, even=1 -> YES
    assert exchange([1], [2.0]) == "YES"


def test_r1_float_impar_em_lst1_conta_como_impar():
    # 1.0 % 2 == 1.0 == 1 -> conta como ímpar. odd=1, even=0 -> NO
    assert exchange([1.0], [3]) == "NO"


def test_r1_float_nao_inteiro_em_lst1_nao_conta_como_impar():
    # 1.5 % 2 == 1.5, não é == 1 -> não conta. odd=0, even=0 -> YES
    assert exchange([1.5], [3]) == "YES"


def test_r1_none_em_lst1_levanta_type_error():
    with pytest.raises(TypeError):
        exchange([None], [2])


def test_r1_string_em_lst2_levanta_type_error():
    with pytest.raises(TypeError):
        exchange([1], ["2"])


def test_r1_lst1_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        exchange(5, [2])
