import pytest
from alvo import tri


# R1 — Exemplo da docstring: tri(3) = [1, 3, 2, 8]
def test_r1_exemplo_docstring_n3():
    assert tri(3) == [1, 3, 2, 8]


# R1 — Casos derivados da definição: tri(1) = 3 e tri(2) = 1 + 2/2 = 2
def test_r1_tri_1_e_3_na_lista():
    # Para n = 1 a lista tem n + 1 = 2 elementos: [tri(0), tri(1)]
    # tri(0) não é definido pelas regras, então apenas verificamos o tamanho
    # e que o último elemento é tri(1) = 3.
    resultado = tri(1)
    assert len(resultado) == 2
    assert resultado[-1] == 3


# R1 — tri(2) = 1 + (2 / 2) = 2 (valor de termo par)
def test_r1_termo_par_tri2_igual_a_2():
    resultado = tri(2)
    assert len(resultado) == 3
    assert resultado[2] == 2


# R1 — tri(4) = 3 (valor de termo par: 1 + 4/2 = 3)
def test_r1_termo_par_tri4_igual_a_3():
    resultado = tri(4)
    assert len(resultado) == 5
    assert resultado[4] == 3


# R1 — Tamanho da lista: deve conter exatamente n + 1 elementos
@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 6, 7])
def test_r1_tamanho_da_lista_e_n_mais_1(n):
    assert len(tri(n)) == n + 1


# R1 — Para n par, o termo tri(n) = 1 + n/2
@pytest.mark.parametrize("n", [2, 4, 6, 8])
def test_r1_termo_par_segue_formula(n):
    resultado = tri(n)
    assert resultado[n] == 1 + n // 2


# R1 — Para n ímpar, tri(n) = tri(n-1) + tri(n-2) + tri(n+1)
# Verificação via recorrência sobre os valores retornados (n >= 3 para ter n-2 >= 1)
@pytest.mark.parametrize("n", [3, 5, 7])
def test_r1_termo_impar_satisfaz_recorrencia(n):
    resultado = tri(n)
    # tri(n+1) faz parte da lista de tri(n+1)
    proximo = tri(n + 1)
    esperado = resultado[n - 1] + resultado[n - 2] + proximo[n + 1]
    assert resultado[n] == esperado


# R1 — Consistência: a lista para n é prefixo da lista para n+1 quando os termos são os mesmos
# (verifica que os termos já calculados coincidem entre chamadas com n diferentes)
def test_r1_termos_consistentes_entre_chamadas():
    assert tri(4)[:4] == tri(3)[:4]
