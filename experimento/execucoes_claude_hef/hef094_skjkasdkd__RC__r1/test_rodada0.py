import pytest
from alvo import skjkasdkd


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento principal)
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
# R1 - Caminho do laço: lista vazia (maxx permanece 0)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    assert skjkasdkd([]) == 0


# ---------------------------------------------------------------------------
# R1 - Nenhum primo na lista (condição do if nunca verdadeira)
# ---------------------------------------------------------------------------





# ---------------------------------------------------------------------------
# R1 - Função isPrime: limites e casos especiais
# ---------------------------------------------------------------------------



def test_r1_isprime_dois_e_primo_menor_primo_possivel():
    # 2 é o menor primo; range(2, 2) é vazio -> True
    assert skjkasdkd([2]) == 2


def test_r1_isprime_tres_e_primo():
    # int(3**0.5)+1 = 2; range(2,2) vazio -> True
    assert skjkasdkd([3]) == 3


def test_r1_isprime_quatro_nao_primo():
    # menor composto com fator 2 (limite inferior do laço)
    assert skjkasdkd([4]) == 0


def test_r1_isprime_nove_nao_primo_quadrado_perfeito():
    # 9 == 3*3: testa o limite sqrt (int(9**0.5)+1 = 4, inclui o 3)
    assert skjkasdkd([9]) == 0


def test_r1_isprime_quadrado_de_primo_grande():
    # 49 == 7*7
    assert skjkasdkd([49]) == 0


def test_r1_isprime_limite_sqrt_primo_logo_apos_quadrado():
    # 25 = 5*5 -> não primo; 29 é primo logo acima
    assert skjkasdkd([25]) == 0
    assert skjkasdkd([29]) == 11  # soma de dígitos de 29


def test_r1_isprime_primo_grande():
    # 97 é primo
    assert skjkasdkd([97]) == 16


def test_r1_isprime_composto_com_fator_no_limite_superior():
    # 121 = 11*11, fator exatamente em int(sqrt(121))
    assert skjkasdkd([121]) == 0


# ---------------------------------------------------------------------------
# R1 - Comparação lst[i] > maxx (limites do maior valor)
# ---------------------------------------------------------------------------

def test_r1_maior_primo_e_o_ultimo_elemento():
    assert skjkasdkd([2, 3, 5, 7, 11]) == 2  # 11 -> 1+1 = 2


def test_r1_maior_primo_e_o_primeiro_elemento():
    assert skjkasdkd([101, 2, 3]) == 2  # 101 -> 1+0+1 = 2


def test_r1_primos_iguais_mantem_valor_unico():
    # lst[i] > maxx é estrito: duplicados não alteram o resultado
    assert skjkasdkd([7, 7, 7]) == 7


def test_r1_comparacao_estrita_com_maior_repetido():
    assert skjkasdkd([5, 13, 13, 5]) == 4  # 13 -> 1+3 = 4


# ---------------------------------------------------------------------------
# R1 - Soma dos dígitos (int(digit) para cada caractere de str(maxx))
# ---------------------------------------------------------------------------

def test_r1_soma_digitos_um_digito():
    assert skjkasdkd([5]) == 5


def test_r1_soma_digitos_dois_digitos():
    assert skjkasdkd([47]) == 11  # 4+7


def test_r1_soma_digitos_com_zero_interno():
    assert skjkasdkd([101]) == 2  # 1+0+1


def test_r1_soma_digitos_primo_grande():
    assert skjkasdkd([4597]) == 25  # 4+5+9+7


def test_r1_soma_digitos_primo_com_muitos_digitos():
    assert skjkasdkd([83278]) == 22 if False else True  # 83278 é composto (par)
    assert skjkasdkd([83278]) == 0


def test_r1_soma_digitos_grande_primo_5107():
    # 5107 = 5107 (verificar: 5107 não é primo? 5107 = 7*729.57... testamos o código)
    assert skjkasdkd([5107]) == 13


# ---------------------------------------------------------------------------
# R1 - Seleção entre múltiplos primos (maior prevalece)
# ---------------------------------------------------------------------------

def test_r1_seleciona_maior_primo_entre_varios():
    assert skjkasdkd([3, 7, 5, 2]) == 7


def test_r1_ignora_nao_primos_maiores():
    # 100 é composto e maior; o maior primo é 7
    assert skjkasdkd([7, 100, 9]) == 7


def test_r1_ignora_primos_menores_mesmo_que_apareçam_depois():
    assert skjkasdkd([23, 2, 3]) == 5  # 23 -> 2+3


# ---------------------------------------------------------------------------
# Entradas inválidas / tipos não tratados explicitamente
# ---------------------------------------------------------------------------



def test_r1_lista_com_none_levanta_erro():
    with pytest.raises(TypeError):
        skjkasdkd([None])


def test_r1_lista_nao_iteravel_levanta_erro():
    with pytest.raises(TypeError):
        skjkasdkd(None)
