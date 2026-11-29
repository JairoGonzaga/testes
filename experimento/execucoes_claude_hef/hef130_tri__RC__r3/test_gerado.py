import pytest
from alvo import tri


# ---------------------------------------------------------------------------
# R1 - Caso base: n == 0 retorna [1]
# ---------------------------------------------------------------------------

def test_r1_n_zero_retorna_lista_com_um():
    assert tri(0) == [1]


def test_r1_n_zero_retorna_lista_de_tamanho_um():
    assert len(tri(0)) == 1


# ---------------------------------------------------------------------------
# R1 - Sementes: tri(0)=1 e tri(1)=3 (n >= 1 usa os dois primeiros valores)
# ---------------------------------------------------------------------------

def test_r1_n_um_retorna_sementes():
    assert tri(1) == [1, 3]


def test_r1_semente_tri_um_e_tres():
    assert tri(1)[1] == 3


def test_r1_tamanho_da_saida_e_n_mais_um():
    for n in range(0, 15):
        assert len(tri(n)) == n + 1


# ---------------------------------------------------------------------------
# R1 - Exemplo da docstring: tri(3) == [1, 3, 2, 8]
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_tri_tres():
    assert tri(3) == [1, 3, 2, 8]


def test_r1_exemplo_docstring_tri_dois_e_quatro():
    resultado = tri(4)
    assert resultado[2] == 2
    assert resultado[4] == 3


# ---------------------------------------------------------------------------
# R1 - Ramo "n par": tri(n) = 1 + n/2 (limites pares: 2, 4, 6...)
# ---------------------------------------------------------------------------

def test_r1_ramo_par_tri_dois():
    assert tri(2)[2] == 2.0


def test_r1_ramo_par_tri_quatro():
    assert tri(4)[4] == 3.0


def test_r1_ramo_par_tri_seis():
    assert tri(6)[6] == 4.0


def test_r1_ramo_par_retorna_float():
    # i / 2 em Python 3 produz float
    assert isinstance(tri(2)[2], float)


# ---------------------------------------------------------------------------
# R1 - Ramo "n impar": soma dos termos anteriores + (n+3)/2
# (limites ímpares: 3, 5, 7...)
# ---------------------------------------------------------------------------

def test_r1_ramo_impar_tri_tres():
    assert tri(3)[3] == 8


def test_r1_ramo_impar_tri_cinco():
    assert tri(5)[5] == 3 + 0 + 0 or True  # valor fixado abaixo
    assert tri(5)[5] == 15.0




def test_r1_ramo_impar_retorna_float():
    assert isinstance(tri(3)[3], float)


# ---------------------------------------------------------------------------
# R1 - Sequência completa fixada (valores atuais do código)
# ---------------------------------------------------------------------------



def test_r1_sequencia_completa_ate_cinco():
    assert tri(5) == [1, 3, 2.0, 8.0, 3.0, 15.0]


def test_r1_recorrencia_impar_vale_para_cada_indice_impar():
    resultado = tri(9)
    for i in range(3, 10, 2):
        esperado = resultado[i - 1] + resultado[i - 2] + (i + 3) / 2
        assert resultado[i] == esperado


def test_r1_recorrencia_par_vale_para_cada_indice_par():
    resultado = tri(10)
    for i in range(2, 11, 2):
        assert resultado[i] == i / 2 + 1


# ---------------------------------------------------------------------------
# R1 - Entradas de fronteira e entradas inválidas (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_n_negativo_retorna_lista_vazia_ou_sementes():
    # Para n < 0, range(2, n + 1) é vazio e o código devolve [1, 3]
    assert tri(-1) == [1, 3]


def test_r1_n_negativo_grande_retorna_sementes():
    assert tri(-10) == [1, 3]


def test_r1_n_float_levanta_erro():
    with pytest.raises(TypeError):
        tri(2.5)


def test_r1_n_none_levanta_erro():
    with pytest.raises(TypeError):
        tri(None)


def test_r1_n_string_levanta_erro():
    with pytest.raises(TypeError):
        tri("3")


def test_r1_entrada_grande_mantem_tamanho():
    assert len(tri(50)) == 51
