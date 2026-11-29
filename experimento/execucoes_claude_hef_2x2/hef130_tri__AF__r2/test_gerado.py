import pytest
from alvo import tri


# R1: tri(1) = 3 e os termos seguintes seguem a recorrência.
# Exemplo da docstring: tri(3) = [1, 3, 2, 8]


def test_r1_exemplo_docstring_tri3():
    # tri(3) deve retornar os primeiros n+1 = 4 termos: [1, 3, 2, 8]
    assert tri(3) == [1, 3, 2, 8]


def test_r1_tri1_retorna_primeiros_dois_termos():
    # n = 1 -> primeiros n+1 = 2 termos: tri(0) = 1, tri(1) = 3
    assert tri(1) == [1, 3]


def test_r1_tri1_valor_do_termo_base():
    # tri(1) = 3 é a condição inicial definida pela regra
    assert tri(1)[1] == 3


def test_r1_tri2_valor_par_e_recorrencia():
    # tri(2) = 1 + 2/2 = 2
    assert tri(2)[2] == 2


def test_r1_tri4_valor_par():
    # tri(4) = 1 + 4/2 = 3
    assert tri(4)[4] == 3


def test_r1_tri3_valor_impar_recorrencia():
    # tri(3) = tri(2) + tri(1) + tri(4) = 2 + 3 + 3 = 8
    assert tri(3)[3] == 8


def test_r1_comprimento_da_lista_e_n_mais_um():
    # A lista deve conter exatamente os primeiros n + 1 números
    for n in range(0, 10):
        assert len(tri(n)) == n + 1


def test_r1_termos_pares_seguem_formula_1_mais_n_sobre_2():
    # Para n par: tri(n) = 1 + n / 2
    resultado = tri(10)
    for n in range(2, 11, 2):
        assert resultado[n] == 1 + n / 2


def test_r1_primeiro_elemento_da_lista_e_1():
    # Na lista retornada, o índice 0 corresponde a tri(0) = 1 + 0/2 = 1
    # (0 é par e a fórmula de termos pares se aplica)
    assert tri(0)[0] == 1


# R1 (valor-limite): n = 0 é a fronteira inferior da entrada não negativa.


def test_r1_limite_n_zero_retorna_lista_de_um_elemento():
    # n = 0 -> primeiros n+1 = 1 termo
    resultado = tri(0)
    assert isinstance(resultado, list)
    assert len(resultado) == 1
    assert resultado == [1]
</br>
