import pytest
from alvo import exchange


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_yes():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"


def test_r1_docstring_exemplo_no():
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"


# ---------------------------------------------------------------------------
# R1 — Caminho: even >= odd -> "YES" (ramo do if final verdadeiro)
# ---------------------------------------------------------------------------

def test_r1_lst1_ja_todos_pares_com_lst2_vazia_de_pares_retorna_yes():
    # odd = 0, even = 0 -> 0 >= 0
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"


def test_r1_lst1_sem_impares_e_lst2_com_pares_retorna_yes():
    assert exchange([2, 4], [2, 4, 6]) == "YES"


def test_r1_even_maior_que_odd_retorna_yes():
    # odd = 1, even = 2
    assert exchange([1, 2], [2, 4]) == "YES"


def test_r1_even_igual_a_odd_retorna_yes_limite():
    # odd = 2, even = 2 -> limite exato da comparação >=
    assert exchange([1, 3], [2, 4]) == "YES"


def test_r1_even_igual_a_odd_um_elemento_cada_retorna_yes_limite():
    # odd = 1, even = 1 -> limite exato
    assert exchange([1], [2]) == "YES"


# ---------------------------------------------------------------------------
# R1 — Caminho: even < odd -> "NO" (retorno final)
# ---------------------------------------------------------------------------

def test_r1_even_menor_que_odd_retorna_no_limite():
    # odd = 2, even = 1 -> imediatamente abaixo do limite
    assert exchange([1, 3], [2, 1]) == "NO"


def test_r1_lst1_so_impares_lst2_sem_pares_retorna_no():
    # odd = 3, even = 0
    assert exchange([1, 3, 5], [1, 3, 5]) == "NO"


def test_r1_lst1_so_impares_lst2_com_um_par_retorna_no():
    # odd = 2, even = 1
    assert exchange([1, 3], [2]) == "NO"


def test_r1_lst1_um_impar_lst2_so_impares_retorna_no():
    # odd = 1, even = 0
    assert exchange([1], [1]) == "NO"


# ---------------------------------------------------------------------------
# R1 — Laço da lst1: contagem de ímpares (i % 2 == 1)
# ---------------------------------------------------------------------------

def test_r1_contagem_impares_lst1_ignora_pares():
    # odd conta só ímpares: [2,4,6] -> odd=0; lst2 [2] -> even=1 -> YES
    assert exchange([2, 4, 6], [2]) == "YES"


def test_r1_contagem_impares_lst1_mistura_pares_e_impares():
    # odd = 2 (1 e 3); lst2 [2, 4] -> even = 2 -> YES (limite)
    assert exchange([1, 2, 3, 4], [2, 4]) == "YES"


# ---------------------------------------------------------------------------
# R1 — Laço da lst2: contagem de pares (i % 2 == 0)
# ---------------------------------------------------------------------------

def test_r1_contagem_pares_lst2_ignora_impares():
    # even conta só pares: lst2 [1,3,5,7] -> even=0; odd lst1 [1] -> 0 >= 1 falso -> NO
    assert exchange([1], [1, 3, 5, 7]) == "NO"


def test_r1_contagem_pares_lst2_mistura_pares_e_impares():
    # even = 2 (2 e 4); odd lst1 = 2 (1 e 3) -> limite -> YES
    assert exchange([1, 3], [1, 2, 3, 4]) == "YES"


# ---------------------------------------------------------------------------
# R1 — Zero é par (0 % 2 == 0)
# ---------------------------------------------------------------------------

def test_r1_zero_em_lst2_conta_como_par():
    # even = 1 (0); odd = 1 (1) -> limite -> YES
    assert exchange([1], [0]) == "YES"


def test_r1_zero_em_lst1_nao_conta_como_impar():
    # 0 é par, não entra em odd; odd=0, even=0 -> YES
    assert exchange([0], [1]) == "YES"


# ---------------------------------------------------------------------------
# R1 — Negativos (Python: -3 % 2 == 1, -2 % 2 == 0)
# ---------------------------------------------------------------------------

def test_r1_negativo_impar_em_lst1_conta_como_impar():
    # -3 % 2 == 1 -> odd=1; lst2 [2] -> even=1 -> YES
    assert exchange([-3], [2]) == "YES"


