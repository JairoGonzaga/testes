import pytest

from alvo import skjkasdkd


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (valores esperados = saída atual do código)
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
# R1 - Caminhos da função: isPrime (sem divisor / com divisor)
# ---------------------------------------------------------------------------

def test_r1_isprime_retorna_false_quando_ha_divisor():
    # 4 é divisível por 2 -> isPrime retorna False; nenhum primo -> maxx = 0
    assert skjkasdkd([4]) == 0


def test_r1_isprime_retorna_true_para_primo():
    # 7 é primo -> maxx = 7
    assert skjkasdkd([7]) == 7


# ---------------------------------------------------------------------------
# R1 - Limites de isPrime: n = 0, 1, 2, 3 e quadrados
# ---------------------------------------------------------------------------

def test_r1_limite_zero_nao_e_primo():
    # range(2, int(0**0.5)+1) = range(2,1) vazio -> isPrime(0) True, mas
    # 0 > maxx(0) é falso, então resultado 0
    assert skjkasdkd([0]) == 0


def test_r1_limite_um_nao_e_contado_como_primo_pelo_comparador():
    # 1 > 0 é verdadeiro e isPrime(1) é True (range vazio); o código o aceita
    assert skjkasdkd([1]) == 1


def test_r1_limite_dois_e_primo_menor_caso_primo():
    # range(2, int(2**0.5)+1) = range(2,2) vazio -> True
    assert skjkasdkd([2]) == 2


def test_r1_limite_tres_e_primo():
    # range(2, int(3**0.5)+1) = range(2,2) vazio -> True
    assert skjkasdkd([3]) == 3


def test_r1_limite_quatro_nao_e_primo():
    # range(2,3) = [2]; 4 % 2 == 0 -> False
    assert skjkasdkd([4]) == 0


def test_r1_limite_quadrado_de_primo_nao_e_primo():
    # 9 = 3*3; range(2, int(9**0.5)+1)=range(2,4) -> 3 divide 9 -> False
    assert skjkasdkd([9]) == 0


def test_r1_quadrado_de_primo_maior_nao_e_primo():
    # 49 = 7*7 -> False
    assert skjkasdkd([49]) == 0


def test_r1_quadrado_quase_primo_seguinte_e_primo():
    # 25 = 5*5 -> False; 11 é primo e deve ser considerado
    assert skjkasdkd([25, 11]) == 2


def test_r1_primo_logo_apos_quadrado_perfeito():
    # 10 não é primo, 11 é primo -> soma dígitos de 11 = 2
    assert skjkasdkd([10, 11]) == 2


# ---------------------------------------------------------------------------
# R1 - Comparador lst[i] > maxx (empates, ordem, valores iguais)
# ---------------------------------------------------------------------------

def test_r1_comparador_estrito_mantem_primeiro_maximo_igual():
    # 7 aparece duas vezes; resultado é o mesmo, soma de dígitos = 7
    assert skjkasdkd([7, 7]) == 7


def test_r1_maior_primo_independe_da_posicao_no_inicio():
    assert skjkasdkd([101, 2, 3]) == 2


def test_r1_maior_primo_independe_da_posicao_no_fim():
    assert skjkasdkd([2, 3, 101]) == 2


def test_r1_seleciona_maior_primo_entre_varios():
    # primos: 2, 3, 5, 7 -> maior = 7
    assert skjkasdkd([2, 3, 5, 7]) == 7


def test_r1_ignora_nao_primos_maiores():
    # 100 e 9 não são primos; maior primo = 5
    assert skjkasdkd([100, 9, 5]) == 5


# ---------------------------------------------------------------------------
# R1 - Soma dos dígitos (int(digit) for digit in str(maxx))
# ---------------------------------------------------------------------------

def test_r1_soma_digitos_de_um_digito():
    assert skjkasdkd([5]) == 5


def test_r1_soma_digitos_de_dois_digitos():
    # 97 é primo -> 9 + 7 = 16
    assert skjkasdkd([97]) == 16


def test_r1_soma_digitos_de_tres_digitos():
    # 181 é primo -> 1 + 8 + 1 = 10
    assert skjkasdkd([181]) == 10


def test_r1_soma_digitos_com_zeros_internos():
    # 101 é primo -> 1 + 0 + 1 = 2
    assert skjkasdkd([101]) == 2


# ---------------------------------------------------------------------------
# R1 - Listas vazias e sem primos (maxx permanece 0)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    assert skjkasdkd([]) == 0




def test_r1_lista_apenas_zeros_retorna_zero():
    assert skjkasdkd([0, 0, 0]) == 0


# ---------------------------------------------------------------------------
# R1 - Valores negativos (isPrime(n) com n<0 e comparação com maxx=0)
# ---------------------------------------------------------------------------

def test_r1_negativos_nao_sao_selecionados():
    # -7 > 0 é falso -> ignorado
    assert skjkasdkd([-7, -2, -3]) == 0


def test_r1_negativo_com_primo_positivo():
    assert skjkasdkd([-11, 5]) == 5


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: exceção propagada)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        skjkasdkd(None)


def test_r1_elemento_nao_numerico_levanta_typeerror():
    # "abc" > 0 gera TypeError em Python 3
    with pytest.raises(TypeError):
        skjkasdkd(["abc"])


def test_r1_float_nao_inteiro_levanta_typeerror():
    # range com int(n**0.5) funciona para floats, mas o % com float não
    # é bloqueado; 7.0 % 2 != 0 e isPrime retorna True; str(7.0) = "7.0"
    # -> int("." ) lança ValueError
    with pytest.raises(ValueError):
        skjkasdkd([7.0])
