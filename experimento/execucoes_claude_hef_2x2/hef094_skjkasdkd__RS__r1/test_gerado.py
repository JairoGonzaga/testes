import pytest
from alvo import skjkasdkd


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (valores de referência)
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_docstring():
    lst = [0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]
    assert skjkasdkd(lst) == 10


def test_r1_exemplo_2_docstring():
    lst = [1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]
    assert skjkasdkd(lst) == 25


def test_r1_exemplo_3_docstring():
    lst = [1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]
    assert skjkasdkd(lst) == 13


def test_r1_exemplo_4_docstring():
    lst = [0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]
    assert skjkasdkd(lst) == 11


def test_r1_exemplo_5_docstring():
    lst = [0, 81, 12, 3, 1, 21]
    assert skjkasdkd(lst) == 3


def test_r1_exemplo_6_docstring():
    lst = [0, 8, 1, 2, 1, 7]
    assert skjkasdkd(lst) == 7


# ---------------------------------------------------------------------------
# R1 — Caminhos do código: isPrime (laço for, retorno False e True)
# ---------------------------------------------------------------------------

def test_r1_isprime_retorna_false_para_composto_divisivel_por_2():
    # n % 2 == 0 -> return False
    assert skjkasdkd([4]) == 0  # 4 não é primo, maxx permanece 0 -> soma 0


def test_r1_isprime_retorna_false_para_composto_divisivel_por_3():
    assert skjkasdkd([9]) == 0


def test_r1_isprime_retorna_true_para_primo_pequeno():
    # 2 é primo: range(2, int(2**0.5)+1) = range(2, 2) vazio -> True
    assert skjkasdkd([2]) == 2


def test_r1_isprime_primo_3():
    # range(2, int(3**0.5)+1) = range(2, 2) vazio -> True
    assert skjkasdkd([3]) == 3


def test_r1_isprime_primo_5():
    assert skjkasdkd([5]) == 5


def test_r1_isprime_composto_quadrado_perfeito():
    # 25 = 5*5: sqrt(25)=5, range(2,6) inclui 5 -> False
    assert skjkasdkd([25]) == 0


def test_r1_isprime_composto_limite_sqrt():
    # 49 = 7*7: limite do range inclui 7 -> False
    assert skjkasdkd([49]) == 0


def test_r1_isprime_primo_logo_apos_quadrado():
    # 29 é primo: sqrt(29)~5.38 -> range(2,6) sem divisor -> True
    assert skjkasdkd([29]) == 11


def test_r1_isprime_composto_com_fator_no_limite_superior():
    # 121 = 11*11
    assert skjkasdkd([121]) == 0


def test_r1_isprime_primo_grande():
    # 7919 é primo (1000º primo)
    assert skjkasdkd([7919]) == 26  # 7+9+1+9


# ---------------------------------------------------------------------------
# R1 — Caminho do if composto: lst[i] > maxx and isPrime(lst[i])
# ---------------------------------------------------------------------------

def test_r1_condicao_falsa_quando_nao_maior_que_maxx():
    # Primos em ordem decrescente: só o maior deve ser considerado
    assert skjkasdkd([7, 5, 3, 2]) == 7


def test_r1_condicao_falsa_quando_igual_a_maxx():
    # Repetição do mesmo primo: maxx não muda, soma igual
    assert skjkasdkd([5, 5, 5]) == 5


def test_r1_condicao_verdadeira_substitui_maxx():
    assert skjkasdkd([2, 11]) == 2  # 11 -> 1+1 = 2


def test_r1_maior_composto_nao_e_considerado():
    # 100 é maior que 7 mas não primo; resultado deve vir do primo 7
    assert skjkasdkd([100, 7]) == 7


def test_r1_primo_maior_que_composto_maior_posicao():
    assert skjkasdkd([7, 100]) == 7


def test_r1_maior_primo_nao_na_ultima_posicao():
    assert skjkasdkd([13, 2, 3]) == 4  # 13 -> 1+3


def test_r1_primeiro_elemento_primo_maximo():
    assert skjkasdkd([97, 2, 3, 5]) == 16  # 9+7


def test_r1_ultimo_elemento_primo_maximo():
    assert skjkasdkd([2, 3, 5, 97]) == 16


# ---------------------------------------------------------------------------
# R1 — Caminho do while: laço sobre lista vazia e lista unitária
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    # while nunca executa; maxx=0; str(0) -> soma 0
    assert skjkasdkd([]) == 0


def test_r1_lista_unitaria_primo():
    assert skjkasdkd([13]) == 4


def test_r1_lista_unitaria_nao_primo():
    assert skjkasdkd([1]) == 0


# ---------------------------------------------------------------------------
# Valores-limite: 0, 1, 2 e negativos (isPrime com n < 2)
# ---------------------------------------------------------------------------

def test_r1_limite_zero_nao_e_primo():
    assert skjkasdkd([0]) == 0


def test_r1_limite_um_nao_e_primo():
    assert skjkasdkd([1]) == 0


def test_r1_limite_dois_e_primo_menor():
    assert skjkasdkd([2]) == 2


def test_r1_negativos_nao_sao_considerados_primos():
    # Para n negativo: int(n**0.5) lança erro com números complexos em Python 3;
    # o comportamento atual com negativos: maxx comparado primeiro (lst[i] > maxx
    # falha para negativos com maxx=0), então isPrime nunca é chamado.
    assert skjkasdkd([-7, -3, -1]) == 0


def test_r1_negativo_misturado_com_primo():
    assert skjkasdkd([-7, 5]) == 5


def test_r1_zero_misturado_com_primo():
    assert skjkasdkd([0, 0, 3]) == 3


# ---------------------------------------------------------------------------
# R1 — Soma de dígitos: 1 dígito, múltiplos dígitos, dígitos repetidos
# ---------------------------------------------------------------------------

def test_r1_soma_digitos_um_digito():
    assert skjkasdkd([7]) == 7


def test_r1_soma_digitos_dois_digitos():
    assert skjkasdkd([11]) == 2


def test_r1_soma_digitos_tres_digitos():
    assert skjkasdkd([101]) == 2


def test_r1_soma_digitos_com_zeros():
    assert skjkasdkd([1009]) == 10


def test_r1_soma_digitos_primo_com_muitos_digitos():
    assert skjkasdkd([4597]) == 25  # exemplo 2 isolado


def test_r1_soma_digitos_primo_grande_2323():
    # 2323 = 2323 — não é primo (2323 = 23*101); mantém 0
    assert skjkasdkd([2323]) == 0


# ---------------------------------------------------------------------------
# R1 — Tipos de entrada e comportamento com elementos não-primos
# ---------------------------------------------------------------------------

def test_r1_lista_so_com_compostos_retorna_zero():
    assert skjkasdkd([4, 6, 8, 9, 10, 100]) == 0


def test_r1_lista_so_com_pares_exceto_2():
    assert skjkasdkd([2, 4, 6, 8, 10]) == 2


def test_r1_primo_repetido_em_posicoes_diferentes():
    assert skjkasdkd([3, 1, 3, 2, 3]) == 3


def test_r1_lista_com_todos_iguais_primos():
    assert skjkasdkd([11, 11, 11]) == 2


def test_r1_nao_modifica_lista_original():
    lst = [2, 3, 5, 7]
    copia = list(lst)
    skjkasdkd(lst)
    assert lst == copia
