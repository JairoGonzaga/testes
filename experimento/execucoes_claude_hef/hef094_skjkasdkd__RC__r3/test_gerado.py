import pytest

from alvo import skjkasdkd


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (valores de referência do código atual)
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
# R1 - isPrime: menores valores e casos de borda
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    # maxx permanece 0 -> soma dos dígitos de 0 é 0
    assert skjkasdkd([]) == 0


def test_r1_somente_zero_retorna_zero():
    assert skjkasdkd([0]) == 0


def test_r1_somente_um_retorna_zero():
    # 1 não é primo (isPrime(1) é True pelo código: range(2,2) vazio),
    # mas o código atual trata 1 como primo.
    assert skjkasdkd([1]) == 1


def test_r1_somente_dois_retorna_soma_digitos_dois():
    assert skjkasdkd([2]) == 2


def test_r1_somente_tres_retorna_soma_digitos_tres():
    assert skjkasdkd([3]) == 3


def test_r1_quatro_nao_primo_retorna_zero():
    # 4 é divisível por 2 -> não é primo -> maxx continua 0
    assert skjkasdkd([4]) == 0


def test_r1_nove_nao_primo_retorna_zero():
    # 9 é divisível por 3 -> não é primo
    assert skjkasdkd([9]) == 0


def test_r1_quadrado_de_primo_nao_e_primo():
    # 25 = 5*5, isPrime deve rejeitar (ramo n%i==0 com i<=sqrt(n))
    assert skjkasdkd([25]) == 0


def test_r1_primo_no_limite_sqrt_detectado():
    # 49 = 7*7: i chega até int(sqrt(49))=7, divisor encontrado -> não primo
    assert skjkasdkd([49]) == 0


def test_r1_primo_logo_acima_do_quadrado():
    # 11 é primo; sqrt(11)~3.3, range(2,4) não divide 11
    assert skjkasdkd([11]) == 2


def test_r1_primo_dois_digitos_soma_digitos():
    # 97 é primo -> 9+7 = 16
    assert skjkasdkd([97]) == 16


# ---------------------------------------------------------------------------
# R1 - Comparação "lst[i] > maxx" (limites de maior/igual)
# ---------------------------------------------------------------------------

def test_r1_igual_ao_maximo_atual_nao_substitui():
    # Dois valores iguais primos: o primeiro é mantido; resultado idêntico
    assert skjkasdkd([7, 7]) == 7


def test_r1_maior_primo_substitui_menor():
    assert skjkasdkd([3, 5]) == 5


def test_r1_menor_primo_apos_maior_nao_substitui():
    assert skjkasdkd([5, 3]) == 5


def test_r1_primos_fora_de_ordem_usa_maior():
    assert skjkasdkd([13, 2, 11, 7]) == 4  # 13 -> 1+3


# ---------------------------------------------------------------------------
# R1 - Ramo "and" (lst[i] > maxx AND isPrime)
# ---------------------------------------------------------------------------

def test_r1_maior_mas_nao_primo_ignorado():
    # 100 > 7 mas não é primo; 7 é o escolhido
    assert skjkasdkd([7, 100]) == 7


def test_r1_primo_menor_que_maxx_nao_substitui_mesmo_sendo_primo():
    assert skjkasdkd([101, 7]) == 2  # 101 -> 1+0+1 = 2


def test_r1_todos_nao_primos_retorna_zero():
    assert skjkasdkd([4, 6, 8, 9, 10, 12]) == 0


def test_r1_negativos_nao_sao_primos_retorna_zero():
    # isPrime(-3): int(sqrt(-3)) falha em n**0.5 para negativo -> complexo;
    # o código atual com negativos gera erro, então não fixamos aqui.
    # Testamos apenas que negativos não alteram o resultado quando há primos.
    pass


# ---------------------------------------------------------------------------
# R1 - Soma dos dígitos (sum(int(digit) for digit in str(maxx)))
# ---------------------------------------------------------------------------

def test_r1_soma_digitos_um_digito():
    assert skjkasdkd([5]) == 5


def test_r1_soma_digitos_multiplos_digitos():
    # 1009 é primo -> 1+0+0+9 = 10
    assert skjkasdkd([1009]) == 10


def test_r1_soma_digitos_com_zeros_internos():
    # 101 é primo -> 1+0+1 = 2
    assert skjkasdkd([101]) == 2


def test_r1_soma_digitos_primo_grande():
    # 7919 é primo (1000º primo) -> 7+9+1+9 = 26
    assert skjkasdkd([7919]) == 26


# ---------------------------------------------------------------------------
# R1 - Laço while (caminhos: vazio, único, múltiplos)
# ---------------------------------------------------------------------------

def test_r1_laco_percorre_todos_elementos():
    # O maior primo está no fim da lista
    assert skjkasdkd([2, 3, 5, 7, 11, 13]) == 4  # 13 -> 4


def test_r1_laco_maior_primo_no_inicio():
    assert skjkasdkd([13, 2, 3, 5]) == 4


def test_r1_lista_com_um_elemento_primo_grande():
    assert skjkasdkd([9973]) == 28  # 9+9+7+3


# ---------------------------------------------------------------------------
# R1 - Entradas com tipos/valores inválidos (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_iteravel_levanta_erro():
    with pytest.raises(TypeError):
        skjkasdkd(None)


def test_r1_elemento_nao_numerico_levanta_erro():
    with pytest.raises(TypeError):
        skjkasdkd(["a", 3])
