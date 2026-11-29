import pytest
from alvo import tri


# R1 — Caso base n == 0 retorna [1]
def test_r1_n_zero_retorna_lista_com_um():
    assert tri(0) == [1]


def test_r1_n_zero_retorna_lista_de_tamanho_um():
    assert len(tri(0)) == 1


# R1 — Caso n == 1 (laço não executa, retorna a semente)
def test_r1_n_um_retorna_sequencia_semente():
    assert tri(1) == [1, 3]


def test_r1_n_um_tamanho_dois():
    assert len(tri(1)) == 2


# R1 — Limite logo acima do caso base: n == 2 (primeiro índice par no laço)
def test_r1_n_dois_retorna_sequencia_esperada():
    assert tri(2) == [1, 3, 2.0]


# R1 — Valores de exemplo da docstring
def test_r1_exemplo_docstring_tri_3():
    assert tri(3) == [1, 3, 2.0, 8.0]


# R1 — Índice par: tri(i) = i / 2 + 1
def test_r1_indice_par_4_igual_3():
    assert tri(4)[4] == 3.0


def test_r1_indice_par_6_igual_4():
    assert tri(6)[6] == 4.0


def test_r1_indice_par_10_igual_6():
    assert tri(10)[10] == 6.0


# R1 — Índice ímpar: soma dos três termos com (i + 3) / 2
def test_r1_indice_impar_3_usa_soma_dos_termos():
    assert tri(3)[3] == 8.0


def test_r1_indice_impar_5_valor_fixado():
    assert tri(5)[5] == 15.0


def test_r1_indice_impar_7_valor_fixado():
    assert tri(7)[7] == 39.0


# R1 — Limite par/ímpar: os dois lados do teste i % 2 == 0
def test_r1_limite_par_ao_lado_de_impar_n_quatro():
    resultado = tri(4)
    assert resultado[3] == 8.0
    assert resultado[4] == 3.0


def test_r1_limite_impar_ao_lado_de_par_n_cinco():
    resultado = tri(5)
    assert resultado[4] == 3.0
    assert resultado[5] == 15.0


# R1 — Tamanho da saída é n + 1 para n >= 1
@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 10, 20])
def test_r1_tamanho_da_saida_e_n_mais_um(n):
    assert len(tri(n)) == n + 1


# R1 — Sequência completa fixada para valores pequenos
def test_r1_sequencia_completa_ate_n_cinco():
    assert tri(5) == [1, 3, 2.0, 8.0, 3.0, 15.0]


def test_r1_sequencia_completa_ate_n_sete():
    assert tri(7) == [1, 3, 2.0, 8.0, 3.0, 15.0, 4.0, 39.0]


# R1 — Tipo dos elementos: índices pares e ímpares produzem float
def test_r1_elementos_sao_float_a_partir_de_n_dois():
    resultado = tri(4)
    assert all(isinstance(x, float) for x in resultado[2:])


def test_r1_semente_e_inteira():
    resultado = tri(3)
    assert isinstance(resultado[0], int)
    assert isinstance(resultado[1], int)


# R1 — Consistência: prefixo de tri(n) é igual a tri(n-1) para n crescente
@pytest.mark.parametrize("n", [2, 3, 4, 5, 6, 7, 8])
def test_r1_prefixo_consistente_entre_chamadas(n):
    assert tri(n)[: n] == tri(n - 1)


# R1 — Entradas fora do domínio documentado (n negativo): comportamento atual
def test_r1_n_negativo_retorna_semente_sem_laco():
    assert tri(-1) == [1, 3]


def test_r1_n_negativo_grande_retorna_semente_sem_laco():
    assert tri(-10) == [1, 3]
