import pytest
from alvo import exchange


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_listas_identicas_retorna_yes():
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == "YES"


def test_r1_docstring_exemplo_lst2_insuficiente_retorna_no():
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == "NO"


# ---------------------------------------------------------------------------
# R1 — Caminho: even >= odd -> "YES" (ramo do if, comparação >=)
# ---------------------------------------------------------------------------

def test_r1_even_maior_que_odd_retorna_yes():
    # odd em lst1 = 1, even em lst2 = 2
    assert exchange([1, 2], [2, 4]) == "YES"


def test_r1_even_igual_a_odd_retorna_yes_limite():
    # odd em lst1 = 1, even em lst2 = 1 -> limite de igualdade
    assert exchange([1, 2], [2, 3]) == "YES"


def test_r1_even_menor_que_odd_retorna_no():
    # odd em lst1 = 2, even em lst2 = 1
    assert exchange([1, 3], [2, 5]) == "NO"


def test_r1_even_menor_que_odd_limite_uma_unidade_retorna_no():
    # odd em lst1 = 2, even em lst2 = 1 (diferença mínima para NO)
    assert exchange([1, 3, 2], [2, 5]) == "NO"


# ---------------------------------------------------------------------------
# R1 — Laço sobre lst1: contagem de ímpares (i % 2 == 1)
# ---------------------------------------------------------------------------

def test_r1_lst1_apenas_pares_zero_odd_retorna_yes():
    # odd = 0; even >= 0 sempre verdadeiro
    assert exchange([2, 4, 6], [1, 3, 5]) == "YES"


def test_r1_lst1_apenas_impares_conta_todos_como_odd():
    # odd = 3; lst2 sem pares -> even = 0 -> NO
    assert exchange([1, 3, 5], [1, 3, 5]) == "NO"


def test_r1_lst1_apenas_impares_com_lst2_suficiente_retorna_yes():
    # odd = 3; lst2 com 3 pares -> even = 3 -> YES (limite de igualdade)
    assert exchange([1, 3, 5], [2, 4, 6]) == "YES"


def test_r1_lst1_mistura_conta_apenas_impares():
    # odd = 2 (1 e 3); pares em lst1 não contam
    assert exchange([2, 1, 4, 3], [2, 6]) == "YES"


def test_r1_lst1_um_elemento_impar_sem_pares_em_lst2_retorna_no():
    assert exchange([7], [1]) == "NO"


def test_r1_lst1_um_elemento_par_retorna_yes():
    assert exchange([4], [1]) == "YES"


# ---------------------------------------------------------------------------
# R1 — Laço sobre lst2: contagem de pares (i % 2 == 0)
# ---------------------------------------------------------------------------

def test_r1_lst2_apenas_impares_zero_even_retorna_no_quando_lst1_tem_impar():
    assert exchange([1], [3, 5, 7]) == "NO"


def test_r1_lst2_apenas_pares_conta_todos_como_even():
    # odd = 2; even = 3 -> YES
    assert exchange([1, 3], [2, 4, 6]) == "YES"


def test_r1_lst2_mistura_conta_apenas_pares():
    # odd = 2; even = 2 (2 e 4) -> YES (limite de igualdade)
    assert exchange([1, 3], [2, 5, 4]) == "YES"


def test_r1_lst2_mistura_pares_insuficientes_retorna_no():
    # odd = 2; even = 1 (apenas 2) -> NO
    assert exchange([1, 3], [2, 5, 7]) == "NO"


# ---------------------------------------------------------------------------
# R1 — Zero é par (0 % 2 == 0) e negativos
# ---------------------------------------------------------------------------

def test_r1_zero_em_lst2_conta_como_par():
    # odd = 1; even = 1 (apenas o 0) -> YES
    assert exchange([1], [0]) == "YES"


def test_r1_zero_em_lst1_nao_conta_como_impar():
    # odd = 0 -> YES independente de lst2
    assert exchange([0], [1]) == "YES"


def test_r1_negativo_impar_conta_como_impar_em_lst1():
    # -3 % 2 == 1 em Python -> conta como ímpar
    assert exchange([-3], [1]) == "NO"


