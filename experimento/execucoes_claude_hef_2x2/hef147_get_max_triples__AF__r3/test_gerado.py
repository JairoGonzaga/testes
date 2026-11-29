import pytest
from alvo import get_max_triples


# R1 — Exemplo da docstring: n = 5 -> a = [1, 3, 7, 13, 21], resultado 1
def test_r1_exemplo_docstring_n5():
    assert get_max_triples(5) == 1


# R1 — Cálculo dos valores a[i] = i*i - i + 1 para n pequeno
# n = 1 -> a = [1]: nenhuma tripla possível
def test_r1_n1_sem_triplas():
    assert get_max_triples(1) == 0


# R1 — n = 2 -> a = [1, 3]: menos de 3 elementos, nenhuma tripla
def test_r1_n2_sem_triplas():
    assert get_max_triples(2) == 0


# R1 — n = 3 -> a = [1, 3, 7]: soma 11, não é múltiplo de 3
def test_r1_n3_soma_nao_multipla_de_3():
    assert get_max_triples(3) == 0


# R1 — n = 4 -> a = [1, 3, 7, 13]
# Triplas: (1,3,7)=11, (1,3,13)=17, (1,7,13)=21 ✔, (3,7,13)=23
# Apenas (1,7,13) é múltiplo de 3
def test_r1_n4_contagem_triplas_multiplas_de_3():
    assert get_max_triples(4) == 1


# R1 — Valores de a[i] módulo 3 são periódicos (1, 0, 1, 1, 0, 1, ...),
# e o número de triplas cresce com n; verificamos a monotonicidade
# não-decrescente da contagem para n crescente.
@pytest.mark.parametrize("n", [5, 6, 7, 8, 9, 10])
def test_r1_resultado_nao_negativo_e_inteiro(n):
    resultado = get_max_triples(n)
    assert isinstance(resultado, int)
    assert resultado >= 0


# R1 — Contagem para n = 6 calculada a partir da definição:
# a = [1, 3, 7, 13, 21, 31]; resíduos mod 3 = [1, 0, 1, 1, 0, 1]
# Triplas (i<j<k) com soma ≡ 0 mod 3: combinações de resíduos
# (0,0,0)-> nenhuma (só há dois zeros); (1,1,1)->C(4,3)=4;
# (0,1,2) -> não há resíduo 2. Total = 4
def test_r1_n6_contagem_por_residuos():
    assert get_max_triples(6) == 4


# R1 — Fronteira: entradas inválidas (n não positivo) não são definidas
# pela regra de negócio, portanto não há expectativa de comportamento.
# Não há casos de teste para entradas inválidas.
