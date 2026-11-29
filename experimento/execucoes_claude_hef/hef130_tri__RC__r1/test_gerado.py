import pytest
from alvo import tri


# ---------------------------------------------------------------------------
# R1 - Caso base n == 0 (retorna [1])
# ---------------------------------------------------------------------------

def test_r1_caso_base_n_zero_retorna_lista_com_um():
    assert tri(0) == [1]


def test_r1_n_zero_retorna_lista_de_tamanho_um():
    assert len(tri(0)) == 1


# ---------------------------------------------------------------------------
# R1 - Inicialização com [1, 3] para n >= 1 (ramo do laço não executado para n == 1)
# ---------------------------------------------------------------------------

def test_r1_n_um_retorna_lista_inicial_um_e_tres():
    assert tri(1) == [1, 3]


def test_r1_n_um_tamanho_dois():
    assert len(tri(1)) == 2


# ---------------------------------------------------------------------------
# R1 - Ramo par (i % 2 == 0): valor = i / 2 + 1
# ---------------------------------------------------------------------------

def test_r1_n_dois_ramo_par_primeiro_elemento_par():
    # i = 2 -> 2/2 + 1 = 2.0
    assert tri(2) == [1, 3, 2.0]


def test_r1_n_quatro_ramo_par_valor_i_quatro():
    # i = 4 -> 4/2 + 1 = 3.0 (laço passa por i=2,3,4)
    assert tri(4) == [1, 3, 2.0, 8.0, 3.0]


def test_r1_valor_par_retorna_float_quando_divisao_true():
    resultado = tri(2)
    assert isinstance(resultado[2], float)
    assert resultado[2] == 2.0


# ---------------------------------------------------------------------------
# R1 - Ramo ímpar (i % 2 != 0): valor = my_tri[i-1] + my_tri[i-2] + (i + 3) / 2
# ---------------------------------------------------------------------------

def test_r1_n_tres_ramo_impar_valor_oito():
    # i = 3 -> my_tri[2] + my_tri[1] + (3+3)/2 = 2.0 + 3 + 3.0 = 8.0
    assert tri(3) == [1, 3, 2.0, 8.0]


def test_r1_ramo_impar_com_exemplo_da_docstring():
    assert tri(3) == [1, 3, 2, 8]


def test_r1_ramo_impar_primeiro_impar_e_i_igual_a_tres():
    # i = 3 é o primeiro índice ímpar testado no laço (início em 2)
    resultado = tri(3)
    assert resultado[3] == 8.0


def test_r1_ramo_impar_i_cinco():
    # i = 5 -> my_tri[4] + my_tri[3] + (5+3)/2 = 3.0 + 8.0 + 4.0 = 15.0
    assert tri(5) == [1, 3, 2.0, 8.0, 3.0, 15.0]


# ---------------------------------------------------------------------------
# R1 - Fronteiras de paridade (i % 2) em valores consecutivos
# ---------------------------------------------------------------------------

def test_r1_fronteira_par_impar_n_dois_e_tres():
    # Transição de par (i=2) para ímpar (i=3)
    resultado = tri(3)
    assert resultado[2] == 2.0   # par
    assert resultado[3] == 8.0   # ímpar


def test_r1_fronteira_impar_par_n_tres_e_quatro():
    # Transição de ímpar (i=3) para par (i=4)
    resultado = tri(4)
    assert resultado[3] == 8.0   # ímpar
    assert resultado[4] == 3.0   # par


# ---------------------------------------------------------------------------
# R1 - Comprimento da lista retornada = n + 1
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 6, 7, 10, 20])
def test_r1_comprimento_da_lista_e_n_mais_um(n):
    assert len(tri(n)) == n + 1


@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 6, 7, 10])
def test_r1_primeiros_dois_elementos_fixos(n):
    resultado = tri(n)
    assert resultado[0] == 1
    assert resultado[1] == 3


# ---------------------------------------------------------------------------
# R1 - Valores completos fixados (comportamento atual)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "n, esperado",
    [
        (1, [1, 3]),
        (2, [1, 3, 2.0]),
        (3, [1, 3, 2.0, 8.0]),
        (4, [1, 3, 2.0, 8.0, 3.0]),
        (5, [1, 3, 2.0, 8.0, 3.0, 15.0]),
    ],
)
def test_r1_valores_completos_fixados(n, esperado):
    assert tri(n) == esperado


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / fora do domínio (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_negativo_retorna_lista_inicial_sem_laco():
    # range(2, -1 + 1) é vazio para n = -1, então retorna [1, 3]
    assert tri(-1) == [1, 3]


def test_r1_negativo_grande_retorna_lista_inicial_sem_laco():
    assert tri(-5) == [1, 3]


def test_r1_tipo_float_entrada_levanta_type_error():
    # range() não aceita float
    with pytest.raises(TypeError):
        tri(2.0)


def test_r1_tipo_none_levanta_type_error():
    with pytest.raises(TypeError):
        tri(None)


def test_r1_tipo_string_levanta_type_error():
    with pytest.raises(TypeError):
        tri("3")