def test_r1_negativo_par_conta_como_par_em_lst2():
    # -4 % 2 == 0 -> conta como par; odd = 1, even = 1 -> YES
    assert exchange([1], [-4]) == "YES"


def test_r1_negativo_par_em_lst1_nao_conta_como_impar():
    assert exchange([-2], [1]) == "YES"


# ---------------------------------------------------------------------------
# R1 — Listas com um único elemento (valores-limite de tamanho)
# ---------------------------------------------------------------------------

def test_r1_ambas_unitarias_impar_e_par_retorna_yes():
    assert exchange([1], [2]) == "YES"


def test_r1_ambas_unitarias_impar_e_impar_retorna_no():
    assert exchange([1], [1]) == "NO"


def test_r1_ambas_unitarias_pares_retorna_yes():
    assert exchange([2], [4]) == "YES"


# ---------------------------------------------------------------------------
# R1 — Assimetria: lst2 não modifica a contagem de lst1 e vice-versa
# ---------------------------------------------------------------------------

def test_r1_elementos_de_lst2_impares_nao_contam_como_odd():
    # odd = 0 (lst1 só pares) -> YES mesmo com lst2 cheia de ímpares
    assert exchange([2, 2], [1, 1, 1, 1]) == "YES"


def test_r1_elementos_de_lst1_pares_nao_contam_como_even():
    # even = 0 (lst2 só ímpares); odd = 1 -> NO, mesmo com lst1 com muitos pares
    assert exchange([2, 2, 2, 1], [1]) == "NO"


# ---------------------------------------------------------------------------
# R1 — Listas grandes (verificação do laço completo)
# ---------------------------------------------------------------------------

def test_r1_lista_grande_limite_igualdade_retorna_yes():
    lst1 = [1] * 50 + [2] * 50
    lst2 = [2] * 50 + [1] * 50
    # odd = 50; even = 50 -> YES
    assert exchange(lst1, lst2) == "YES"


def test_r1_lista_grande_um_abaixo_do_limite_retorna_no():
    lst1 = [1] * 50 + [2] * 50
    lst2 = [2] * 49 + [1] * 51
    # odd = 50; even = 49 -> NO
    assert exchange(lst1, lst2) == "NO"


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / não tratadas pela regra (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_lst1_vazia_retorna_yes_comportamento_atual():
    # A docstring diz que as listas são não vazias; o código atual aceita
    # lst1 vazia (odd = 0) e retorna "YES".
    assert exchange([], [1, 3]) == "YES"


def test_r1_lst2_vazia_com_lst1_impar_retorna_no_comportamento_atual():
    assert exchange([1], []) == "NO"


def test_r1_ambas_vazias_retorna_yes_comportamento_atual():
    assert exchange([], []) == "YES"


def test_r1_lst1_nao_lista_levanta_erro_tipo_inteiro():
    # Iteração sobre int falha com TypeError
    with pytest.raises(TypeError):
        exchange(5, [1, 2])


def test_r1_lst2_nao_lista_levanta_erro_tipo_inteiro():
    with pytest.raises(TypeError):
        exchange([1, 2], 5)


def test_r1_none_em_lst1_levanta_erro_tipo():
    with pytest.raises(TypeError):
        exchange(None, [1, 2])


def test_r1_elemento_nao_numerico_em_lst1_levanta_erro_tipo():
    # "a" % 2 -> TypeError
    with pytest.raises(TypeError):
        exchange(["a"], [2])


def test_r1_elemento_nao_numerico_em_lst2_levanta_erro_tipo():
    with pytest.raises(TypeError):
        exchange([1], ["b"])


def test_r1_float_impar_em_lst1_nao_conta_como_impar():
    # 3.0 % 2 == 1.0, que != 1? Na verdade 1.0 == 1 -> conta como ímpar
    assert exchange([3.0], [2]) == "YES"


def test_r1_float_nao_inteiro_em_lst1_nao_conta_como_impar():
    # 1.5 % 2 == 1.5, não é == 1 -> não conta como ímpar -> odd = 0 -> YES
    assert exchange([1.5], [1]) == "YES"


def test_r1_float_par_em_lst2_conta_como_par():
    # 4.0 % 2 == 0.0 -> conta como par
    assert exchange([1], [4.0]) == "YES"
