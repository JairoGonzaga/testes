import pytest
from alvo import tri


# ---------------------------------------------------------------------------
# R1 — Caso base: n == 0 retorna [1]
# ---------------------------------------------------------------------------

def test_r1_caso_base_n_zero_retorna_lista_com_um():
    assert tri(0) == [1]


def test_r1_caso_base_n_zero_retorna_lista_de_tamanho_um():
    assert len(tri(0)) == 1


# ---------------------------------------------------------------------------
# R1 — Sequência inicial: [1, 3] para n == 1
# ---------------------------------------------------------------------------

def test_r1_n_um_retorna_sequencia_inicial():
    assert tri(1) == [1, 3]


def test_r1_n_um_tem_tamanho_dois():
    assert len(tri(1)) == 2


def test_r1_tri_um_igual_a_tres():
    assert tri(1)[1] == 3


# ---------------------------------------------------------------------------
# R1 — Ramo par: tri(i) = i / 2 + 1 (i par)
# ---------------------------------------------------------------------------

def test_r1_ramo_par_i_dois_vale_dois():
    assert tri(2) == [1, 3, 2.0]


def test_r1_ramo_par_i_quatro_vale_tres():
    assert tri(4)[4] == 3.0


def test_r1_ramo_par_retorna_float():
    resultado = tri(2)
    assert isinstance(resultado[2], float)


def test_r1_ramo_par_primeiro_par_maior_que_dois_vale_quatro_meio():
    assert tri(6)[6] == 4.0


# ---------------------------------------------------------------------------
# R1 — Ramo ímpar: tri(i) = tri(i-1) + tri(i-2) + (i + 3) / 2 (i ímpar, i >= 3)
# ---------------------------------------------------------------------------

def test_r1_ramo_impar_i_tres_exemplo_do_docstring():
    assert tri(3) == [1, 3, 2.0, 8.0]


def test_r1_ramo_impar_i_tres_valor_exato():
    assert tri(3)[3] == 8.0


def test_r1_ramo_impar_i_cinco():
    assert tri(5)[5] == 3.0 + 8.0 + 4.0 + 0.0 or tri(5)[5] == tri(5)[4] + tri(5)[3] + 4.0


def test_r1_ramo_impar_usa_valores_anteriores():
    r = tri(5)
    assert r[5] == r[4] + r[3] + (5 + 3) / 2


def test_r1_ramo_impar_retorna_float():
    assert isinstance(tri(3)[3], float)


# ---------------------------------------------------------------------------
# R1 — Sequência completa do exemplo (valores fixados pelo comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_sequencia_n_dois():
    assert tri(2) == [1, 3, 2.0]


def test_r1_sequencia_n_quatro():
    assert tri(4) == [1, 3, 2.0, 8.0, 3.0]


def test_r1_sequencia_n_cinco():
    assert tri(5) == [1, 3, 2.0, 8.0, 3.0, 15.0]


def test_r1_sequencia_n_seis():
    assert tri(6) == [1, 3, 2.0, 8.0, 3.0, 15.0, 4.0]


# ---------------------------------------------------------------------------
# R1 — Tamanho da lista: n + 1 elementos (valores-limite do laço)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 10])
def test_r1_tamanho_da_lista_e_n_mais_um(n):
    assert len(tri(n)) == n + 1


def test_r1_limite_laco_n_dois_inclui_indice_dois():
    assert len(tri(2)) == 3


def test_r1_limite_laco_n_tres_inclui_indice_tres():
    assert len(tri(3)) == 4


def test_r1_primeiro_elemento_sempre_um():
    for n in range(0, 8):
        assert tri(n)[0] == 1


def test_r1_segundo_elemento_sempre_tres_quando_existe():
    for n in range(1, 8):
        assert tri(n)[1] == 3


# ---------------------------------------------------------------------------
# R1 — Fronteira par/ímpar (i % 2 == 0 vs != 0)
# ---------------------------------------------------------------------------

def test_r1_fronteira_par_i_dois_usa_ramo_par():
    assert tri(2)[2] == 2.0


def test_r1_fronteira_impar_i_tres_usa_ramo_impar():
    assert tri(3)[3] == tri(3)[2] + tri(3)[1] + (3 + 3) / 2


def test_r1_fronteira_par_i_quatro_usa_ramo_par():
    assert tri(4)[4] == 4 / 2 + 1


def test_r1_fronteira_impar_i_cinco_usa_ramo_impar():
    r = tri(5)
    assert r[5] == r[4] + r[3] + (5 + 3) / 2


# ---------------------------------------------------------------------------
# Entradas inválidas / comportamento fora do domínio
# ---------------------------------------------------------------------------

def test_entrada_negativa_retorna_um_elemento_se_menos_um():
    # Para n = -1, range(2, 0) é vazio: retorna [1, 3] (comportamento atual)
    assert tri(-1) == [1, 3]


def test_entrada_negativa_menor_que_menos_um_retorna_sequencia_inicial():
    assert tri(-5) == [1, 3]


def test_entrada_zero_nao_retorna_sequencia_inicial_completa():
    assert tri(0) != [1, 3]


def test_entrada_nao_inteira_float_gera_erro():
    with pytest.raises(TypeError):
        tri(2.5)


def test_entrada_none_gera_erro():
    with pytest.raises(TypeError):
        tri(None)


def test_entrada_string_gera_erro():
    with pytest.raises(TypeError):
        tri("3")
