import pytest
from alvo import tri


# R1 — Exemplo da docstring: tri(3) = [1, 3, 2, 8]
def test_r1_exemplo_docstring_n3():
    assert tri(3) == [1, 3, 2, 8]


# R1 — Caso base: tri(1) = 3 e a lista contém n + 1 = 2 elementos [tri(0), tri(1)]
# Como tri(0) não é definido nas regras, apenas o tamanho e o valor de tri(1) são verificados.
def test_r1_tri1_valor_base():
    resultado = tri(1)
    assert len(resultado) == 2
    assert resultado[1] == 3


# R1 — Termos pares: tri(n) = 1 + n / 2 para n par
def test_r1_termo_par_tri2():
    # tri(2) = 1 + 2/2 = 2
    assert tri(2)[2] == 2


def test_r1_termo_par_tri4():
    # tri(4) = 1 + 4/2 = 3
    assert tri(4)[4] == 3


# R1 — Termo ímpar calculado pela recorrência: tri(3) = tri(2) + tri(1) + tri(4)
def test_r1_termo_impar_recorrencia_tri3():
    resultado = tri(3)
    assert resultado[3] == resultado[2] + resultado[1] + resultado[4]
    assert resultado[3] == 8


# R1 — Consistência: a lista tem exatamente n + 1 elementos
@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 6, 7])
def test_r1_tamanho_da_lista_e_n_mais_1(n):
    assert len(tri(n)) == n + 1


# R1 — Consistência: termos pares seguem 1 + n/2 em toda a lista retornada
@pytest.mark.parametrize("n", [2, 4, 6, 8])
def test_r1_termos_pares_seguem_formula(n):
    resultado = tri(n)
    assert resultado[n] == 1 + n / 2


# R1 — Consistência: termos ímpares seguem a recorrência tri(n-1) + tri(n-2) + tri(n+1)
# Como tri(n+1) é o próximo termo da lista, verifica-se a igualdade para n ímpar com n + 1 disponível.
@pytest.mark.parametrize("n", [3, 5, 7])
def test_r1_termos_impares_seguem_recorrencia(n):
    resultado = tri(n)
    assert resultado[n] == resultado[n - 1] + resultado[n - 2] + resultado[n + 1]


# R1 — Entradas inválidas: n deve ser um inteiro não negativo.
# As regras não definem o comportamento para entradas inválidas; portanto não há asserções sobre isso.
# Não são criados testes de exceção para evitar invenção de comportamento não especificado.
