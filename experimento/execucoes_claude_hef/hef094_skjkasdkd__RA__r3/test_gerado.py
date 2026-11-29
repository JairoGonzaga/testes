import pytest
from alvo import skjkasdkd


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (valores de referência do comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1():
    lst = [0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]
    assert skjkasdkd(lst) == 10


def test_r1_exemplo_docstring_2():
    lst = [1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]
    assert skjkasdkd(lst) == 25


def test_r1_exemplo_docstring_3():
    lst = [1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]
    assert skjkasdkd(lst) == 13


def test_r1_exemplo_docstring_4():
    lst = [0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]
    assert skjkasdkd(lst) == 11


def test_r1_exemplo_docstring_5():
    lst = [0, 81, 12, 3, 1, 21]
    assert skjkasdkd(lst) == 3


def test_r1_exemplo_docstring_6():
    lst = [0, 8, 1, 2, 1, 7]
    assert skjkasdkd(lst) == 7


# ---------------------------------------------------------------------------
# R1 - Caminhos de isPrime: n < 4 (range vazio), divisor encontrado, primo
# ---------------------------------------------------------------------------

def test_r1_primo_2_menor_limite_range_vazio():
    # n=2: range(2, 2) vazio -> primo; soma dos dígitos = 2
    assert skjkasdkd([2]) == 2


def test_r1_primo_3_range_com_um_elemento():
    # n=3: range(2, 2) vazio -> primo
    assert skjkasdkd([3]) == 3


def test_r1_nao_primo_4_menor_composto():
    # n=4: divisível por 2 -> não primo; sem primos => maxx=0 => 0
    assert skjkasdkd([4]) == 0


def test_r1_nao_primo_1_retorna_zero():
    # 1 não é primo segundo isPrime (range(2,2) vazio -> retorna True!)
    # Comportamento atual: isPrime(1) == True, logo 1 é tratado como primo.
    assert skjkasdkd([1]) == 1


def test_r1_nao_primo_0_retorna_zero():
    # 0: 0 > maxx(0) é falso -> ignorado; resultado 0
    assert skjkasdkd([0]) == 0


def test_r1_composto_quadrado_perfeito_9():
    # n=9: sqrt=3, divisível por 3 -> não primo
    assert skjkasdkd([9]) == 0


def test_r1_composto_quadrado_perfeito_25():
    # n=25: divisor 5 = int(sqrt(25)) -> não primo
    assert skjkasdkd([25]) == 0


def test_r1_composto_nao_quadrado_15():
    # n=15: divisor 3 -> não primo
    assert skjkasdkd([15]) == 0


def test_r1_primo_grande_ultimo_divisor_testado():
    # 97 é primo; sqrt(97)~9.8 -> testa até 9
    assert skjkasdkd([97]) == 16


def test_r1_primo_com_divisor_no_limite_superior():
    # 49 = 7*7: divisor 7 = int(sqrt(49)) é testado -> não primo
    assert skjkasdkd([49]) == 0


# ---------------------------------------------------------------------------
# R1 - Caminho do if: lst[i] > maxx e isPrime (ambos os lados)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    assert skjkasdkd([]) == 0


def test_r1_sem_primos_retorna_zero():
    assert skjkasdkd([4, 6, 8, 9, 10, 12]) == 0


def test_r1_apenas_negativos_retorna_zero():
    # Negativos: n**0.5 de negativo gera número complexo em Python 3,
    # mas a condição lst[i] > maxx(0) já é falsa, então isPrime não é chamada.
    assert skjkasdkd([-7, -3, -1]) == 0


def test_r1_primo_menor_que_maximo_nao_substitui():
    # Mantém o maior primo encontrado
    assert skjkasdkd([7, 5]) == 7


def test_r1_primo_maior_substitui_anterior():
    assert skjkasdkd([5, 7]) == 7


def test_r1_primo_igual_ao_maximo_nao_altera():
    # lst[i] > maxx é estritamente maior
    assert skjkasdkd([7, 7]) == 7


def test_r1_composto_maior_ignorado_em_favor_de_primo_menor():
    # 100 é composto e maior; primo 7 deve ser escolhido
    assert skjkasdkd([100, 7]) == 7


def test_r1_primo_maior_depois_de_composto_maior():
    assert skjkasdkd([100, 7, 11]) == 2


def test_r1_ordem_nao_importa_para_o_maior_primo():
    assert skjkasdkd([11, 2, 13, 5]) == 4


# ---------------------------------------------------------------------------
# R1 - Soma dos dígitos (str/int/sum)
# ---------------------------------------------------------------------------

def test_r1_soma_digitos_um_digito():
    assert skjkasdkd([7]) == 7


def test_r1_soma_digitos_dois_digitos():
    # 11 -> 1+1=2
    assert skjkasdkd([11]) == 2


def test_r1_soma_digitos_com_zero_interno():
    # 101 é primo -> 1+0+1=2
    assert skjkasdkd([101]) == 2


def test_r1_soma_digitos_numero_grande_primo():
    # 4597 é primo -> 4+5+9+7=25
    assert skjkasdkd([4597]) == 25


def test_r1_primo_grande_5107_soma_digitos():
    # 5107 é primo -> 5+1+0+7=13
    assert skjkasdkd([5107]) == 13


def test_r1_primo_grande_83278_nao_primo():
    # 83278 é par -> não primo; sem outros primos => 0
    assert skjkasdkd([83278]) == 0


def test_r1_primo_multiplos_digitos_soma_correta():
    # 181 é primo -> 1+8+1=10
    assert skjkasdkd([181]) == 10


# ---------------------------------------------------------------------------
# R1 - Laço while e índices
# ---------------------------------------------------------------------------

def test_r1_lista_unitaria_primo():
    assert skjkasdkd([13]) == 4


def test_r1_lista_unitaria_nao_primo():
    assert skjkasdkd([10]) == 0


def test_r1_primeiro_e_ultimo_elemento_considerados():
    assert skjkasdkd([2, 4, 6, 8, 3]) == 3


def test_r1_repeticao_do_mesmo_primo():
    assert skjkasdkd([5, 5, 5, 5]) == 5


# ---------------------------------------------------------------------------
# Entradas inválidas / tipos (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        skjkasdkd(None)


def test_r1_elemento_nao_inteiro_float_primo_inteiro_valor():
    # 7.0 > 0 e isPrime(7.0): range(2, int(7.0**0.5)+1) funciona;
    # str(7.0) = "7.0" -> int("." ) falha -> ValueError
    with pytest.raises(ValueError):
        skjkasdkd([7.0])


def test_r1_elemento_string_levanta_typeerror():
    # "7" > 0 não é suportado em Python 3
    with pytest.raises(TypeError):
        skjkasdkd(["7"])
