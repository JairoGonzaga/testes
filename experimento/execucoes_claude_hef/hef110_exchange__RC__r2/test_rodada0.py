import pytest
from alvo import exchange


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_listas_iguais_retorna_yes():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"


def test_r1_docstring_exemplo_retorna_no():
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"


# ---------------------------------------------------------------------------
# R1 — Caminho: if even >= odd -> "YES"  (lado da igualdade e acima)
# ---------------------------------------------------------------------------

def test_r1_even_maior_que_odd_retorna_yes():
    # odd em lst1 = 1, even em lst2 = 2
    assert exchange([1, 2], [2, 4]) == "YES"


def test_r1_even_igual_a_odd_retorna_yes_limite():
    # odd em lst1 = 1, even em lst2 = 1 -> igualdade (limite) deve retornar YES
    assert exchange([1], [2]) == "YES"


def test_r1_even_igual_a_odd_maior_quantidade_retorna_yes():
    # odd = 2, even = 2
    assert exchange([1, 3], [2, 4]) == "YES"


# ---------------------------------------------------------------------------
# R1 — Caminho: if even >= odd -> "NO" (lado abaixo do limite)
# ---------------------------------------------------------------------------

def test_r1_even_menor_que_odd_retorna_no_limite():
    # odd = 1, even = 0 -> logo abaixo da igualdade
    assert exchange([1], [1]) == "NO"


def test_r1_even_menor_que_odd_com_mais_impares_retorna_no():
    # odd = 3, even = 2
    assert exchange([1, 3, 5], [2, 4]) == "NO"


# ---------------------------------------------------------------------------
# R1 — Contagem de ímpares em lst1 (i % 2 == 1)
# ---------------------------------------------------------------------------

def test_r1_lst1_somente_pares_retorna_yes():
    # odd = 0; qualquer even >= 0 -> YES
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"


def test_r1_lst1_somente_impares_sem_pares_em_lst2_retorna_no():
    # odd = 3, even = 0
    assert exchange([1, 3, 5], [1, 3, 5]) == "NO"


def test_r1_lst1_somente_impares_com_pares_suficientes_em_lst2_retorna_yes():
    # odd = 3, even = 3
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"


def test_r1_negativos_impares_sao_contados_em_lst1():
    # Em Python, -3 % 2 == 1 -> ímpar negativo conta como ímpar em lst1
    # odd = 2 (-1, -3), even = 0 -> NO
    assert exchange([-1, -3], [1, 3]) == "NO"


def test_r1_negativos_pares_nao_sao_contados_como_impares_em_lst1():
    # -2 % 2 == 0 -> não é ímpar; odd = 0 -> YES
    assert exchange([-2, -4], [1, 3]) == "YES"


def test_r1_zero_em_lst1_nao_conta_como_impar():
    # 0 % 2 == 0 -> não é ímpar; odd = 0 -> YES
    assert exchange([0], [1]) == "YES"


# ---------------------------------------------------------------------------
# R1 — Contagem de pares em lst2 (i % 2 == 0)
# ---------------------------------------------------------------------------

def test_r1_zero_em_lst2_conta_como_par():
    # odd = 1 (lst1 = [1]); even = 1 (0 em lst2) -> igualdade -> YES
    assert exchange([1], [0]) == "YES"


def test_r1_negativos_pares_sao_contados_em_lst2():
    # odd = 1, even = 1 (-2) -> YES
    assert exchange([1], [-2]) == "YES"


def test_r1_negativos_impares_nao_contam_como_pares_em_lst2():
    # odd = 1, even = 0 (-1 é ímpar) -> NO
    assert exchange([1], [-1]) == "NO"


def test_r1_impares_em_lst2_nao_contam_como_pares():
    # odd = 1, even = 0 -> NO
    assert exchange([1], [3, 5, 7]) == "NO"


def test_r1_lst2_contem_mais_pares_que_impares_em_lst1_retorna_yes():
    # odd = 1, even = 3
    assert exchange([1], [2, 4, 6]) == "YES"