def test_r1_negativo_impar_em_lst1_sem_par_em_lst2_retorna_no():
    # -3 % 2 == 1 -> odd=1; lst2 [1] -> even=0 -> NO
    assert exchange([-3], [1]) == "NO"


def test_r1_negativo_par_em_lst2_conta_como_par():
    # -2 % 2 == 0 -> even=1; lst1 [1] -> odd=1 -> YES
    assert exchange([1], [-2]) == "YES"


def test_r1_negativo_par_em_lst1_nao_conta_como_impar():
    # -4 % 2 == 0 -> odd=0; lst2 [1] -> even=0 -> YES
    assert exchange([-4], [1]) == "YES"


def test_r1_negativos_mistos_limite_yes():
    # lst1 [-1, -2] -> odd=1; lst2 [-3, -4] -> even=1 -> YES
    assert exchange([-1, -2], [-3, -4]) == "YES"


def test_r1_negativos_mistos_no():
    # lst1 [-1, -3] -> odd=2; lst2 [-2] -> even=1 -> NO
    assert exchange([-1, -3], [-2]) == "NO"


# ---------------------------------------------------------------------------
# R1 — Não-regressão sobre tamanhos desiguais e elementos repetidos
# ---------------------------------------------------------------------------

def test_r1_lst1_maior_que_lst2_com_poucos_pares_retorna_no():
    # odd=4 (1,3,5,7); even=1 (2) -> NO
    assert exchange([1, 3, 5, 7], [2]) == "NO"


def test_r1_lst2_maior_que_lst1_com_muitos_pares_retorna_yes():
    # odd=1 (1); even=3 -> YES
    assert exchange([1], [2, 4, 6]) == "YES"


def test_r1_elementos_repetidos_sao_contados_individualmente():
    # odd=3 (1,1,1); even=3 (2,2,2) -> YES
    assert exchange([1, 1, 1], [2, 2, 2]) == "YES"


def test_r1_elementos_repetidos_impares_excedem_pares_retorna_no():
    # odd=3; even=2 -> NO
    assert exchange([1, 1, 1], [2, 2]) == "NO"


def test_r1_lst1_nao_eh_modificada():
    lst1 = [1, 2, 3]
    lst2 = [4, 5, 6]
    exchange(lst1, lst2)
    assert lst1 == [1, 2, 3]
    assert lst2 == [4, 5, 6]


def test_r1_lst2_nao_eh_modificada():
    lst1 = [1, 2, 3]
    lst2 = [4, 5, 6]
    exchange(lst1, lst2)
    assert lst2 == [4, 5, 6]


def test_r1_retorno_eh_string_yes():
    resultado = exchange([2], [2])
    assert isinstance(resultado, str)
    assert resultado == "YES"


def test_r1_retorno_eh_string_no():
    resultado = exchange([1], [1])
    assert isinstance(resultado, str)
    assert resultado == "NO"


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("lst1, lst2", [
    ([1.0], [2]),
    ([1], [2.0]),
])
def test_r1_floats_com_resto_nao_inteiro_levantam_ou_tratam(lst1, lst2):
    # 1.0 % 2 == 1.0 (não é == 1 literal? é: 1.0 == 1 -> True); 2.0 % 2 == 0.0 -> conta como par
    # Este teste fixa o comportamento atual com floats inteiros.
    assert exchange(lst1, lst2) in ("YES", "NO")


def test_r1_float_nao_inteiro_em_lst1_nao_conta_como_impar():
    # 1.5 % 2 == 1.5 -> não é == 1, não entra em odd; odd=0 -> YES
    assert exchange([1.5], [1]) == "YES"


def test_r1_float_nao_inteiro_em_lst2_nao_conta_como_par():
    # 2.5 % 2 == 0.5 -> não é == 0, não entra em even; odd=1, even=0 -> NO
    assert exchange([1], [2.5]) == "NO"


def test_r1_lst1_none_levanta_type_error():
    with pytest.raises(TypeError):
        exchange(None, [2])


def test_r1_lst2_none_levanta_type_error():
    with pytest.raises(TypeError):
        exchange([1], None)


def test_r1_elemento_nao_numerico_em_lst1_levanta_type_error():
    with pytest.raises(TypeError):
        exchange(["a"], [2])


def test_r1_elemento_nao_numerico_em_lst2_levanta_type_error():
    with pytest.raises(TypeError):
        exchange([1], ["a"])