# ---------------------------------------------------------------------------
# R1 — Assimetria: lst1 só conta ímpares, lst2 só conta pares
# ---------------------------------------------------------------------------

def test_r1_pares_em_lst1_nao_compensam_impares():
    # odd = 2 (1, 3), even em lst2 = 1 -> NO
    assert exchange([1, 2, 3, 4, 6, 8], [2]) == "NO"


def test_r1_impares_em_lst2_nao_compensam_impares_em_lst1():
    # odd = 2, even = 0 -> NO
    assert exchange([1, 3], [1, 3, 5, 7]) == "NO"


# ---------------------------------------------------------------------------
# R1 — Listas de tamanhos diferentes
# ---------------------------------------------------------------------------

def test_r1_lst1_maior_que_lst2_com_pares_suficientes():
    # odd = 2, even = 2
    assert exchange([1, 3, 2, 4, 6], [2, 4]) == "YES"


def test_r1_lst2_maior_que_lst1_com_poucos_impares_em_lst1():
    # odd = 1, even = 4
    assert exchange([1], [2, 4, 6, 8]) == "YES"


# ---------------------------------------------------------------------------
# R1 — Valores de ponto flutuante (comportamento atual de `%`)
# ---------------------------------------------------------------------------

def test_r1_float_inteiro_em_lst1_e_tratado_por_modulo():
    # 3.0 % 2 == 1.0 == 1 -> conta como ímpar; odd = 1, even = 0 -> NO
    assert exchange([3.0], [1]) == "NO"


def test_r1_float_par_em_lst2_e_contado():
    # 4.0 % 2 == 0.0 == 0 -> conta como par; odd = 1, even = 1 -> YES
    assert exchange([1], [4.0]) == "YES"


def test_r1_float_nao_inteiro_em_lst1_nao_e_impar():
    # 3.5 % 2 == 1.5 != 1 -> não conta; odd = 0 -> YES
    assert exchange([3.5], [1]) == "YES"


def test_r1_float_nao_inteiro_em_lst2_nao_e_par():
    # 2.5 % 2 == 0.5 != 0 -> não conta como par; odd = 1, even = 0 -> NO
    assert exchange([1], [2.5]) == "NO"


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / tipos não numéricos
# ---------------------------------------------------------------------------

def test_r1_string_em_lst1_levanta_type_error():
    # "a" % 2 -> TypeError no módulo de strings do Python
    with pytest.raises(TypeError):
        exchange(["a"], [2])


def test_r1_string_em_lst2_levanta_type_error():
    with pytest.raises(TypeError):
        exchange([1], ["a"])


def test_r1_none_em_lst1_levanta_type_error():
    with pytest.raises(TypeError):
        exchange([None], [2])


def test_r1_lst1_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        exchange(5, [2])


def test_r1_lst2_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        exchange([1], 5)


# ---------------------------------------------------------------------------
# R1 — Retorno é sempre string "YES" ou "NO"
# ---------------------------------------------------------------------------

def test_r1_retorno_e_string_yes_exata():
    resultado = exchange([2], [2])
    assert isinstance(resultado, str)
    assert resultado == "YES"


def test_r1_retorno_e_string_no_exata():
    resultado = exchange([1], [1])
    assert isinstance(resultado, str)
    assert resultado == "NO"


# ---------------------------------------------------------------------------
# R1 — Listas vazias (fora da premissa, mas comportamento atual fixado)
# ---------------------------------------------------------------------------

def test_r1_ambas_vazias_retorna_yes():
    # odd = 0, even = 0 -> YES
    assert exchange([], []) == "YES"


def test_r1_lst1_vazia_retorna_yes():
    assert exchange([], [1, 3, 5]) == "YES"


def test_r1_lst2_vazia_com_impar_em_lst1_retorna_no():
    assert exchange([1], []) == "NO"


def test_r1_lst2_vazia_sem_impar_em_lst1_retorna_yes():
    assert exchange([2, 4], []) == "YES"
